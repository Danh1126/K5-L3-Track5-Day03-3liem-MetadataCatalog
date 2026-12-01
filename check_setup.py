#!/usr/bin/env python3
"""Kiểm tra môi trường trước buổi học (chỉ dùng thư viện chuẩn, không cần pip).

    python3 check_setup.py

Kiểm Python, các thư mục của lab, rồi chạy thử pipeline một lần (tự sinh dữ liệu nếu chưa có).
In OK cho từng mục; mục nào THIẾU thì làm theo gợi ý kèm theo.
"""
from __future__ import annotations

import sqlite3
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def kiem(ten: str, ok: bool, goi_y: str = "") -> bool:
    print(f"  [{'OK' if ok else 'THIẾU'}] {ten}" + ("" if ok else f"  → {goi_y}"))
    return ok


def main() -> int:
    print("Kiểm tra môi trường Lab Ngày 3")
    v = sys.version_info
    if not kiem(f"Python {v.major}.{v.minor} (cần 3.9+)", v >= (3, 9), "cài Python 3.9 trở lên"):
        return 1
    kiem(f"SQLite {sqlite3.sqlite_version} có sẵn trong Python", True)
    tot = True
    for rel in ("du-lieu/sql", "scripts/chay_pipeline.py", "scripts/lineage.py",
                "capstone/catalog", "ngay-03/lab-catalog.md"):
        tot &= kiem(rel, (ROOT / rel).exists(), "tải lại repo từ fork của nhóm")
    if not tot:
        return 1
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "chay_pipeline.py")],
                       capture_output=True, text=True, encoding="utf-8")
    if not kiem("chạy thử scripts/chay_pipeline.py", r.returncode == 0,
                "xem lỗi bên dưới, rồi chạy: python3 scripts/chay_pipeline.py"):
        print(r.stdout[-2000:] + r.stderr[-2000:])
        return 1
    kiem("dashboard_doanh_thu.csv đã ghi",
         (ROOT / "du-lieu" / "ket-qua" / "dashboard_doanh_thu.csv").exists(), "chạy lại pipeline")
    print("Sẵn sàng. Mở docs/lab/lab-ngay-3.html trong trình duyệt khi vào Lab 3.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
