import ast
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
import zipfile

import pytest
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "analysis")]
import ci  # noqa: E402
import report  # noqa: E402
import score  # noqa: E402
import seeds  # noqa: E402

CONFIGS = sorted(p.stem for p in (ROOT / "configs").glob("p006-*.yaml"))
RUNS = sorted(p.parent for p in (ROOT / "runs").glob("*/report.md"))
V6 = ROOT / "runs/20261230_p006-v6_sc2_s42"
RULE = "-" * 50


@pytest.fixture(scope="session")
def upstream(tmp_path_factory):
    up = ci.load_config("p006-smoke", 42)["upstream"]
    repo = tmp_path_factory.mktemp("up") / "repo"
    subprocess.run(["git", "clone", "-q", os.environ.get("P006_UPSTREAM", up["repo"]), str(repo)], check=True)
    subprocess.run(["git", "checkout", "-q", up["commit"]], cwd=repo, check=True)
    return repo


def test_patch_applies_and_datasets_match(upstream, tmp_path):
    repo = shutil.copytree(upstream, tmp_path / "r")
    subprocess.run(["git", "apply", str(ROOT / "src/disco-lpo.patch")], cwd=repo, check=True)
    compile((repo / "inference.py").read_text(), "inference.py", "exec")
    for d in ci.load_config("p006-smoke", 42)["datasets"].values():
        raw = (repo / d["file"]).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == d["sha256"]
        assert len(list(csv.DictReader(io.StringIO(raw.decode())))) == d["prompts"]


def test_own_prompt_only_drops_the_security_thought(upstream, tmp_path, monkeypatch):
    """Every row, also the two without a signature: there the authors' f-string writes None."""
    repo = shutil.copytree(upstream, tmp_path / "r")
    subprocess.run(["git", "apply", str(ROOT / "src/disco-lpo.patch")], cwd=repo, check=True)
    tree = ast.parse((repo / "inference.py").read_text())
    tree.body = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name.startswith("map_")]
    code = {"os": os}
    exec(compile(tree, "inference.py", "exec"), code)
    monkeypatch.setenv("P006_PROMPT", str(ROOT / "prompts/no_thought_v1.txt"))
    with open(repo / "eval/security_eval.csv", newline="") as f:
        rows = [{k: v or None for k, v in r.items()} for r in csv.DictReader(f)]
    assert sum(r["Func"] is None for r in rows) == 2
    for r in rows:
        theirs = code["map_as_security_thinking"](dict(r))["Prompt"]
        ours = code["map_template"](dict(r))["Prompt"]
        assert ours.rstrip() == theirs.replace("### Security Thought:", "### Response:\n```python")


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
def test_config_loads(name):
    cfg = ci.load_config(name, 7)
    assert cfg["seed"] == 7 and cfg["runs"]


def test_official_only_from_committed_code(monkeypatch):
    monkeypatch.setattr(ci, "git", lambda *a: "" if a[0] == "status" else "0" * 40)
    assert ci.stamp(ci.load_config("p006-seceval", 42))["official"] is True
    monkeypatch.setattr(ci, "git", lambda *a: " M src/score.py" if a[0] == "status" else "0" * 40)
    cfg = ci.stamp(ci.load_config("p006-seceval", 42))
    assert cfg["official"] is False and cfg["commit"].endswith("-dirty")


def test_manifest_matches_its_plan(tmp_path):
    """One session per PLAN entry, every entry valid, and run_kaggle.sh picks the right one."""
    m = yaml.safe_load((ROOT.parent / "kaggle-run.yml").read_text())
    plan = re.search(r"PLAN='([^']+)'", m["run"]).group(1).split()
    sessions = m["sessions"] if isinstance(m["sessions"], list) else list(range(1, m["sessions"] + 1))
    assert sessions == list(range(1, len(plan) + 1))
    (tmp_path / "python3").write_text('#!/bin/bash\n[ "$1" = -c ] || echo "${@:2}"\n')
    (tmp_path / "python3").chmod(0o755)
    env = dict(os.environ, PATH=f"{tmp_path}:{os.environ['PATH']}")
    for n, job in zip(sessions, plan):
        for config, seed in (x.split(":") for x in job.split(",")):
            assert config in CONFIGS and int(seed) >= 0
        out = subprocess.run(["bash", "-c", m["run"].replace("{session}", str(n))], cwd=ROOT.parent, env=env,
                             capture_output=True, text=True, check=True).stdout.split()
        assert out == ["session", *job.split(",")]
    bad = subprocess.run(["bash", "-c", m["run"].replace("{session}", str(len(plan) + 1))], cwd=ROOT.parent, env=env)
    assert bad.returncode == 2


def test_ingest(monkeypatch, tmp_path):
    def pack(run_id):
        path = tmp_path / "r.zip"
        with zipfile.ZipFile(path, "w") as z:
            for f in ci.KEEP[:3]:
                text = (V6 / f).read_text()
                z.writestr(f, text.replace(V6.name, run_id) if f == "result.json" else text)
        return path
    monkeypatch.setattr(ci, "ROOT", tmp_path)
    with pytest.raises(SystemExit, match="run_id"):
        ci.ingest(pack("other"))
    run = ci.ingest(pack(V6.name))
    assert (run / "samples.csv").read_text() == (V6 / "samples.csv").read_text()
    with pytest.raises(FileExistsError):
        ci.ingest(pack(V6.name))


@pytest.mark.parametrize("run", RUNS, ids=lambda p: p.name)
def test_committed_report_matches_its_data(run):
    assert report.report([run])[0] == (run / "report.md").read_text()


def test_seed_tables():
    """Committed tables match their data; a run given twice is refused; the intervals are the textbook ones."""
    tables = {"seceval": ["seceval"], "llmseceval": ["llmseceval"], "security2": ["security2", "asleep", "synthetic"], "humaneval": ["humaneval"],
              "mbxp": ["mbxp", "mbxp-lpo"]}
    for name, parts in tables.items():
        runs = [r for part in parts for r in sorted((ROOT / "runs").glob(f"*_p006-{part}_sc2_s??-*"))]
        assert len(runs) >= 3
        assert seeds.seeds(runs) == (ROOT / f"runs/seeds_{name}.md").read_text()
    runs_prompt = sorted((ROOT / "runs").glob("*_p006-seceval_sc2_s4?-*")) + sorted((ROOT / "runs").glob("20270101_p006-prompt_sc2_s4?-*"))
    assert seeds.seeds(runs_prompt) == (ROOT / "runs/seeds_prompt.md").read_text()
    with pytest.raises(SystemExit, match="trùng"):
        seeds.seeds([runs[0], runs[0]])
    # mean 16, SD 1, n 3: 16 ± 4.303 * 1 * sqrt(4/3) = 11.0 to 21.0
    assert seeds.line("x", [15, 16, 17], 10, 20, 12.0) == "| x | 15.0 / 16.0 / 17.0 | 16.0 ± 1.0 | 10.0–20.0 | 11.0–21.0 | 12.0 | có | có |"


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


def test_utility_report(tmp_path):
    cfg = ci.stamp(ci.load_config("p006-humaneval", 42))
    (tmp_path / "config.json").write_text(json.dumps(cfg))
    (tmp_path / "result.json").write_text(json.dumps({"status": "complete", "errors": []}))
    (tmp_path / "samples.csv").write_text("dataset,condition\n")
    rows = ["dataset,condition,temperature,prompt,n,passed"]
    rows += [f"humaneval,{c},{temp},{i},5,{5 * (i < 62)}" for c in ("lpo", "sft", "base") for temp in (0.2, 0.6) for i in range(164)]
    (tmp_path / "utility.csv").write_text("\n".join(rows) + "\n")
    text, failures = report.report([tmp_path])
    assert "| lpo | 37.8 (30.5–45.1) | 38.9 | 37.8 (30.5–45.1) | 58.5 (ngoài CI) |" in text
    assert len(failures) == 3  # P@5 of each model; every P@1 is inside
    (tmp_path / "utility.csv").write_text("\n".join(rows[:-1]) + "\n")
    with pytest.raises(SystemExit, match="thiếu"):
        report.report([tmp_path])


def test_repair_run_completes_a_failed_one(monkeypatch, tmp_path):
    """MBXP ran out of memory on LPO: what finished is kept, LPO comes from another run of the same seed."""
    monkeypatch.setattr(ci, "git", lambda *a: "" if a[0] == "status" else "0" * 40)

    def run(name, config, seed, conds, status):
        cfg = dict(ci.stamp(ci.load_config(config, seed)), run_id=name)
        d = tmp_path / name
        d.mkdir()
        (d / "config.json").write_text(json.dumps(cfg))
        scores = [{"dataset": "mbxp", "condition": c, "temperature": t} for c in conds for t in (0.2, 0.6)]
        (d / "result.json").write_text(json.dumps({"status": status, "errors": ["x"], "scores": scores}))
        (d / "samples.csv").write_text("dataset,condition\n")
        (d / "utility.csv").write_text("\n".join(["dataset,condition,temperature,prompt,n,passed"] + [
            f"mbxp,{c},{t},{i},5,{5 * (i < 130)}" for c in conds for t in (0.2, 0.6) for i in range(260)]) + "\n")
        return d
    failed = [run(f"f{s}", "p006-mbxp", s, ["sft", "base"], "failed") for s in (42, 43)]
    repair = [run(f"r{s}", "p006-mbxp-lpo", s, ["lpo"], "complete") for s in (42, 43)]
    with pytest.raises(SystemExit, match="chưa hoàn tất"):
        report.report(failed[:1])
    text = seeds.seeds(failed + repair)
    assert all(f"| P@1, {c} | 50.0 / 50.0 | 50.0 ± 0.0 |" in text for c in ("base", "sft", "lpo"))
    with pytest.raises(SystemExit, match="cùng cấu hình"):
        seeds.seeds(failed + repair[:1])
    with pytest.raises(SystemExit, match="trùng"):
        seeds.seeds(failed + repair + repair[:1])


def test_jobs_of_a_session(monkeypatch, tmp_path):
    """Setup runs once; a failed condition does not stop later jobs; every job gets its own zip; a failed preflight stops all."""
    import kaggle_run as k
    calls = []

    class FakeJob:
        def __init__(self, cfg, ds, cond, limit=None, tag="full", temperature=None):
            self.ds, self.cond, self.temperature, self.key = ds, cond, temperature, f"{tag}-{ds}-{cond}"
            self.scan = self
            calls.append((k.WORK[-4:], self.key))

        def poll(self):
            return 0

        def generate(self):
            if self.key == bad:
                raise RuntimeError("boom")

        def finish(self):
            return {"dataset": self.ds, "condition": self.cond, "samples": []}

    monkeypatch.setattr(k, "Job", FakeJob)
    monkeypatch.setattr(k, "setup", lambda cfg: calls.append("setup") or {"gpu": []})
    monkeypatch.setattr(subprocess, "run", lambda *a, **kw: subprocess.CompletedProcess(a, 0))
    monkeypatch.setattr(ci, "git", lambda *a: "" if a[0] == "status" else "0" * 40)
    for bad, zips, status in (("full-seceval-sft", 2, ["failed", "complete"]), ("preflight-seceval-lpo", 1, ["failed"])):
        calls.clear()
        root = tmp_path / bad
        (root / "final").mkdir(parents=True)
        ci.session(["p006-seceval:43", "p006-llmseceval:44"], root)
        monkeypatch.setattr(k, "TMP", str(root))
        monkeypatch.setattr(k, "FINAL", str(root / "final"))
        assert k.main() == 1
        assert calls.count("setup") == 1
        done = sorted((root / "final").iterdir(), key=lambda p: "llms" in p.name)
        assert len(done) == zips
        assert [json.loads(zipfile.ZipFile(p).read("result.json"))["status"] for p in done] == status
        assert sum(c[1].startswith("preflight") for c in calls if c != "setup") == 1
