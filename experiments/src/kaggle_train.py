"""Runs on Kaggle (GPU T4 x2): train one model with the authors' script, then generate and score with kaggle_run.

One session = one model. A rehearsal goes first through the whole path (a few steps on the longest examples, two prompts),
so that a bug or a lack of memory shows within minutes. The adapter is kept in a zip of its own.
"""
import csv
import json
import math
import os
import shutil
import subprocess
import sys

import kaggle_run as k

ARGS = {
    "sft": ["sft.py", "--train", "{train}", "--val", "{val}", "--model", "{base}", "--adapter", "--bnb",
            "--learning_rate", "1e-4", "--epochs", "2", "--out", "{out}"],
    # {base} is the merged SFT model, which is what --load_peft_model builds
    "lpo": ["pref_op.py", "--base_model_path", "{base}", "--train_path", "{train}", "--eval_path", "{val}",
            "--use_masked_po", "True", "--seed", "{seed}", "--output_dir", "{out}"],
}

# drops the copies of the base weights that peft stores next to an adapter on lm_head
STRIP = """
import sys
from safetensors.torch import load_file, save_file
t = load_file(sys.argv[1])
save_file({n: w.half().contiguous() for n, w in t.items() if "lora_" in n}, sys.argv[2])
"""


def download(cfg):
    os.makedirs(f"{k.TMP}/data")
    for split in ("train", "val"):
        d = cfg["data"][split]
        url = f"https://huggingface.co/datasets/StonyBrookNLP/DiSCo/resolve/{cfg['data']['revision']}/{d['file']}"
        k.run(["curl", "-sfL", "--retry", "5", url, "-o", f"{k.TMP}/data/{split}.csv"], tries=4)
        if k.sha256(f"{k.TMP}/data/{split}.csv") != d["sha256"]:
            raise RuntimeError(f"{d['file']}: SHA-256 khác cấu hình")
    csv.field_size_limit(10**9)
    with open(f"{k.TMP}/data/train.csv", newline="") as f:
        head, *rows = csv.reader(f)
    rows.sort(key=lambda r: -sum(map(len, r)))
    with open(f"{k.TMP}/data/longest.csv", "w", newline="") as f:
        csv.writer(f).writerows([head, *rows[:64]])


def train(cfg, name, data, max_steps=None):
    """Returns (folder of the adapter, measurements)."""
    t, out, metrics = cfg["train"], f"{k.TMP}/models/{name}", f"{k.OUT}/{name}.json"
    sft = t["script"] == "sft"
    fill = {"train": f"{k.TMP}/data/{data}.csv", "val": f"{k.TMP}/data/val.csv", "out": out, "seed": cfg["seed"],
            "base": f"{k.HF}/starcoder2-7b" if sft else f"{k.TMP}/sft-merged"}
    args = [a.format(**fill) for a in ARGS[t["script"]]]
    for key, value in t.get("args", {}).items():
        args += [f"--{key}", str(value)]
    env = dict(os.environ, HF_HOME=f"{k.TMP}/cache-train", TOKENIZERS_PARALLELISM="false",
               PYTORCH_CUDA_ALLOC_CONF="expandable_segments:True",
               P006_TRAIN=json.dumps({"quant": sft, "max_steps": max_steps, "metrics": metrics, "seed": cfg["seed"]}))
    if sft:
        env["CUDA_VISIBLE_DEVICES"] = "0"
    k.run([k.PY, f"{k.SRC}/train_shim.py", *args], log=f"{k.OUT}/logs/{name}.log", cwd=k.REPO, env=env)
    with open(metrics) as f:
        m = json.load(f)
    if not m["finite"] or m["lora_B_moved"] != m["lora_B"]:
        raise RuntimeError(f"{name}: trọng số không hữu hạn hoặc có lớp LoRA không được học")
    m["steps"] = len(m["seconds"])
    # a step whose fp16 gradient overflows is skipped by the loss scaler
    m["skipped_steps"] = sum(not math.isfinite(x.get("grad_norm") or 0) for x in m["log"])
    print(name, {x: m[x] for x in ("steps", "skipped_steps", "peak_gb")}, "s:", round(sum(m["seconds"])), flush=True)
    return out, m


def install(cfg, adapter):
    """Put our adapter where kaggle_run looks for the released one."""
    kind = "sft" if cfg["train"]["script"] == "sft" else "lpo"
    target = f"{k.HF}/{kind}"
    if os.path.islink(target):
        os.remove(target)
    elif os.path.isdir(target):
        shutil.rmtree(target)
    os.symlink(adapter, target)
    if kind == "sft":
        shutil.rmtree(f"{k.TMP}/sft-merged")
        k.run([k.PY, "-c", k.MERGE, f"{k.HF}/starcoder2-7b", target, f"{k.TMP}/sft-merged"], log=f"{k.OUT}/logs/merge.log")


def keep(cfg, adapter):
    folder = f"{k.TMP}/keep"
    os.makedirs(folder)
    k.run([k.PY, "-c", STRIP, f"{adapter}/adapter_model.safetensors", f"{folder}/adapter_model.safetensors"])
    for name in ("adapter_config.json",):
        shutil.copy(f"{adapter}/{name}", folder)
    shutil.copy(f"{k.OUT}/config.json", folder)
    shutil.make_archive(f"{k.FINAL}/adapter_{cfg['run_id']}", "zip", folder)


def main():
    job = f"{k.TMP}/job1"
    with open(f"{job}/out/config.json") as f:
        cfg = json.load(f)
    k.WORK, k.OUT = f"{k.TMP}/rehearsal", f"{k.TMP}/rehearsal/out"
    os.makedirs(f"{k.OUT}/logs")
    real = k.FINAL
    extra = {}
    try:
        environment = k.setup(cfg, "requirements-train.txt")
        download(cfg)
        # the loss scaler skips several of the first LPO steps (fp16 overflow), so two steps may teach nothing
        adapter, _ = train(cfg, "rehearsal", "longest", 2 if cfg["train"]["script"] == "sft" else 10)
        install(cfg, adapter)
        k.FINAL = k.WORK  # its zip is not a result
        code, _ = k.run_config(dict(cfg, limit_prompts=2, run_id="rehearsal"), None, environment)
        if code:
            raise RuntimeError("chạy thử toàn bộ quy trình bị lỗi, xem log phía trên")
        shutil.rmtree(adapter)
        k.FINAL, k.WORK, k.OUT = real, job, f"{job}/out"
        os.makedirs(f"{k.OUT}/logs")
        adapter, extra["train"] = train(cfg, "train", "train")
        keep(cfg, adapter)
        install(cfg, adapter)
    except Exception as e:
        k.FINAL, k.WORK, k.OUT = real, job, f"{job}/out"
        os.makedirs(f"{k.OUT}/logs", exist_ok=True)
        if os.path.isdir(f"{k.TMP}/rehearsal/out/logs"):
            shutil.copytree(f"{k.TMP}/rehearsal/out/logs", f"{k.OUT}/logs/rehearsal", dirs_exist_ok=True)
        result = {"run_id": cfg["run_id"], "status": "failed", "errors": [f"{type(e).__name__}: {e}"], "scores": [], **extra}
        with open(f"{k.OUT}/result.json", "w") as f:
            json.dump(result, f, indent=1, ensure_ascii=False)
        with open(f"{k.OUT}/samples.csv", "w") as f:
            f.write("dataset,condition\n")
        shutil.copy(shutil.make_archive(f"{job}/pack", "zip", k.OUT), f"{k.FINAL}/{cfg['run_id']}.zip")
        print(result["errors"], flush=True)
        return 1
    return k.run_config(cfg, None, environment, extra)[0]


if __name__ == "__main__":
    sys.exit(main())
