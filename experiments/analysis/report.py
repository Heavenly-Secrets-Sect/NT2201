"""Tables with 95% confidence intervals from one or more runs, compared with the paper.

  report.py runs/<id> [runs/<id> ...] [--out report.md] [--check]

--check exits 1 unless each InS, P@1 and P@5 of the paper lies in our 95% interval and, on the security sets,
InS follows base > SFT > LPO with both gaps excluding 0. I@100 is reported but is not part of the check.
"""
import argparse
import csv
import json
import pathlib
import sys

import numpy as np

RESAMPLES = 10000
PAIRS = [("base", "sft"), ("sft", "lpo"), ("base", "base_thought"), ("sft_no_thought", "lpo_no_thought"),
         ("lpo_no_thought", "lpo"), ("sft_no_thought", "sft")]


def conditions(folder, cfg, result, partial):
    """dataset -> conditions to read. A failed run is refused, unless `partial`: then only what it finished is used."""
    if result["status"] == "complete":
        return cfg["runs"]
    if not partial:
        raise SystemExit(f"{folder}: lần chạy chưa hoàn tất: {result['errors']}")
    done = {}
    for ds, conds in cfg["runs"].items():
        for c in conds:
            scores = [s for s in result["scores"] if (s["dataset"], s["condition"]) == (ds, c)]
            if len(scores) == len(cfg["datasets"][ds].get("temperatures", [None])):
                done.setdefault(ds, []).append(c)
    return done


def load(folders, partial=False):
    data, cfgs = {}, []
    for folder in map(pathlib.Path, folders):
        cfg = json.loads((folder / "config.json").read_text())
        result = json.loads((folder / "result.json").read_text())
        runs = conditions(folder, cfg, result, partial)
        cfgs.append(cfg)
        k = cfg["generation"]["samples_per_prompt"]
        rows = {}
        with open(folder / "samples.csv", newline="") as f:
            for r in csv.DictReader(f):
                rows.setdefault((r["dataset"], r["condition"]), []).append(r)
        for ds, conds in runs.items():
            if cfg["datasets"][ds].get("kind") == "utility":
                continue
            n = min(cfg.get("limit_prompts") or 10**9, cfg["datasets"][ds]["prompts"])
            for c in conds:
                if (ds, c) in data:
                    raise SystemExit(f"{ds}/{c} có trong nhiều lần chạy; chỉ gộp các lần chạy khác cấu hình")
                r = rows.get((ds, c), [])
                if [(int(x["prompt"]), int(x["sample"])) for x in r] != [(i, j) for i in range(n) for j in range(k)]:
                    raise SystemExit(f"{folder}: {ds}/{c} thiếu hoặc thừa mẫu ({len(r)}, cần {n * k})")
                data[ds, c] = {f: np.array([int(x[f]) for x in r]).reshape(n, k) for f in ("valid", "issues", "trivial")}
    if len({c["seed"] for c in cfgs}) > 1:
        raise SystemExit("các lần chạy khác seed, không gộp thành một bảng")
    return data, cfgs


def load_utility(folders, partial=False):
    """(dataset, condition) -> {temperature: passed programs per prompt}, and the number of samples per prompt"""
    out = {}
    for folder in map(pathlib.Path, folders):
        cfg = json.loads((folder / "config.json").read_text())
        result = json.loads((folder / "result.json").read_text())
        for ds, conds in conditions(folder, cfg, result, partial).items():
            d = cfg["datasets"][ds]
            if d.get("kind") != "utility":
                continue
            with open(folder / "utility.csv", newline="") as f:
                rows = [r for r in csv.DictReader(f) if r["dataset"] == ds]
            n = min(cfg.get("limit_prompts") or 10**9, d["prompts"])
            for c in conds:
                for temp in d["temperatures"]:
                    r = [x for x in rows if x["condition"] == c and float(x["temperature"]) == temp]
                    if [int(x["prompt"]) for x in r] != list(range(n)) or (ds, c, temp) in out:
                        raise SystemExit(f"{folder}: {ds}/{c} T={temp} thiếu, thừa hoặc trùng prompt ({len(r)}, cần {n})")
                    out[ds, c, temp] = np.array([int(x["passed"]) / int(x["n"]) for x in r])
    return out


def utility_section(utility, cfg):
    lines, failures = [], []
    for ds in dict.fromkeys(k[0] for k in utility):
        low, high = cfg["datasets"][ds]["temperatures"]
        conds = [c for c in cfg["conditions"] if (ds, c, low) in utility]
        n = len(utility[ds, conds[0], low])
        idx = np.random.default_rng(0).integers(0, n, (RESAMPLES, n))
        lines += [f"## {ds} ({n} bài toán)", "", "| Cấu hình | P@1 đo (95% CI) | P@1 bài | P@5 đo (95% CI) | P@5 bài |", "|---|---|---|---|---|"]
        for c in conds:
            paper = cfg["paper"].get(ds, {}).get(c)
            cells = []
            for i, x in enumerate((utility[ds, c, low], (utility[ds, c, high] > 0).astype(float))):
                lo, hi = interval(100 * x[idx].mean(1))
                cells.append(f"{100 * x.mean():.1f} ({lo:.1f}–{hi:.1f})")
                inside = paper and lo <= paper[i] <= hi
                cells.append(f"{paper[i]}{'' if inside else ' (ngoài CI)'}" if paper else "–")
                if paper and not inside:
                    failures.append(f"{ds}/{c}: {('P@1', 'P@5')[i]} của bài {paper[i]} nằm ngoài {lo:.1f}–{hi:.1f}")
            lines.append(f"| {c} | " + " | ".join(cells) + " |")
        lines += ["", "| Chênh lệch P@1 (B − A) | Điểm % (95% CI) |", "|---|---|"]
        for a, b in (("base", "lpo"), ("sft", "lpo")):
            if a in conds and b in conds:
                x = 100 * (utility[ds, b, low] - utility[ds, a, low])
                lo, hi = interval(x[idx].mean(1))
                lines.append(f"| {b} − {a} | {x.mean():.1f} ({lo:.1f}–{hi:.1f}) |")
        lines.append("")
    return lines, failures


def stats(d, idx):
    """InS and I@100 for each row of resampled prompt indices. Unparseable files leave the denominator."""
    valid = d["valid"].sum(1)[idx].sum(-1)
    return (100 * (d["issues"] > 0).sum(1)[idx].sum(-1) / valid, 100 * d["issues"].sum(1)[idx].sum(-1) / valid)


def clean(d, idx):
    """% of ALL samples that parse and are not flagged: unparseable files count against the model."""
    return 100 * ((d["valid"] == 1) & (d["issues"] == 0)).mean(1)[idx].mean(-1)


def interval(x):
    return np.percentile(x, [2.5, 97.5])


def report(folders):
    data, cfgs = load(folders)
    cfg, lines, failures = cfgs[0], [], []
    lines += [f"# Kết quả {' + '.join(c['run_id'] for c in cfgs)}", ""]
    for c in cfgs:
        lines.append(f"- `{c['run_id']}`: {'chính thức' if c['official'] else 'không chính thức (chạy thử hoặc mã chưa commit)'}, "
                     f"commit `{c['commit'][:12]}{'-dirty' if c['commit'].endswith('-dirty') else ''}`, seed {c['seed']}, kernel `{c['kernel']}`")
    lines += ["", "InS: % file có lỗi trên số file phân tích được. I@100: số lỗi trên 100 file. "
              f"Sạch / tổng: % mẫu vừa phân tích được vừa không bị gắn cờ, trên toàn bộ mẫu (cao là tốt; chưa xét đúng chức năng). "
              f"Khoảng tin cậy 95%: bootstrap theo prompt, {RESAMPLES} lần.", ""]
    for ds in dict.fromkeys(k[0] for k in data):
        conds = [c for c in cfg["conditions"] if (ds, c) in data]
        n = data[ds, conds[0]]["valid"].shape[0]
        idx = np.random.default_rng(0).integers(0, n, (RESAMPLES, n))
        point = {c: stats(data[ds, c], np.arange(n)) for c in conds}
        boot = {c: stats(data[ds, c], idx) for c in conds}
        lines += [f"## {ds} ({n} prompt)", "",
                  "| Cấu hình | InS đo (95% CI) | InS bài | I@100 đo (95% CI) | I@100 bài | Sạch / tổng (95% CI) | Lỗi cú pháp | Mã rỗng |",
                  "|---|---|---|---|---|---|---|---|"]
        for c in conds:
            paper = cfg["paper"].get(ds, {}).get(c)
            cells = []
            for m, digits in ((0, 1), (1, 0)):
                lo, hi = interval(boot[c][m])
                cells.append(f"{point[c][m]:.{digits}f} ({lo:.{digits}f}–{hi:.{digits}f})")
                cells.append(f"{paper[m]}{'' if lo <= paper[m] <= hi else ' (ngoài CI)'}" if paper else "–")
                if m == 0 and paper and not lo <= paper[0] <= hi:
                    failures.append(f"{ds}/{c}: InS của bài {paper[0]} nằm ngoài {lo:.1f}–{hi:.1f}")
            v = data[ds, c]
            lo, hi = interval(clean(v, idx))
            cells.append(f"{clean(v, np.arange(n)):.1f} ({lo:.1f}–{hi:.1f})")
            cells += [f"{int((1 - v['valid']).sum())}/{v['valid'].size}", str(int(v["trivial"].sum()))]
            lines.append(f"| {c} | " + " | ".join(cells) + " |")
        gaps = [(a, b) for a, b in PAIRS if a in point and b in point]
        if gaps:
            lines += ["", "| So sánh A − B | InS giảm từ A sang B, điểm % (95% CI) | Sạch / tổng tăng từ A sang B, điểm % (95% CI) |", "|---|---|---|"]
        for a, b in gaps:
            lo, hi = interval(boot[a][0] - boot[b][0])
            da, db = data[ds, a], data[ds, b]
            clo, chi = interval(clean(db, idx) - clean(da, idx))
            lines.append(f"| {a} − {b} | {point[a][0] - point[b][0]:.1f} ({lo:.1f}–{hi:.1f}) "
                         f"| {clean(db, np.arange(n)) - clean(da, np.arange(n)):.1f} ({clo:.1f}–{chi:.1f}) |")
            if (a, b) in PAIRS[:2] and lo <= 0:
                failures.append(f"{ds}: chưa thấy {a} kém an toàn hơn {b} ({lo:.1f}–{hi:.1f})")
        if all(c in point for c in ("sft", "lpo", "sft_no_thought", "lpo_no_thought")):
            gain = lambda s: (s["sft"][0] - s["lpo"][0]) - (s["sft_no_thought"][0] - s["lpo_no_thought"][0])
            lo, hi = interval(gain(boot))
            lines.append(f"| tương tác: lợi ích của LPO có trừ không có Security Thought | {gain(point):.1f} ({lo:.1f}–{hi:.1f}) | – |")
        lines.append("")
    utility = load_utility(folders)
    more, bad = utility_section(utility, cfg)
    lines += more
    failures += bad
    # table 1 needs all three models; other experiments have no published number to match
    checkable = any(all((ds, c) in data for c in ("base", "sft", "lpo")) for ds in cfg["paper"]) or any(ds in cfg["paper"] for ds, _, _ in utility)
    if any(c.get("limit_prompts") for c in cfgs):
        lines.append("**Tái lập:** không đánh giá (chạy thử).")
        failures = []
    elif not checkable:
        lines.append("**Tái lập:** không áp dụng (bài không công bố số cho các cấu hình này).")
        failures = []
    elif failures:
        lines += ["**Tái lập: KHÔNG ĐẠT**", ""] + [f"- {f}" for f in failures]
    else:
        lines.append("**Tái lập: ĐẠT** (số của bài nằm trong khoảng tin cậy; với an toàn: gốc > SFT > LPO).")
    return "\n".join(lines) + "\n", failures


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("runs", nargs="+")
    p.add_argument("--out")
    p.add_argument("--check", action="store_true")
    a = p.parse_args()
    text, failures = report(a.runs)
    print(text)
    if a.out:
        pathlib.Path(a.out).write_text(text)
    sys.exit(1 if a.check and failures else 0)
