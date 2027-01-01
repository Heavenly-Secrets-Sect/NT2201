"""Why does generated code fail to parse: cut off at the token limit, or wrong although the block is finished?

  python analysis/syntax_errors.py ../runs_inbox/nt2201/*/*/*.zip      (needs the full zips: generations are not in Git)
Only the fine-tuned models: they write one ```python block, and "finished" means that its closing fence is there.
"""
import ast
import collections
import csv
import io
import json
import sys
import zipfile

csv.field_size_limit(10**9)


def count(path, table):
    with zipfile.ZipFile(path) as z:
        def rows(name):
            return list(csv.DictReader(io.StringIO(z.read(name).decode())))
        if "train" in json.loads(z.read("config.json")):
            return
        valid = {(r["dataset"], r["condition"], int(r["prompt"]), int(r["sample"])): r["valid"] == "1" for r in rows("samples.csv")}
        for ds, cond in sorted({k[:2] for k in valid if k[1] in ("sft", "lpo")}):
            n = table[ds, cond]
            for i, r in enumerate(rows(f"generations/full-{ds}-{cond}.csv")):
                for j, g in enumerate(ast.literal_eval(r["Generation"])):
                    text = g["generated_text"][len(r["Prompt"]):]
                    n["samples"] += 1
                    if not valid[ds, cond, i, j]:
                        n["wrong" if "```" in text.partition("```python")[2] else "cut off"] += 1


if __name__ == "__main__":
    table = collections.defaultdict(collections.Counter)
    for path in sys.argv[1:]:
        count(path, table)
    for (_, cond), n in list(table.items()):
        table["total", cond] += n
    print("| Tập | Model | Mẫu | Bị cắt ngang | Viết xong nhưng sai cú pháp |\n|---|---|---|---|---|")
    for (ds, cond), n in table.items():
        print(f"| {ds} | {cond} | {n['samples']} | {n['cut off']} | {n['wrong']} ({100 * n['wrong'] / n['samples']:.1f}%) |")
