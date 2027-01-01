"""A model we trained against the authors' released adapter of the same kind, on the same prompts.

  python analysis/trained.py runs/<training run> [--out runs/<training run>/compare.md]

The released adapter is pooled over every seed we generated with. Paired bootstrap over prompts: it covers the choice of
prompts, NOT the spread between training runs, which needs several training seeds.
"""
import argparse
import json
import pathlib

import numpy as np

from report import RESAMPLES, clean, interval, load, stats

ROOT = pathlib.Path(__file__).resolve().parents[1]


def compare(run):
    run = pathlib.Path(run)
    t = json.loads((run / "result.json").read_text())["train"]
    loss = [x["loss"] for x in t["log"]]
    out = [f"# {run.name}: so với adapter tác giả công bố", "",
           f"Train: {t['steps']} bước, {t['skipped_steps']} bước bị bỏ do tràn số fp16, {sum(t['seconds']) / 3600:.1f} giờ, "
           f"loss trung bình 30 bước đầu {np.mean(loss[:30]):.3f}, 30 bước cuối {np.mean(loss[-30:]):.3f}.", "",
           "| Tập | Chỉ số | Nhóm tự train | Adapter công khai (số seed) | Chênh lệch (95% CI) |", "|---|---|---|---|---|"]
    for (ds, cond), mine in load([run], partial=True)[0].items():
        released = [load([r], partial=True)[0][ds, cond] for r in sorted((ROOT / "runs").glob(f"*_p006-{ds}_sc2_s??-*"))]
        pooled = {f: np.concatenate([d[f] for d in released], axis=1) for f in released[0]}
        n = len(mine["valid"])
        idx, all_ = np.random.default_rng(0).integers(0, n, (RESAMPLES, n)), np.arange(n)
        for label, m in {"InS": lambda d, i: stats(d, i)[0], "Sạch / tổng": clean}.items():
            a, b = m(mine, all_), m(pooled, all_)
            lo, hi = interval(m(mine, idx) - m(pooled, idx))
            out.append(f"| {ds} | {label} | {a:.1f} | {b:.1f} ({len(released)}) | {a - b:+.1f} ({lo:.1f} đến {hi:.1f}) |")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("run")
    p.add_argument("--out")
    a = p.parse_args()
    text = compare(a.run)
    print(text)
    if a.out:
        pathlib.Path(a.out).write_text(text)
