"""Glue between the group's Kaggle CI (message-talisman) and the P006 runner.

  ci.py session <config>:<seed> ...       on Kaggle: run them one after another, one zip each in $CI_OUTPUT_DIR
  ci.py ingest  <zip> [<zip> ...]         on our machine: check the zips and fill runs/<run_id>/
"""
import argparse
import datetime
import json
import os
import pathlib
import re
import subprocess
import sys
import zipfile

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
KEEP = ["config.json", "result.json", "samples.csv", "utility.csv"]  # small enough for Git; logs and generations stay in the zip


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()


def load_config(name, seed):
    cfg = yaml.safe_load((ROOT / "configs/common.yaml").read_text())
    cfg.update(yaml.safe_load((ROOT / f"configs/{name}.yaml").read_text()))
    cfg["seed"] = seed
    for ds, conds in cfg.get("runs", {}).items():
        assert ds in cfg["datasets"], ds
        for c in conds:
            prompt = cfg["conditions"][c].get("prompt")
            assert not prompt or (ROOT / "prompts" / prompt).is_file(), prompt
    return cfg


def stamp(cfg):
    """Everything needed to trace a number back to the code that produced it."""
    dirty = bool(git("status", "--porcelain", "--", "configs", "prompts", "src"))
    now = datetime.datetime.now(datetime.timezone.utc)
    cfg["run_id"] = f"{now:%Y%m%d}_{cfg['experiment']}_{cfg['model']}_s{cfg['seed']}-{now:%H%M%S}"
    cfg["commit"] = git("rev-parse", "HEAD") + ("-dirty" if dirty else "")
    cfg["official"] = cfg["official"] and not dirty
    cfg["kernel"] = f"{os.environ.get('CI_REPO', 'local')} session {os.environ.get('CI_SESSION', '-')}"
    return cfg


def session(jobs, tmp=pathlib.Path("/kaggle/temp/p006")):
    parsed = [(job.split(":")[0], int(job.split(":")[1])) for job in jobs]
    assert len(set(parsed)) == len(parsed), "job trùng"
    for i, (name, seed) in enumerate(parsed, 1):
        cfg = stamp(load_config(name, seed))
        out = tmp / f"job{i}/out"
        out.mkdir(parents=True)
        (out / "config.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=1) + "\n")
        print("job", i, cfg["run_id"], "commit", cfg["commit"], flush=True)
    trains = "train" in cfg
    assert not trains or len(parsed) == 1, "mỗi session chỉ một việc huấn luyện"
    return subprocess.run([sys.executable, str(ROOT / "src" / ("kaggle_train.py" if trains else "kaggle_run.py"))]).returncode


def ingest(path):
    if pathlib.Path(path).name.startswith("adapter_"):
        raise SystemExit(f"{path}: đây là trọng số, không phải kết quả")
    with zipfile.ZipFile(path) as z:
        names = set(z.namelist())
        missing = [f for f in KEEP[:3] if f not in names]  # runs before 2027-01-01 have no utility.csv
        if missing:
            raise SystemExit(f"{path}: thiếu {missing}; xem logs/ trong zip")
        files = {f: z.read(f).decode() for f in KEEP if f in names}
    cfg, result = json.loads(files["config.json"]), json.loads(files["result.json"])
    if cfg["run_id"] != result["run_id"] or not re.fullmatch(r"[\w-]+", cfg["run_id"]):
        raise SystemExit(f"{path}: run_id không hợp lệ hoặc không khớp")
    run = ROOT / "runs" / cfg["run_id"]
    run.mkdir(parents=True)  # refuses to overwrite an earlier run
    for f, text in files.items():
        (run / f).write_text(text)
    print(run, result["status"], *result["errors"], sep="\n  ")
    return run


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("session")
    s.add_argument("jobs", nargs="+")
    s = sub.add_parser("ingest")
    s.add_argument("zips", nargs="+")
    a = p.parse_args()
    if a.cmd == "session":
        return session(a.jobs)
    for z in a.zips:
        ingest(z)
    return 0


if __name__ == "__main__":
    sys.exit(main())
