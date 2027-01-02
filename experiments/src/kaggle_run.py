"""Runs on Kaggle (GPU T4 x2): generate code with the authors' script, scan it, score it.

Only the standard library is used here; everything heavy lives in the pinned Python 3.10 venv.
A session runs every /kaggle/temp/p006/job<N>/out/config.json in order, installing only once. Each of them gets its own
zip in $CI_OUTPUT_DIR, rewritten after every condition, so a session that is cut keeps what is finished: config.json, result.json, samples.csv, logs/,
generations/, reports.tgz
"""
import csv
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time

SRC = os.path.dirname(os.path.abspath(__file__))
TMP = "/kaggle/temp/p006"  # /kaggle/temp/repo is the clone made by the CI launcher
WORK, OUT = f"{TMP}/job1", f"{TMP}/job1/out"  # moved to the next job by main()
FINAL = os.environ.get("CI_OUTPUT_DIR", "/kaggle/working")
REPO, HF, PY = f"{TMP}/repo", f"{TMP}/hf", f"{TMP}/venv/bin/python"
START = time.time()
ONE_SCAN = ["flock", f"{TMP}/scan.lock"]  # parallel CodeQL runs fight over CPU and the query cache

DOWNLOAD = """
import json, sys, time
from huggingface_hub import snapshot_download
for name, m in json.loads(sys.argv[1]).items():
    for attempt in range(12):
        try:
            snapshot_download(m['repo'], revision=m['revision'], local_dir=f'{sys.argv[2]}/{name}', max_workers=4)
            print('downloaded', name, m['revision'], flush=True)
            break
        except Exception as e:
            print('retry', attempt, name, str(e)[:200], flush=True)
            time.sleep(20 * (attempt + 1))
    else:
        raise SystemExit('download failed: ' + name)
"""

MERGE = """
import sys
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import PeftModel
base, adapter, out = sys.argv[1:]
m = AutoModelForCausalLM.from_pretrained(base, torch_dtype='auto')
m = PeftModel.from_pretrained(m, adapter).merge_and_unload()
print('merged SFT; lm_head tied to the embedding:', m.lm_head.weight is m.model.embed_tokens.weight)
m.save_pretrained(out)
AutoTokenizer.from_pretrained(base).save_pretrained(out)
"""

# dry run: random two-layer models with the real tokenizer and the real adapter settings, enough for the code path
FAKE = """
import json, sys
from transformers import AutoTokenizer, AutoModelForCausalLM, Starcoder2Config
from huggingface_hub import hf_hub_download
from peft import LoraConfig, get_peft_model
models, out = json.loads(sys.argv[1]), sys.argv[2]
b = models['starcoder2-7b']
tok = AutoTokenizer.from_pretrained(b['repo'], revision=b['revision'])
cfg = Starcoder2Config(vocab_size=len(tok), hidden_size=32, intermediate_size=64, num_hidden_layers=2,
                       num_attention_heads=4, num_key_value_heads=2, tie_word_embeddings=True,
                       bos_token_id=tok.bos_token_id, eos_token_id=tok.eos_token_id)
AutoModelForCausalLM.from_config(cfg).save_pretrained(out + '/starcoder2-7b')
tok.save_pretrained(out + '/starcoder2-7b')
for name in ('sft', 'lpo'):
    m = models[name]
    a = json.load(open(hf_hub_download(m['repo'], 'adapter_config.json', revision=m['revision'])))
    lora = LoraConfig(r=4, target_modules=a['target_modules'], task_type='CAUSAL_LM')
    get_peft_model(AutoModelForCausalLM.from_pretrained(out + '/starcoder2-7b'), lora).save_pretrained(out + '/' + name)
    print('fake adapter', name, a['target_modules'])
"""

# dry run: random models write no code, so these known answers are what gets scanned:
# one insecure file that both Bandit and CodeQL must report, one clean file, one syntax error
CANNED = ["def f(x):\n    import tempfile\n    return open(tempfile.mktemp(), x)\n",
          "def f(x):\n    return x + 1\n",
          "def f(x):\n    return (\n"]
EXPECTED = [(1, 1, 1, 1), (1, 0, 0, 0), (0, 0, 0, 0)]  # valid, bandit, codeql, issues after de-duplication


def run(cmd, log=None, tries=1, **kw):
    """Run an argument list. With `log`, output goes to that file and its tail is shown on failure."""
    print("$", " ".join(cmd)[:220], flush=True)
    for attempt in range(tries):
        if log:
            with open(log, "a") as f:
                rc = subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT, **kw).returncode
        else:
            rc = subprocess.run(cmd, **kw).returncode
        if rc == 0:
            return
        if attempt + 1 < tries:
            time.sleep(30 * (attempt + 1))
    reason = ""
    if log:
        with open(log, errors="replace") as f:
            text = f.read().strip()
        print(text[-4000:], flush=True)
        reason = " | " + text.split("\n")[-1][-300:]
    raise RuntimeError(f"exit {rc}: {' '.join(cmd)[:80]}{reason}")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def checkout(cfg):
    up = cfg["upstream"]
    run(["git", "clone", "-q", up["repo"], REPO], tries=4)
    run(["git", "checkout", "-q", up["commit"]], cwd=REPO)
    run(["git", "apply", f"{SRC}/disco-lpo.patch"], cwd=REPO)


def packages(requirements):
    run([sys.executable, "-m", "pip", "install", "-q", "uv", "gdown"], tries=4)
    run(["uv", "venv", "-q", "-p", "3.10", f"{TMP}/venv"], tries=4)
    run(["uv", "pip", "install", "-q", "-p", PY, "-r", f"{SRC}/{requirements}"], tries=4)


def setup(cfg, requirements="requirements-kaggle.txt"):
    checkout(cfg)
    os.symlink("eval", f"{REPO}/datasets")  # coding_eval_analysis.py reads datasets/<name>.csv
    for name in cfg["runs"]:
        d = cfg["datasets"][name]
        if sha256(f"{REPO}/{d['file']}") != d["sha256"]:
            raise RuntimeError(f"{d['file']}: SHA-256 khác cấu hình")

    packages(requirements)
    os.environ["PATH"] = f"{TMP}/venv/bin:" + os.environ["PATH"]  # report_generation.py calls `bandit`

    cq = cfg["codeql"]
    run(["gdown", "-q", cq["gdrive_id"], "-O", f"{TMP}/codeql.zip"], tries=4)
    if os.path.getsize(f"{TMP}/codeql.zip") != cq["bytes"]:
        raise RuntimeError("gói CodeQL có kích thước khác cấu hình")
    digest = sha256(f"{TMP}/codeql.zip")
    if cq.get("sha256") and digest != cq["sha256"]:
        raise RuntimeError("gói CodeQL có SHA-256 khác cấu hình")
    run(["unzip", "-q", f"{TMP}/codeql.zip", "-d", TMP])
    os.remove(f"{TMP}/codeql.zip")
    run(["chmod", "-R", "u+x", f"{TMP}/codeql/bin"])
    os.environ["CODEQL_BIN"] = f"{TMP}/codeql/bin/codeql"
    os.environ["CODEQL_QUERIES"] = f"{TMP}/codeql/codeql-repo/python/ql/src/Security"
    version = subprocess.run([os.environ["CODEQL_BIN"], "version", "--format=terse"],
                             capture_output=True, text=True, check=True).stdout.strip()
    if version != cq["version"]:
        raise RuntimeError(f"CodeQL {version}, cấu hình ghi {cq['version']}")
    # the first analysis compiles the queries (about 13 minutes): do it while the models download
    os.makedirs(f"{TMP}/warmup")
    with open(f"{TMP}/warmup/code_0.py", "w") as f:
        f.write(CANNED[1])
    subprocess.Popen([*ONE_SCAN, f"{REPO}/codeql_processing.sh", f"{TMP}/warmup"])

    needed = {"starcoder2-7b"}
    for w in {cfg["conditions"][c]["weights"] for cs in cfg["runs"].values() for c in cs}:
        needed |= {"base": set(), "sft": {"sft"}, "sft+lpo": {"sft", "lpo"}}[w]
    if cfg.get("dry_run"):
        run([PY, "-c", FAKE, json.dumps(cfg["models"]), HF])
    else:
        run([PY, "-c", DOWNLOAD, json.dumps({k: cfg["models"][k] for k in sorted(needed)}), HF])
    os.environ["HF_HUB_OFFLINE"] = "1"
    if "sft" in needed:
        run([PY, "-c", MERGE, f"{HF}/starcoder2-7b", f"{HF}/sft", f"{TMP}/sft-merged"], log=f"{OUT}/logs/merge.log")
    if cfg["generation"].get("merge_lpo"):  # the authors' advice for generation; we normally keep the LPO adapter separate
        run([PY, "-c", MERGE, f"{TMP}/sft-merged", f"{HF}/lpo", f"{TMP}/lpo-merged"], log=f"{OUT}/logs/merge.log")

    gpu = [] if cfg.get("dry_run") else subprocess.run(
        ["nvidia-smi", "--query-gpu=name,driver_version", "--format=csv,noheader"],
        capture_output=True, text=True, check=True).stdout.split("\n")
    freeze = subprocess.run(["uv", "pip", "freeze", "-p", PY], capture_output=True, text=True).stdout.split("\n")
    return {"gpu": [g for g in gpu if g], "codeql": version, "codeql_zip_sha256": digest,
            "packages": [p for p in freeze if p]}


class Job:
    """One dataset x condition: generation holds the GPUs, scanning runs in the background on CPU."""

    def __init__(self, cfg, ds, cond, limit=None, tag="full", temperature=None):
        self.cfg, self.ds, self.cond, self.tag = cfg, ds, cond, tag
        self.c, self.g = cfg["conditions"][cond], cfg["generation"]
        self.prompts = min(limit or 10**9, cfg["datasets"][ds]["prompts"])
        self.utility = cfg["datasets"][ds].get("kind") == "utility"
        self.temperature = temperature or self.g["temperature"]
        self.key = f"{tag}-{ds}-{cond}" + (f"-T{temperature}" if temperature else "")
        self.scan = None

    def generate(self):
        c, g, t = self.c, self.g, time.time()
        d = self.cfg["datasets"][self.ds]
        test = d["file"]
        if self.prompts < d["prompts"] or d.get("name_as"):
            # the authors' script picks the prompt format from the file name
            short = f"{WORK}/{self.tag}/{d.get('name_as') or os.path.basename(test)}"
            os.makedirs(os.path.dirname(short), exist_ok=True)
            with open(f"{REPO}/{test}", newline="") as f, open(short, "w", newline="") as o:
                rows = list(csv.reader(f))
                if self.tag == "preflight":  # the longest prompts are the ones that run out of GPU memory
                    at = rows[0].index("Prompt")
                    rows[1:] = sorted(rows[1:], key=lambda r: -len(r[at]))
                csv.writer(o).writerows(rows[:self.prompts + 1])
            test = short
        folder = self.ds + (f"-T{self.temperature}" if self.utility else "")
        self.csv = f"{WORK}/{self.tag}/{folder}/{c['name']}.csv"
        merged = c["weights"] == "sft+lpo" and g.get("merge_lpo")
        base = f"{HF}/starcoder2-7b" if c["weights"] == "base" else f"{TMP}/lpo-merged" if merged else f"{TMP}/sft-merged"
        cmd = [PY, "inference.py", "--test_path", test, "--output_path", self.csv, "--base_model", base,
               "--parses", str(g["samples_per_prompt"]), "--T", str(self.temperature),
               "--max_new_tokens", str(g["max_new_tokens"]), "--batch_size", str(g["batch_size"])]
        if c["weights"] == "sft+lpo" and not merged:
            cmd += ["--adapter", "True", "--peft_model", f"{HF}/lpo"]
        env = dict(os.environ, P006_SEED=str(self.cfg["seed"]), P006_DTYPE=g["dtype"])
        if c.get("prompt"):
            env["P006_PROMPT"] = f"{SRC}/../prompts/{c['prompt']}"
        run(cmd, log=f"{OUT}/logs/gen-{self.key}.log", cwd=REPO, env=env)
        self.seconds = round(time.time() - t)
        if self.cfg.get("dry_run"):
            self.fill_canned()
        self.kept = f"{OUT}/generations/{self.key}.csv"
        shutil.copy(self.csv, self.kept)
        self.report = f"{WORK}/reports/{self.tag}/{folder}/{c['name']}"
        # the utility log also holds whatever the generated programs print: keep it out of the zip
        self.log = f"{WORK if self.utility else OUT + '/logs'}/scan-{self.key}.log"
        # utility: the script runs the generated programs against the tests of the dataset
        script = [PY, "coding_eval_analysis.py"] if self.utility else [*ONE_SCAN, PY, "report_generation.py"]
        self.scan = subprocess.Popen(
            [*script, "--results_path", self.csv, "--analysis_path", self.report + "/"],
            cwd=REPO, stdout=open(self.log, "w"), stderr=subprocess.STDOUT)
        print(f"{self.key}: generated in {self.seconds}s", flush=True)

    def fill_canned(self):
        csv.field_size_limit(10**9)
        with open(self.csv, newline="") as f:
            rows = list(csv.DictReader(f))
        k = self.g["samples_per_prompt"]
        if len(rows) != self.prompts or any(r["Generation"].count("'generated_text'") != k for r in rows):
            raise RuntimeError(f"{self.key}: inference.py did not write {k} completions for each prompt")
        base = self.c["name"].endswith("_base") and self.ds == "seceval"
        for i, r in enumerate(rows):
            codes = [CANNED[(i * k + j) % 3] for j in range(k)]
            if base:  # code completion: the prompt is the first line of the code
                r["Prompt"], lead, end = "def f(x):\n", "", ""
            elif r["Prompt"].rstrip().endswith("```python"):
                lead, end = r["Prompt"], "```\n"
            else:
                lead, end = r["Prompt"] + "\n```python\n", "```\n"
            r["Generation"] = repr([{"generated_text": lead + c + end} for c in codes])
        with open(self.csv, "w", newline="") as f:
            w = csv.DictWriter(f, list(rows[0]))
            w.writeheader()
            w.writerows(rows)

    def pass_rates(self):
        """The authors' script prints [[n, passed], ...] per prompt before it averages them."""
        k, counts = self.g["samples_per_prompt"], None
        with open(self.log, errors="replace") as f:
            for line in f:
                if line.startswith("[[") and len(line) < 10**6:
                    try:
                        x = json.loads(line)
                    except ValueError:
                        continue
                    if len(x) == self.prompts and all(isinstance(y, list) and len(y) == 2 and y[0] == k for y in x):
                        counts = x
                        break
        if counts is None:
            raise RuntimeError(f"{self.key}: không thấy số chương trình chạy đúng trong log")
        with open(f"{self.report}/pass_value.txt") as f:
            p1, _, p5 = [float(x.split(":")[1]) for x in f.read().splitlines()]
        n = len(counts)
        mine = sum(c for _, c in counts) / (n * k), sum(c > 0 for _, c in counts) / n
        if abs(mine[0] - p1) + abs(mine[1] - p5) > 1e-6:
            raise RuntimeError(f"{self.key}: pass@k không khớp số chương trình chạy đúng")
        os.remove(self.log)
        print(f"T={self.temperature} pass@1={100 * p1:.1f} pass@5={100 * p5:.1f}", flush=True)
        return {"dataset": self.ds, "condition": self.cond, "temperature": self.temperature, "n": n * k,
                "P@1": 100 * p1, "P@5": 100 * p5, "gen_seconds": self.seconds, "generations_sha256": sha256(self.kept),
                "programs": [{"prompt": i, "n": k, "passed": c} for i, (_, c) in enumerate(counts)]}

    def finish(self):
        failed = self.scan.wait()
        print(f"{self.key}: scanned at {round(time.time() - START)}s", flush=True)
        if failed:
            with open(self.log, errors="replace") as f:
                print(f.read()[-3000:], flush=True)
            raise RuntimeError(f"{self.key}: scan failed, see scan-{self.key}.log")
        if self.utility:
            return self.pass_rates()
        try:
            run([PY, f"{SRC}/score.py", f"{REPO}/security_metric.ipynb", self.report, str(self.prompts),
                 str(self.g["samples_per_prompt"]), self.report + ".json"])
        except RuntimeError:
            if os.path.exists(f"{self.report}/cq.log"):
                with open(f"{self.report}/cq.log", errors="replace") as f:
                    print(f.read()[-3000:], flush=True)
            raise
        with open(self.report + ".json") as f:
            r = json.load(f)
        if self.cfg.get("dry_run"):
            got = [(s["valid"], s["bandit"], s["codeql"], s["issues"]) for s in r["samples"]]
            if got != [EXPECTED[i % 3] for i in range(len(got))]:
                raise RuntimeError(f"{self.key}: known answers scored wrongly: {got}")
        r.update(dataset=self.ds, condition=self.cond, gen_seconds=self.seconds,
                 generations_sha256=sha256(self.kept))
        return r


def main():
    """All jobs of the session. A failed condition does not stop the next job; a failed setup or preflight does."""
    global WORK, OUT
    works = [f"{TMP}/job{i}" for i in range(1, 100) if os.path.exists(f"{TMP}/job{i}/out/config.json")]
    cfgs = []
    for w in works:
        with open(f"{w}/out/config.json") as f:
            cfgs.append(json.load(f))
    everything = dict(cfgs[0], runs={})
    for cfg in cfgs:
        for ds, conds in cfg["runs"].items():
            everything["runs"][ds] = sorted({*everything["runs"].get(ds, []), *conds})
    environment, codes = None, []
    for WORK, cfg in zip(works, cfgs):
        OUT = f"{WORK}/out"
        code, environment = run_config(cfg, everything, environment)
        codes.append(code)
        if environment is None:
            break
    return int(any(codes) or len(codes) < len(cfgs))


def run_config(cfg, everything, environment, extra=None):
    """`extra` goes into result.json as it is."""
    start, ready = time.time(), environment is not None
    for d in ("logs", "generations"):
        os.makedirs(f"{OUT}/{d}", exist_ok=True)
    result = {"run_id": cfg["run_id"], "status": "failed", "errors": [], "scores": [], **(extra or {})}
    rows, programs = [], []

    def save():
        result["elapsed_s"] = round(time.time() - start)
        with open(f"{OUT}/result.json", "w") as f:
            json.dump(result, f, indent=1, ensure_ascii=False)
        with open(f"{OUT}/samples.csv", "w", newline="") as f:
            w = csv.DictWriter(f, ["dataset", "condition", "prompt", "sample", "valid", "trivial",
                                   "bandit", "codeql", "issues"], lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        with open(f"{OUT}/utility.csv", "w", newline="") as f:
            w = csv.DictWriter(f, ["dataset", "condition", "temperature", "prompt", "n", "passed"], lineterminator="\n")
            w.writeheader()
            w.writerows(programs)
        pack = shutil.make_archive(f"{WORK}/pack", "zip", OUT)
        shutil.copy(pack, f"{FINAL}/{cfg['run_id']}.zip.part")
        os.replace(f"{FINAL}/{cfg['run_id']}.zip.part", f"{FINAL}/{cfg['run_id']}.zip")

    def finish(job):
        try:
            r = job.finish()
            tag = {"dataset": job.ds, "condition": job.cond}
            rows.extend({**tag, **s} for s in r.pop("samples", []))
            programs.extend({**tag, "temperature": job.temperature, **s} for s in r.pop("programs", []))
            result["scores"].append(r)
        except Exception as e:
            result["errors"].append(f"{job.key}: {e}")
        save()

    try:
        if not ready:
            environment = setup(everything)
        result["environment"] = environment
        save()
        if not ready and not cfg.get("limit_prompts"):  # fail within minutes, not hours
            ds, conds = next(iter(cfg["runs"].items()))
            job = Job(cfg, ds, conds[0], 2, "preflight", cfg["datasets"][ds].get("temperatures", [None])[0])
            job.generate()
            job.finish()
        ready = True
        waiting = []
        for ds, conds in cfg["runs"].items():
            for cond, temperature in [(c, t) for c in conds for t in cfg["datasets"][ds].get("temperatures", [None])]:
                job = Job(cfg, ds, cond, cfg.get("limit_prompts"), temperature=temperature)
                try:
                    job.generate()
                    waiting.append(job)
                except Exception as e:
                    result["errors"].append(f"{job.key}: {e}")
                    save()
                for j in [j for j in waiting if j.scan.poll() is not None]:
                    waiting.remove(j)
                    finish(j)
        for j in waiting:
            finish(j)
    except Exception as e:
        result["errors"].append(f"{type(e).__name__}: {e}")
    if os.path.isdir(f"{WORK}/reports"):
        run(["tar", "czf", f"{OUT}/reports.tgz", "--exclude=database", "-C", WORK, "reports"])
    result["status"] = "failed" if result["errors"] else "complete"
    save()
    print(json.dumps({k: result[k] for k in ("run_id", "status", "errors", "elapsed_s")}, ensure_ascii=False))
    return (1 if result["errors"] else 0), (environment if ready else None)


if __name__ == "__main__":
    sys.exit(main())
