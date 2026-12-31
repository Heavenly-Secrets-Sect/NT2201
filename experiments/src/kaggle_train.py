"""Runs on Kaggle (GPU T4 x2): train with the authors' scripts through train_shim.py, one session per config."""
import json
import os
import shutil
import subprocess
import sys
import time

import kaggle_run as k

OUT, DATA = f"{k.TMP}/job1/out", f"{k.TMP}/data"
SFT_MERGED = f"{k.TMP}/sft-merged"
ARGS = {
    "sft": ["sft.py", "--train", f"{DATA}/train.csv", "--val", f"{DATA}/val.csv", "--model", f"{k.HF}/starcoder2-7b",
            "--adapter", "--bnb", "--learning_rate", "1e-4", "--epochs", "2", "--out"],
    # the released SFT adapter is merged beforehand, which is what --load_peft_model does
    "lpo": ["pref_op.py", "--base_model_path", SFT_MERGED, "--train_path", f"{DATA}/train.csv",
            "--eval_path", f"{DATA}/val.csv", "--loss_type", "simpo-kl", "--beta", "10.0", "--gamma", "5.4",
            "--loss_mask_val", "0.999999", "--learning_rate", "1e-5", "--use_masked_po", "True", "--output_dir"],
}


def setup(cfg):
    k.checkout(cfg)
    k.packages("requirements-train.txt")
    os.makedirs(DATA)
    for split in ("train", "val"):
        d = cfg["data"][split]
        url = f"https://huggingface.co/datasets/StonyBrookNLP/DiSCo/resolve/{cfg['data']['revision']}/{d['file']}"
        k.run(["curl", "-sfL", "--retry", "5", url, "-o", f"{DATA}/{split}.csv"], tries=4)
        if k.sha256(f"{DATA}/{split}.csv") != d["sha256"]:
            raise RuntimeError(f"{d['file']}: SHA-256 khác cấu hình")
    models = {m: cfg["models"][m] for m in ("starcoder2-7b", "sft")}
    k.run([k.PY, "-c", k.DOWNLOAD, json.dumps(models), k.HF])
    os.environ.update(HF_HUB_OFFLINE="1", TOKENIZERS_PARALLELISM="false")
    k.run([k.PY, "-c", k.MERGE, f"{k.HF}/starcoder2-7b", f"{k.HF}/sft", SFT_MERGED], log=f"{OUT}/logs/merge.log")


def start(cfg, name, gpus):
    job = cfg["train"]["jobs"][name]
    env = dict(os.environ, CUDA_VISIBLE_DEVICES=",".join(map(str, gpus)), HF_HOME=f"{k.TMP}/cache-{name}",
               P006_TRAIN=json.dumps({"quant": job["quant"], "max_steps": cfg["train"].get("max_steps"),
                                      "metrics": f"{OUT}/{name}.json"}))
    cmd = [k.PY, f"{k.SRC}/train_shim.py", *ARGS[job["script"]], f"{k.TMP}/models/{name}"]
    print("$", name, " ".join(cmd[2:]), flush=True)
    with open(f"{OUT}/logs/{name}.log", "w") as log:
        return subprocess.Popen(cmd, cwd=k.REPO, env=env, stdout=log, stderr=subprocess.STDOUT)


def measured(cfg, name):
    with open(f"{OUT}/{name}.json") as f:
        m = json.load(f)
    if not m["finite"] or m["lora_B_moved"] != m["lora_B"]:
        raise RuntimeError(f"{name}: trọng số không hữu hạn hoặc có lớp LoRA không được học")
    if not os.path.exists(f"{k.TMP}/models/{name}/adapter_model.safetensors"):
        raise RuntimeError(f"{name}: không lưu được adapter")
    steady = m["seconds"][1:]  # the first step includes warm-up
    m["seconds_per_step"] = round(sum(steady) / len(steady), 1)
    m["full_hours"] = round(m["seconds_per_step"] * cfg["train"]["jobs"][name]["full_steps"] / 3600, 2)
    return m


def main():
    with open(f"{OUT}/config.json") as f:
        cfg = json.load(f)
    os.makedirs(f"{OUT}/logs")
    began = time.time()
    result = {"run_id": cfg["run_id"], "status": "failed", "errors": [], "train": {}}

    def save():
        result["elapsed_s"] = round(time.time() - began)
        with open(f"{OUT}/result.json", "w") as f:
            json.dump(result, f, indent=1, ensure_ascii=False)
        shutil.copy(shutil.make_archive(f"{k.TMP}/pack", "zip", OUT), f"{k.FINAL}/{cfg['run_id']}.zip")

    try:
        setup(cfg)
        save()
        for group in cfg["train"]["groups"]:
            running = {name: start(cfg, name, gpus) for name, gpus in group.items()}
            for name, p in running.items():
                try:
                    if p.wait():
                        with open(f"{OUT}/logs/{name}.log", errors="replace") as f:
                            tail = f.read()[-3000:]
                        print(tail, flush=True)
                        raise RuntimeError(f"{name}: exit {p.returncode}: {tail.strip().splitlines()[-1][-300:]}")
                    m = result["train"][name] = measured(cfg, name)
                    print(name, m["seconds_per_step"], "s/step", m["full_hours"], "h", m["peak_gb"], "GB", flush=True)
                except Exception as e:
                    result["errors"].append(str(e))
                save()
    except Exception as e:
        result["errors"].append(f"{type(e).__name__}: {e}")
    result["status"] = "failed" if result["errors"] else "complete"
    save()
    print(json.dumps({x: result[x] for x in ("run_id", "status", "errors", "elapsed_s")}, ensure_ascii=False))
    return int(bool(result["errors"]))


if __name__ == "__main__":
    sys.exit(main())
