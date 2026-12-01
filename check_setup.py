#!/usr/bin/env python3
"""Kiểm tra môi trường trước buổi học: Python, thư viện, dữ liệu và một truy vấn thử.

    python check_setup.py

In OK cho từng mục; mục nào THIẾU thì làm theo gợi ý kèm theo.
"""
from __future__ import annotations

import importlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))


def kiem(ten: str, ok: bool, goi_y: str = "") -> bool:
    """In một dòng kết quả kiểm tra.

    Args:
        ten: tên mục kiểm.
        ok: kết quả.
        goi_y: câu gợi ý nếu thiếu.

    Returns:
        Chính ``ok``.
    """
    print(f"  [{'OK' if ok else 'THIẾU'}] {ten}" + ("" if ok else f"  → {goi_y}"))
    return ok


def main() -> None:
    """Chạy các kiểm tra và thoát với mã 1 nếu có mục thiếu."""
    print("Kiểm tra môi trường Lab Ngày 3")
    tot = kiem(f"Python {sys.version_info.major}.{sys.version_info.minor} (cần 3.10+)", sys.version_info >= (3, 10),
               "cài Python 3.10 trở lên")
    for mod, pip in [("duckdb", "duckdb"), ("pandas", "pandas"), ("yaml", "pyyaml"),
                     ("jupyterlab", "jupyterlab")]:
        try:
            importlib.import_module(mod)
            tot &= kiem(f"thư viện {mod}", True)
        except ImportError:
            tot &= kiem(f"thư viện {mod}", False, f"pip install {pip}   (hoặc: pip install -r requirements.txt)")
    if not tot:
        sys.exit("Còn thiếu: cài xong rồi chạy lại.")
    import labkit as L
    if not kiem("dữ liệu khớp data/MANIFEST.json", L.check_manifest(verbose=False),
                "chạy: python scripts/prepare_data.py để xem tệp nào khác"):
        sys.exit(1)
    con = L.connect(verbose=False)
    n = con.sql("SELECT count(*) FROM query_log").fetchall()[0][0]
    kiem(f"truy vấn thử: query_log có {n} truy vấn", n > 0, "dữ liệu rỗng: tải lại repo")
    print("Sẵn sàng. Mở: jupyter lab starter.ipynb")


if __name__ == "__main__":
    main()
