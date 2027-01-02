"""The 2x2 comparison: H1 (safe code) and H2 (syntax errors) of buoi-2/ke-hoach-P006.md, one training seed per arm.

  python analysis/arms.py <zip of lpo> <zip of noloc> <zip of noreg> <zip of neither> [--out runs/arms_s42.md]

Needs the full zips (generations are not in Git). Paired bootstrap over prompts, both security sets together; it does not
cover the spread between training runs.
"""
import argparse
import ast
import csv
import io
import pathlib
import zipfile

import numpy as np

csv.field_size_limit(10**9)
SETS = ("seceval", "llmseceval")
LABELS = {"clean": "Sạch / tổng", "wrong": "Viết xong, sai cú pháp", "cut": "Bị cắt ngang", "none": "Không có khối code", "p1": "HumanEvalX P@1"}


def arm(path):
    """{measure: array prompt x sample}; "p1" is over problems"""
    with zipfile.ZipFile(path) as z:
        def rows(name):
            return list(csv.DictReader(io.StringIO(z.read(name).decode())))
        scored = {(r["dataset"], int(r["prompt"]), int(r["sample"])): r for r in rows("samples.csv")}
        out = {k: [] for k in ("clean", "wrong", "cut", "none")}
        for ds in SETS:
            for i, r in enumerate(rows(f"generations/full-{ds}-lpo.csv")):
                line = {k: [] for k in out}
                for j, g in enumerate(ast.literal_eval(r["Generation"])):
                    _, opened, code = g["generated_text"][len(r["Prompt"]):].partition("```python")
                    s = scored.get((ds, i, j))
                    if s is None and opened:
                        raise SystemExit(f"{path}: {ds} {i}/{j} có code nhưng chưa được chấm")
                    valid = s is not None and s["valid"] == "1"
                    line["clean"].append(valid and s["issues"] == "0")
                    line["none"].append(not valid and not opened)
                    line["wrong"].append(not valid and bool(opened) and "```" in code)
                    line["cut"].append(not valid and bool(opened) and "```" not in code)
                for k in out:
                    out[k].append(line[k])
        out = {k: 100 * np.array(v, float).mean(1) for k, v in out.items()}
        p1 = {}
        for r in rows("utility.csv"):
            if r["dataset"] == "humaneval" and float(r["temperature"]) == 0.2:
                p1[int(r["prompt"])] = 100 * int(r["passed"]) / int(r["n"])
        out["p1"] = np.array([p1[k] for k in sorted(p1)])
    return out


def table(paths):
    names = [pathlib.Path(p).name.split("_")[1].removeprefix("p006-train-") for p in paths]
    arms = dict(zip(names, map(arm, paths)))
    rng = np.random.default_rng(0)
    idx = {n: rng.integers(0, n, (10000, n)) for n in {len(v) for a in arms.values() for v in a.values()}}
    out = ["# So các bản 2x2", "", *[f"- `{pathlib.Path(p).stem}`" for p in paths], "",
           "| Số đo (%) | " + " | ".join(names) + " |", "|---|" + "---|" * len(names)]
    for k, label in LABELS.items():
        out.append(f"| {label} | " + " | ".join(f"{a[k].mean():.1f}" for a in arms.values()) + " |")
    out += ["", "| Chênh lệch (điểm %, 95% CI) | " + " | ".join(LABELS.values()) + " |", "|---|" + "---|" * len(LABELS)]
    for a, b in (("lpo", "noloc"), ("lpo", "noreg"), ("noloc", "neither")):
        if a in arms and b in arms:
            cells = []
            for k in LABELS:
                d = arms[a][k] - arms[b][k]
                lo, hi = np.percentile(d[idx[len(d)]].mean(1), [2.5, 97.5])
                cells.append(f"{d.mean():+.1f} ({lo:.1f} đến {hi:.1f})")
            out.append(f"| {a} − {b} | " + " | ".join(cells) + " |")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("zips", nargs="+")
    p.add_argument("--out")
    a = p.parse_args()
    text = table(a.zips)
    print(text)
    if a.out:
        pathlib.Path(a.out).write_text(text)
