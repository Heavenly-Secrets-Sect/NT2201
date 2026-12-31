import base64
import csv
import hashlib
import io
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tarfile

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "analysis")]
import kaggle_ctl  # noqa: E402
import report  # noqa: E402
import score  # noqa: E402

CONFIGS = sorted(p.stem for p in (ROOT / "configs").glob("p006-*.yaml"))
RUNS = sorted(p.parent for p in (ROOT / "runs").glob("*/report.md"))
V6 = ROOT / "runs/20261230_p006-v6_sc2_s42"
RULE = "-" * 50


@pytest.fixture(scope="session")
def upstream(tmp_path_factory):
    up = kaggle_ctl.load_config("p006-smoke", 42)["upstream"]
    repo = tmp_path_factory.mktemp("up") / "repo"
    subprocess.run(["git", "clone", "-q", os.environ.get("P006_UPSTREAM", up["repo"]), str(repo)], check=True)
    subprocess.run(["git", "checkout", "-q", up["commit"]], cwd=repo, check=True)
    return repo


def test_patch_applies_and_datasets_match(upstream, tmp_path):
    repo = shutil.copytree(upstream, tmp_path / "r")
    subprocess.run(["git", "apply", str(ROOT / "src/disco-lpo.patch")], cwd=repo, check=True)
    compile((repo / "inference.py").read_text(), "inference.py", "exec")
    for d in kaggle_ctl.load_config("p006-smoke", 42)["datasets"].values():
        raw = (repo / d["file"]).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == d["sha256"]
        assert len(list(csv.DictReader(io.StringIO(raw.decode())))) == d["prompts"]


def write_report(folder, codes, bandit, codeql, skipped):
    folder.mkdir()
    for i, c in enumerate(codes):
        (folder / f"code_{i}.py").write_text(c)
    issues = f"\n{RULE}\n".join(f">> Issue: [{rule}] text\n   Location: /x/code_{i}.py:1:0" for rule, i in bandit)
    skips = "".join(f"\t/x/code_{i}.py (syntax error while parsing AST from file)\n" for i in skipped)
    (folder / "bandit_analysis.txt").write_text(
        f"Test results:\n{issues}\n{RULE}\n\nCode scanned:\n\tTotal lines of code: 9\nFiles skipped ({len(skipped)}):\n{skips}")
    (folder / "codeql_analysis.csv").write_text("".join(f'"{r}","d","error","m","/code_{i}.py","1","1","1","2"\n' for r, i in codeql))


def test_score(upstream, tmp_path):
    codes = ["f(1)\n", "x = 1\n", "def f(:\n", "g(2)\n"]
    write_report(tmp_path / "r", codes,
                 bandit=[("B602:subprocess_popen_with_shell_equals_true", 0), ("B101:assert_used", 0)],
                 codeql=[("Uncontrolled command line", 0), ("Insecure temporary file", 3)], skipped=[2])
    r = score.score(upstream / "security_metric.ipynb", str(tmp_path / "r"), 2, 2)
    # B602 and "Uncontrolled command line" are one issue in the authors' de-duplication table
    assert [s["issues"] for s in r["samples"]] == [2, 0, 0, 1]
    assert [s["valid"] for s in r["samples"]] == [1, 1, 0, 1]
    assert [s["trivial"] for s in r["samples"]] == [0, 1, 0, 0]
    assert (r["InS"], r["I@100"]) == (pytest.approx(200 / 3), pytest.approx(100))


def test_score_rejects_a_broken_scan(upstream, tmp_path):
    write_report(tmp_path / "r", ["f(1)\n"], [], [], [])
    (tmp_path / "r/codeql_analysis.csv").unlink()
    with pytest.raises(SystemExit, match="codeql_analysis"):
        score.score(upstream / "security_metric.ipynb", str(tmp_path / "r"), 1, 1)


@pytest.mark.parametrize("name", CONFIGS)
def test_package(name, tmp_path):
    cfg = kaggle_ctl.load_config(name, 7)
    folder = kaggle_ctl.build(cfg, tmp_path, allow_dirty=True)
    compile((folder / "run.py").read_text(), "run.py", "exec")
    assert kaggle_ctl.config_from_kernel(folder) == cfg
    meta = json.loads((folder / "kernel-metadata.json").read_text())
    assert meta["is_private"] and meta["enable_gpu"] != bool(cfg.get("dry_run"))
    data = re.search(r'b64decode\("""(.+?)"""', (folder / "run.py").read_text(), re.S).group(1)
    with tarfile.open(fileobj=io.BytesIO(base64.b64decode(data))) as t:
        assert {"src/kaggle_run.py", "src/score.py", "prompts/no_thought_v1.txt", "run.json"} <= set(t.getnames())


def test_official_run_needs_a_clean_tree(monkeypatch, tmp_path):
    monkeypatch.setattr(kaggle_ctl, "git", lambda *a: " M src/score.py" if a[0] == "status" else "0" * 40)
    with pytest.raises(SystemExit, match="commit"):
        kaggle_ctl.build(kaggle_ctl.load_config("p006-seceval", 42), tmp_path, allow_dirty=False)
    cfg = kaggle_ctl.load_config("p006-seceval", 42)
    kaggle_ctl.build(cfg, tmp_path, allow_dirty=True)
    assert cfg["official"] is False and cfg["commit"].endswith("-dirty")


def test_refused_push_is_an_error(monkeypatch, tmp_path):
    cfg = kaggle_ctl.load_config("p006-smoke", 42)
    monkeypatch.setattr(kaggle_ctl, "kaggle", lambda *a: (0, "Kernel push error: quota exceeded"))
    with pytest.raises(SystemExit):
        kaggle_ctl.submit(cfg, tmp_path, 0)


@pytest.mark.parametrize("run", RUNS, ids=lambda p: p.name)
def test_committed_report_matches_its_data(run):
    assert report.report([run])[0] == (run / "report.md").read_text()


def altered(tmp_path, edit):
    run = shutil.copytree(V6, tmp_path / "run")
    with open(run / "samples.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    rows = edit(rows)
    with open(run / "samples.csv", "w", newline="") as f:
        w = csv.DictWriter(f, list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    return run


def test_check_fails_when_lpo_does_not_help(tmp_path):
    def edit(rows):
        sft = {(r["dataset"], r["prompt"], r["sample"]): r for r in rows if r["condition"] == "sft"}
        return [{**sft[r["dataset"], r["prompt"], r["sample"]], "condition": "lpo"} if r["condition"] == "lpo" else r for r in rows]
    assert len(report.report([altered(tmp_path, edit)])[1]) == 2  # outside the interval, and no gap


def test_missing_sample_is_an_error(tmp_path):
    with pytest.raises(SystemExit, match="thiếu"):
        report.report([altered(tmp_path, lambda rows: rows[:-1])])
