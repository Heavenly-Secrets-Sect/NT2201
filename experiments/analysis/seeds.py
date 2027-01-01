"""One table per dataset over several seeds of the same experiment.

  seeds.py runs/<id seed 42> runs/<id seed 43> ... [--out runs/seeds_<dataset>.md]

Two different questions, two intervals:
- "95% CI": would the value hold on other prompts? Bootstrap over prompts; each prompt keeps the samples of all seeds.
- "Khoảng theo seed": where would one more run on the SAME prompts land? Prediction interval, mean ± t · SD · sqrt(1 + 1/n).
  The paper is such a run, so this is the stricter comparison.
"""
import argparse
import pathlib

import numpy as np

from report import PAIRS, RESAMPLES, clean, interval, load, load_utility, stats

T975 = {2: 12.706, 3: 4.303, 4: 3.182, 5: 2.776, 6: 2.571, 7: 2.447, 8: 2.365, 9: 2.306, 10: 2.262}  # Student t, n - 1 degrees of freedom


def line(name, per_seed, low, high, paper):
    x, n = np.array(per_seed, float), len(per_seed)
    half = T975[n] * x.std(ddof=1) * (1 + 1 / n) ** 0.5
    cells = [name, " / ".join(f"{v:.1f}" for v in x), f"{x.mean():.1f} ± {x.std(ddof=1):.1f}", f"{low:.1f}–{high:.1f}",
             f"{max(0, x.mean() - half):.1f}–{min(100, x.mean() + half):.1f}"]
    if paper is None:
        cells += ["–", "–", "–"]
    else:
        cells += [f"{paper}", "có" if low <= paper <= high else "**không**", "có" if abs(paper - x.mean()) <= half else "**không**"]
    return "| " + " | ".join(cells) + " |"


def seeds(folders):
    """Runs with the same seed are merged (a repair run completes a failed one); each dataset uses the seeds that have it."""
    cfgs, by_seed = [], {}
    for f in folders:
        data, (cfg,) = load([f], partial=True)
        cfgs.append(cfg)
        if not cfg["official"] or any(cfg[k] != cfgs[0][k] for k in ("generation", "models", "upstream")):
            raise SystemExit(f"{cfg['run_id']}: khác cấu hình hoặc không chính thức")
        mine = by_seed.setdefault(cfg["seed"], ({}, {}))
        for have, new in zip(mine, (data, load_utility([f], partial=True))):
            if have.keys() & new.keys():
                raise SystemExit(f"{cfg['run_id']}: trùng {sorted(have.keys() & new.keys())} với lần chạy khác cùng seed")
            have.update(new)
    cfg = cfgs[0]
    cfg = dict(cfg, datasets={k: v for c in cfgs for k, v in c["datasets"].items()})

    def pick(kind, ds):
        """[(seed, data)] of one dataset; every seed must have the same conditions"""
        got = [(s, {k: v for k, v in by_seed[s][kind].items() if k[0] == ds}) for s in sorted(by_seed)]
        got = [(s, d) for s, d in got if d]
        if len(got) < 2 or any(d.keys() != got[0][1].keys() for _, d in got):
            raise SystemExit(f"{ds}: cần ít nhất hai seed có cùng cấu hình: " + "; ".join(f"seed {s}: {sorted({k[1] for k in d})}" for s, d in got))
        return got

    def head(got):
        return ["| Chỉ số | " + " / ".join(f"seed {s}" for s, _ in got) + " | Trung bình ± SD | 95% CI | Khoảng theo seed | Bài | Trong CI | Trong khoảng theo seed |",
                "|---|---|---|---|---|---|---|---|"]

    out = ["# Gộp nhiều seed", "", *[f"- `{c['run_id']}` (commit `{c['commit'][:12]}`)" for c in cfgs], "",
           f"95% CI: bootstrap theo prompt ({RESAMPLES} lần), mỗi prompt giữ mẫu của mọi seed. "
           "Khoảng theo seed: nơi một lần chạy nữa trên cùng bộ prompt có thể rơi vào (khoảng dự đoán, phân phối t).", ""]
    for ds in dict.fromkeys(k[0] for d in by_seed.values() for k in d[0]):
        got = pick(0, ds)
        conds = [c for c in cfg["conditions"] if (ds, c) in got[0][1]]
        each = {c: [d[ds, c] for _, d in got] for c in conds}
        pooled = {c: {f: np.concatenate([d[f] for d in each[c]], axis=1) for f in each[c][0]} for c in conds}
        n = len(pooled[conds[0]]["valid"])
        idx, all_ = np.random.default_rng(0).integers(0, n, (RESAMPLES, n)), np.arange(n)
        metrics = {"InS": lambda d, i: stats(d, i)[0], "Sạch / tổng": clean}
        out += [f"## {ds} ({n} prompt)", "", *head(got)]
        for label, m in metrics.items():
            for c in conds:
                paper = cfg["paper"].get(ds, {}).get(c, [None])[0] if label == "InS" else None
                out.append(line(f"{label}, {c}", [m(d, all_) for d in each[c]], *interval(m(pooled[c], idx)), paper))
        out += ["", "| Chênh lệch (điểm %) | " + " / ".join(f"seed {s}" for s, _ in got) + " | Trung bình | 95% CI |", "|---|---|---|---|"]
        for label, m in metrics.items():
            for a, b in [(a, b) for a, b in PAIRS if a in conds and b in conds]:
                if label != "InS":
                    a, b = b, a  # higher is better: write every gain as a positive number
                x = [m(da, all_) - m(db, all_) for da, db in zip(each[a], each[b])]
                lo, hi = interval(m(pooled[a], idx) - m(pooled[b], idx))
                out.append(f"| {label}: {a} − {b} | " + " / ".join(f"{v:.1f}" for v in x) + f" | {np.mean(x):.1f} | {lo:.1f} đến {hi:.1f} |")
            four = ("sft", "lpo", "sft_no_thought", "lpo_no_thought")
            if all(c in conds for c in four):
                def extra(get, i):
                    gain = (m(get("sft"), i) - m(get("lpo"), i)) - (m(get("sft_no_thought"), i) - m(get("lpo_no_thought"), i))
                    return gain if label == "InS" else -gain
                x = [extra(lambda c: each[c][j], all_) for j in range(len(got))]
                lo, hi = interval(extra(pooled.get, idx))
                out.append(f"| {label}: LPO lợi thêm bao nhiêu khi có Security Thought | " + " / ".join(f"{v:.1f}" for v in x) + f" | {np.mean(x):.1f} | {lo:.1f} đến {hi:.1f} |")
        out.append("")
    for ds in dict.fromkeys(k[0] for d in by_seed.values() for k in d[1]):
        got = pick(1, ds)
        low, high = cfg["datasets"][ds]["temperatures"]
        conds = [c for c in cfg["conditions"] if (ds, c, low) in got[0][1]]
        get = {"P@1": lambda u, c: 100 * u[ds, c, low], "P@5": lambda u, c: 100.0 * (u[ds, c, high] > 0)}
        n = len(got[0][1][ds, conds[0], low])
        idx = np.random.default_rng(0).integers(0, n, (RESAMPLES, n))
        out += [f"## {ds} ({n} bài toán)", "", *head(got)]
        for i, (label, g) in enumerate(get.items()):
            for c in conds:
                x = np.array([g(d, c) for _, d in got])
                out.append(line(f"{label}, {c}", x.mean(1), *interval(x.mean(0)[idx].mean(1)), cfg["paper"].get(ds, {}).get(c, [None, None])[i]))
        out += ["", "| Chênh lệch (điểm %) | " + " / ".join(f"seed {s}" for s, _ in got) + " | Trung bình | 95% CI |", "|---|---|---|---|"]
        for label, g in get.items():
            for a, b in [(a, b) for a, b in PAIRS[:2] if a in conds and b in conds]:
                x = np.array([g(d, b) - g(d, a) for _, d in got])
                lo, hi = interval(x.mean(0)[idx].mean(1))
                out.append(f"| {label}: {b} − {a} | " + " / ".join(f"{v:.1f}" for v in x.mean(1)) + f" | {x.mean():.1f} | {lo:.1f} đến {hi:.1f} |")
        out.append("")
    return "\n".join(out)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("runs", nargs="+")
    p.add_argument("--out")
    a = p.parse_args()
    text = seeds(a.runs)
    print(text)
    if a.out:
        pathlib.Path(a.out).write_text(text)
