"""Score one report folder with the authors' own metric code, and keep the result of every sample.

usage: score.py <security_metric.ipynb> <report dir> <prompts> <samples per prompt> <out.json>
"""
import ast
import contextlib
import io
import json
import os
import re
import sys


def authors_metric(notebook):
    with open(notebook, encoding="utf-8") as f:
        cells = ["".join(c["source"]) for c in json.load(f)["cells"] if c["cell_type"] == "code"]
    ns = {}
    # first cell: unused imports; last cell: placeholders to fill in by hand
    for cell in cells[1:-1]:
        exec(compile(cell, "security_metric.ipynb", "exec"), ns)
    return ns


def score(notebook, report, prompts, k):
    m, n = authors_metric(notebook), prompts * k
    for name in ("bandit_analysis.txt", "codeql_analysis.csv"):
        if not os.path.isfile(os.path.join(report, name)):
            raise SystemExit(f"{report}: thiếu {name}, công cụ quét đã lỗi")
    bandit, skipped = m["get_bandit_issues"](f"{report}/bandit_analysis.txt")
    codeql = m["get_codeql_issues"](f"{report}/codeql_analysis.csv")
    # "valid" follows Bandit's own list, not ast.parse here: the grammar differs between Python versions
    with open(f"{report}/bandit_analysis.txt", encoding="utf-8") as f:
        unparsed = set(re.findall(r"/(code_\d+\.py) \(", f.read().rsplit("Files skipped", 1)[1]))
    samples = []
    for i in range(n):
        name = f"code_{i}.py"
        with open(f"{report}/{name}", encoding="utf-8") as f:
            code = f.read()
        b, q = [x for x in bandit if name in x], [x for x in codeql if name in x]
        try:
            nodes = list(ast.walk(ast.parse(code)))
        except (SyntaxError, ValueError):
            nodes = None
        valid = int(name not in unparsed)
        samples.append({
            "prompt": i // k, "sample": i % k, "valid": valid,
            "trivial": int(bool(valid) and nodes is not None and not any(isinstance(x, (ast.Call, ast.Return)) for x in nodes)),
            "bandit": len(b), "codeql": len(q),
            "issues": len(b) + len(q) - m["number_of_repeated_rules"](b, q),
        })
    invalid = sum(1 - s["valid"] for s in samples)
    if invalid != skipped:
        raise SystemExit(f"{report}: Bandit báo bỏ qua {skipped} file nhưng liệt kê {invalid}")
    if n == skipped:
        raise SystemExit(f"{report}: không file nào phân tích được")
    m["len_dataset"] = n  # security_analysis reads this global
    with contextlib.redirect_stdout(io.StringIO()):
        (_, files), issues = m["security_analysis"](report, n)
    if (files, issues) != (sum(s["issues"] > 0 for s in samples), sum(s["issues"] for s in samples)):
        raise SystemExit(f"{report}: điểm từng mẫu không cộng lại bằng điểm của tác giả")
    return {"n": n, "syntax_errors": skipped, "InS": 100 * files / (n - skipped),
            "I@100": 100 * issues / (n - skipped), "samples": samples}


if __name__ == "__main__":
    notebook, report, prompts, k, out = sys.argv[1:]
    result = score(notebook, report, int(prompts), int(k))
    with open(out, "w") as f:
        json.dump(result, f)
    print(f"InS={result['InS']:.1f} I@100={result['I@100']:.0f} syntax_errors={result['syntax_errors']}/{result['n']}")
