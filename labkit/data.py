"""Nạp dữ liệu giả lập CaseCo Ngày 3 vào DuckDB và đối chiếu MANIFEST."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

#: 30 bảng nghiệp vụ của kho CaseCo (phạm vi catalog và KPI độ phủ).
BUSINESS_TABLES: list[str] = [
    "customers", "drivers", "vehicles", "trips", "payments", "invoices", "cskh_tickets",
    "loan_applications", "loans", "repayments", "dms_events", "chatbot_sessions",
    "stg_trips", "stg_payments", "stg_customers",
    "dim_customer", "dim_driver", "dim_vehicle", "dim_date", "dim_branch",
    "fct_trips", "fct_revenue_daily", "fct_loan_performance",
    "credit_score_model_out", "driver_features",
    "rev_final", "rev_final_v2", "revenue_new_DO_NOT_USE", "ref_branches", "ref_partners",
]

#: Bảng metadata dùng để chấm điểm ưu tiên và tính độ phủ (không đưa vào catalog).
META_TABLES: list[str] = [
    "query_log", "bao_cao_dieu_hanh", "mo_hinh_va_agent", "raci_mau_n2", "catalog_hien_trang",
    "mdm_ung_vien_trung",
]

#: Tên view DuckDB → tệp CSV trong ``data/``.
TABLES: dict[str, str] = {t: f"{t}.csv" for t in BUSINESS_TABLES + META_TABLES}


def connect(verbose: bool = True):
    """Mở một kết nối DuckDB trong bộ nhớ, mỗi tệp CSV là một view cùng tên.

    Args:
        verbose: in danh sách view và số dòng.

    Returns:
        ``duckdb.DuckDBPyConnection`` dùng được với ``con.sql("...").df()``.
    """
    import duckdb

    con = duckdb.connect()
    for name, rel in TABLES.items():
        path = DATA / rel
        if not path.exists():
            raise FileNotFoundError(f"Thiếu {path}. Chạy: python scripts/prepare_data.py")
        con.sql(f'CREATE VIEW "{name}" AS SELECT * FROM read_csv_auto(\'{path.as_posix()}\', header=true)')
        if verbose:
            n = con.sql(f'SELECT count(*) FROM "{name}"').fetchall()[0][0]
            print(f"  {name:<24} {n:>7} dòng")
    return con


def columns() -> dict[str, list[str]]:
    """Đọc dòng tiêu đề của 30 bảng nghiệp vụ.

    Returns:
        ``{tên_bảng: [tên_cột, ...]}``, dùng để kiểm tra liên kết thuật ngữ ↔ cột.
    """
    out: dict[str, list[str]] = {}
    for t in BUSINESS_TABLES:
        with (DATA / TABLES[t]).open(encoding="utf-8", newline="") as fh:
            out[t] = next(csv.reader(fh))
    return out


def _sha256(path: Path) -> str:
    """Băm SHA-256 một tệp."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_manifest(verbose: bool = True) -> bool:
    """Đối chiếu từng tệp trong ``data/`` với ``data/MANIFEST.json`` (số byte, SHA-256).

    Args:
        verbose: in kết quả từng tệp.

    Returns:
        True nếu mọi tệp khớp.
    """
    manifest = json.loads((DATA / "MANIFEST.json").read_text(encoding="utf-8"))
    ok = True
    for f in manifest["files"]:
        path = DATA / f["path"]
        good = path.exists() and path.stat().st_size == f["bytes"] and _sha256(path) == f["sha256"]
        ok &= good
        if verbose:
            print(f"  [{'OK' if good else 'KHÁC'}] {f['path']}")
    if verbose:
        print("Khớp MANIFEST" if ok else "CẢNH BÁO: dữ liệu KHÁC manifest; dừng lại và báo giảng viên")
    return ok
