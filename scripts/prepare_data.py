#!/usr/bin/env python3
"""Chuẩn bị dữ liệu Lab Ngày 3: kiểm tra đủ tệp, đối chiếu MANIFEST, nạp thử vào DuckDB.

    python scripts/prepare_data.py            # kiểm tra (học viên)
    python scripts/prepare_data.py --write    # ghi lại data/MANIFEST.json (chỉ giảng viên, sau khi đổi dữ liệu)

Dữ liệu là giả lập (seed cố định) và đã nằm sẵn trong ``data/``; không cần tải gì.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from labkit.data import DATA, TABLES, check_manifest, connect  # noqa: E402


def write_manifest() -> None:
    """Ghi ``data/MANIFEST.json``: số dòng dữ liệu, số byte và SHA-256 của từng tệp CSV."""
    files = []
    for rel in sorted(TABLES.values()):
        path = DATA / rel
        with path.open(encoding="utf-8", newline="") as fh:
            rows = sum(1 for _ in csv.reader(fh)) - 1
        files.append({"path": rel, "rows": rows, "bytes": path.stat().st_size,
                      "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
    out = {"dataset": "CaseCo (giả lập) · kho 30 bảng, query log 4 tuần, metadata hiện trạng", "files": files}
    (DATA / "MANIFEST.json").write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Đã ghi data/MANIFEST.json ({len(files)} tệp)")


def main() -> None:
    """Đối chiếu MANIFEST rồi nạp thử mọi bảng; thoát mã 1 nếu có tệp khác manifest."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--write", action="store_true", help="ghi lại MANIFEST.json (giảng viên)")
    if ap.parse_args().write:
        write_manifest()
        return
    print("1/2 Đối chiếu MANIFEST")
    if not check_manifest():
        sys.exit(1)
    print("2/2 Nạp thử vào DuckDB")
    connect()
    print("Xong. Chạy tiếp: python check_setup.py")


if __name__ == "__main__":
    main()
