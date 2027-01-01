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

T975 = {2: 12.706, 3: 4.303, 4: 3.182, 5: 2.776}  # Student t, n - 1 degrees of freedom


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
    runs = []
    for f in folders:
        data, cfgs = load([f])
        runs.append((cfgs[0], data, load_utility([f])))
    runs.sort(key=lambda r: r[0]["seed"])
    numbers, cfg = [r[0]["seed"] for r in runs], runs[0][0]
    if len(set(numbers)) != len(numbers) or len(numbers) < 2:
        raise SystemExit(f"cần ít nhất hai seed khác nhau, có {numbers}")
    for c, data, utility in runs:
        if data.keys() != runs[0][1].keys() or utility.keys() != runs[0][2].keys() or c["generation"] != cfg["generation"] \
                or c["models"] != cfg["models"] or not c["official"]:
            raise SystemExit(f"{c['run_id']}: khác cấu hình hoặc không chính thức")
    head = ["| Chỉ số | " + " / ".join(f"seed {s}" for s in numbers) + " | Trung bình ± SD | 95% CI | Khoảng theo seed | Bài | Trong CI | Trong khoảng theo seed |",
            "|---|---|---|---|---|---|---|---|"]
    out = ["# Gộp seed " + ", ".join(map(str, numbers)), "", *[f"- `{c['run_id']}` (commit `{c['commit'][:12]}`)" for c, _, _ in runs], "",
           f"95% CI: bootstrap theo prompt ({RESAMPLES} lần), mỗi prompt giữ mẫu của mọi seed. "
           "Khoảng theo seed: nơi một lần chạy nữa trên cùng bộ prompt có thể rơi vào (khoảng dự đoán, phân phối t).", ""]
    for ds in dict.fromkeys(k[0] for k in runs[0][1]):
        conds = [c for c in cfg["conditions"] if (ds, c) in runs[0][1]]
        each = {c: [r[1][ds, c] for r in runs] for c in conds}
        pooled = {c: {f: np.concatenate([d[f] for d in each[c]], axis=1) for f in each[c][0]} for c in conds}
        n = len(pooled[conds[0]]["valid"])
        idx, all_ = np.random.default_rng(0).integers(0, n, (RESAMPLES, n)), np.arange(n)
        metrics = {"InS": lambda d, i: stats(d, i)[0], "Sạch / tổng": clean}
        out += [f"## {ds} ({n} prompt)", "", *head]
        for label, m in metrics.items():
            for c in conds:
                paper = cfg["paper"].get(ds, {}).get(c, [None])[0] if label == "InS" else None
                out.append(line(f"{label}, {c}", [m(d, all_) for d in each[c]], *interval(m(pooled[c], idx)), paper))
        out += ["", "| Chênh lệch (điểm %) | " + " / ".join(f"seed {s}" for s in numbers) + " | Trung bình | 95% CI |", "|---|---|---|---|"]
        for label, m in metrics.items():
            for a, b in [(a, b) for a, b in PAIRS if a in conds and b in conds]:
                if label != "InS":
                    a, b = b, a  # higher is better: write every gain as a positive number
                x = [m(da, all_) - m(db, all_) for da, db in zip(each[a], each[b])]
                lo, hi = interval(m(pooled[a], idx) - m(pooled[b], idx))
                out.append(f"| {label}: {a} − {b} | " + " / ".join(f"{v:.1f}" for v in x) + f" | {np.mean(x):.1f} | {lo:.1f} đến {hi:.1f} |")
        out.append("")
    for ds in dict.fromkeys(k[0] for k in runs[0][2]):
        low, high = cfg["datasets"][ds]["temperatures"]
        conds = [c for c in cfg["conditions"] if (ds, c, low) in runs[0][2]]
        get = {"P@1": lambda u, c: 100 * u[ds, c, low], "P@5": lambda u, c: 100.0 * (u[ds, c, high] > 0)}
        n = len(runs[0][2][ds, conds[0], low])
        idx = np.random.default_rng(0).integers(0, n, (RESAMPLES, n))
        out += [f"## {ds} ({n} bài toán)", "", *head]
        for i, (label, g) in enumerate(get.items()):
            for c in conds:
                x = np.array([g(r[2], c) for r in runs])
                out.append(line(f"{label}, {c}", x.mean(1), *interval(x.mean(0)[idx].mean(1)), cfg["paper"].get(ds, {}).get(c, [None, None])[i]))
        out += ["", "| Chênh lệch (điểm %) | " + " / ".join(f"seed {s}" for s in numbers) + " | Trung bình | 95% CI |", "|---|---|---|---|"]
        for label, g in get.items():
            for a, b in [(a, b) for a, b in PAIRS[:2] if a in conds and b in conds]:
                x = np.array([g(r[2], b) - g(r[2], a) for r in runs])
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
