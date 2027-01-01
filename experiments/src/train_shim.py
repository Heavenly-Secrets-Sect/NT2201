"""Run one of the authors' training scripts unchanged on Kaggle's T4s: train_shim.py <sft.py|pref_op.py> <its arguments>.

$P006_TRAIN (JSON) = {"quant": bool, "max_steps": int or null, "metrics": path, "seed": int}. What changes, and nothing else:
- fp16 with loss scaling instead of bf16, which the T4 only emulates; the LoRA weights stay in float32
- "quant": 4-bit nf4 (what the authors use for SFT) so that one T4 is enough; otherwise the model spans all visible GPUs
- no evaluation, checkpoints or wandb while training
- `utils`, which sft.py imports but the repository does not contain
"""
import json
import os
import runpy
import sys
import time
import types

import peft
import torch
import transformers

OPT = json.loads(os.environ["P006_TRAIN"])
GPU = torch.cuda.is_available()  # False only in the local test with a tiny model


def wrap(owner, name, make):
    setattr(owner, name, make(getattr(owner, name)))


def loader(original):
    def from_pretrained(path, **kw):
        kw["torch_dtype"] = torch.float16 if GPU else torch.float32
        kw["device_map"] = {"": 0} if OPT["quant"] else "auto" if GPU else None
        kw.pop("quantization_config", None)
        if OPT["quant"]:
            kw["quantization_config"] = transformers.BitsAndBytesConfig(
                load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype=torch.float16)
        return original(path, **kw)
    return from_pretrained


def lora(original):
    def get_peft_model(*a, **kw):
        model = original(*a, **kw)
        for p in model.parameters():
            if p.requires_grad:
                p.data = p.data.float()  # loss scaling refuses fp16 gradients
        for m in model.modules():
            if hasattr(m, "base_layer") and hasattr(m, "lora_A"):  # lm_head is tied to an embedding on another GPU
                m.register_forward_pre_hook(lambda m, x: (x[0].to(m.base_layer.weight.device),) + tuple(x[1:]))
        return model
    return get_peft_model


def arguments(original):
    def init(self, *a, **kw):
        kw.pop("evaluation_strategy", None)
        kw.update(eval_strategy="no", save_strategy="no", report_to=[], fp16=GPU, bf16=False, seed=OPT["seed"], use_cpu=not GPU, logging_steps=1)
        if not GPU:
            kw["optim"] = "adamw_torch"
        if OPT["max_steps"]:
            kw["max_steps"] = OPT["max_steps"]
        original(self, *a, **kw)
    return init


class Measure(transformers.TrainerCallback):
    seconds = []

    def on_step_begin(self, *a, **kw):
        self.start = time.time()

    def on_step_end(self, *a, **kw):
        self.seconds.append(round(time.time() - self.start, 2))  # the loss is read back every step, so the GPU is done

    def on_train_end(self, args, state, control, model=None, **kw):
        trained = {n: p for n, p in model.named_parameters() if p.requires_grad}
        moved = [n for n, p in trained.items() if "lora_B" in n and p.abs().sum() > 0]  # lora_B starts at zero
        with open(OPT["metrics"], "w") as f:
            json.dump({
                "seconds": self.seconds,
                "log": [x for x in state.log_history if "loss" in x],
                "peak_gb": [round(torch.cuda.max_memory_reserved(i) / 2**30, 2) for i in range(torch.cuda.device_count())],
                "trainable": sum(p.numel() for p in trained.values()),
                "finite": all(bool(torch.isfinite(p).all()) for p in trained.values()),
                "lora_B": sum("lora_B" in n for n in trained), "lora_B_moved": len(moved),
                "lr": args.learning_rate, "batch": args.per_device_train_batch_size,
                "accumulation": args.gradient_accumulation_steps, "epochs": args.num_train_epochs,
            }, f, indent=1)


def trainer(original):
    def init(self, *a, **kw):
        original(self, *a, **kw)
        self.add_callback(Measure())
    return init


wrap(transformers.AutoModelForCausalLM, "from_pretrained", loader)
wrap(peft, "get_peft_model", lora)
wrap(transformers.TrainingArguments, "__init__", arguments)
wrap(transformers.Trainer, "__init__", trainer)
import trl  # noqa: E402  after the patches, because it copies peft.get_peft_model

wrap(trl.CPOConfig, "__init__", arguments)
sys.modules["utils"] = types.SimpleNamespace(find_all_linear_names=None, print_trainable_parameters=lambda m: m.print_trainable_parameters())
sys.argv = sys.argv[1:]
transformers.set_seed(OPT["seed"])  # sft.py creates the LoRA weights before any seed is set
sys.path.insert(0, os.getcwd())
runpy.run_path(sys.argv[0], run_name="__main__")
