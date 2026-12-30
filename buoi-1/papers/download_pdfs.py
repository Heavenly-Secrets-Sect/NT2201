#!/usr/bin/env python3
"""Tải PDF từ arXiv theo papers.json vào <hướng>/pdf/ (thư mục này đã được gitignore).

Dùng: python3 buoi-1/papers/download_pdfs.py [tên-hướng ...]
Chạy lại thì chỉ tải các file còn thiếu. Có nghỉ giữa các lần tải để tôn trọng arXiv.
"""
import json
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main():
    wanted = set(sys.argv[1:])
    papers = json.loads((ROOT / "papers.json").read_text(encoding="utf-8"))
    unknown = wanted - {p["topic"] for p in papers}
    if unknown:
        sys.exit(f"Không có hướng: {', '.join(sorted(unknown))}")
    failed = []
    for p in papers:
        if wanted and p["topic"] not in wanted:
            continue
        out = ROOT / p["topic"] / "pdf" / f"{p['arxiv']}.pdf"
        if out.exists():
            continue
        out.parent.mkdir(parents=True, exist_ok=True)
        try:
            with urllib.request.urlopen(f"https://arxiv.org/pdf/{p['arxiv']}", timeout=60) as r:
                data = r.read()
            if not data.startswith(b"%PDF"):
                raise ValueError("không phải PDF")
            tmp = out.with_suffix(".part")
            tmp.write_bytes(data)
            tmp.rename(out)
            print("OK  ", p["arxiv"], p["title"][:70], flush=True)
        except Exception as e:
            failed.append(p["arxiv"])
            print("LỖI ", p["arxiv"], e, flush=True)
        time.sleep(3)
    if failed:
        sys.exit(f"Lỗi {len(failed)} file: {' '.join(failed)}")


if __name__ == "__main__":
    main()
