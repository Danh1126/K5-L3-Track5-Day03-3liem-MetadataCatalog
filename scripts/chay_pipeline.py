#!/usr/bin/env python3
"""Chạy pipeline doanh thu CaseCo bằng SQLite có sẵn trong Python (không cần cài gì).

    python3 scripts/chay_pipeline.py

1. Nạp ``du-lieu/raw/*.csv`` (tự chạy ``tao_du_lieu.py`` nếu chưa có).
2. Chạy lần lượt ``du-lieu/sql/01_*.sql`` … ``05_*.sql``.
3. In dashboard doanh thu theo tuần và kết quả các truy vấn trong ``du-lieu/sql/phan-tich/``.
4. Ghi ``du-lieu/ket-qua/dashboard_doanh_thu.csv`` và ``phan_bo_ngan_sach.csv``.

Sửa một file SQL rồi chạy lại để xem con số đổi thế nào.
"""
from __future__ import annotations

import csv
import sqlite3
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "du-lieu" / "raw"
SQL = ROOT / "du-lieu" / "sql"
OUT = ROOT / "du-lieu" / "ket-qua"
RAW_TABLES = ["su_kien_ung_dung", "chuyen_di", "thanh_toan",
              "tai_xe_ung_dung", "tai_xe_ho_so", "tai_xe_thanh_toan"]
INT_COLS = {"so_tien", "gia_cuoc_vnd"}


def so(n) -> str:
    return f"{int(n):,}".replace(",", ".")


def pct(x) -> str:
    if x is None:
        return ""
    s = f"{abs(x):.1f}".replace(".", ",")
    return ("+" if x >= 0 else "−") + s + "%"


def nap(con: sqlite3.Connection) -> None:
    if not all((RAW / f"{t}.csv").exists() for t in RAW_TABLES):
        print("Chưa có dữ liệu, chạy scripts/tao_du_lieu.py trước …")
        subprocess.run([sys.executable, str(ROOT / "scripts" / "tao_du_lieu.py")], check=True)
    for t in RAW_TABLES:
        with (RAW / f"{t}.csv").open(encoding="utf-8", newline="") as fh:
            rows = list(csv.reader(fh))
        header, data = rows[0], rows[1:]
        cols = ", ".join(f"{c} {'INTEGER' if c in INT_COLS else 'TEXT'}" for c in header)
        con.execute(f"CREATE TABLE {t} ({cols})")
        idx = [i for i, c in enumerate(header) if c in INT_COLS]
        for r in data:
            for i in idx:
                r[i] = int(r[i]) if r[i] != "" else None
        con.executemany(f"INSERT INTO {t} VALUES ({', '.join('?' * len(header))})", data)


def xuat(con: sqlite3.Connection, table: str) -> None:
    cur = con.execute(f"SELECT * FROM {table}")
    with (OUT / f"{table}.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow([d[0] for d in cur.description])
        w.writerows(cur.fetchall())


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    db = OUT / "caseco.sqlite"
    if db.exists():
        db.unlink()
    con = sqlite3.connect(db)
    nap(con)
    steps = sorted(SQL.glob("0*.sql"))
    for f in steps:
        try:
            con.executescript(f.read_text(encoding="utf-8"))
        except sqlite3.Error as e:
            print(f"LỖI ở {f.relative_to(ROOT)}: {e}")
            return 1
        print(f"  đã chạy {f.relative_to(ROOT)}")
    con.commit()

    print("\nDashboard doanh thu theo tuần (dashboard_doanh_thu)\n")
    print(f"{'Tuần bắt đầu':<13} {'Kênh':<13} {'Số chuyến':>9} {'Doanh thu (đồng)':>17} {'So tuần trước':>14}")
    for tuan, kenh, n, dt, p in con.execute(
            "SELECT tuan_bat_dau, kenh, so_chuyen, doanh_thu_vnd, thay_doi_pct "
            "FROM dashboard_doanh_thu ORDER BY kenh, tuan_bat_dau"):
        print(f"{tuan:<13} {kenh:<13} {so(n):>9} {so(dt):>17} {pct(p):>14}")

    print("\nPhân bổ ngân sách Marketing tuần tới (phan_bo_ngan_sach)\n")
    for tuan, kenh, dt, p in con.execute(
            "SELECT tuan_bat_dau, kenh, doanh_thu_vnd, ty_le_ngan_sach_pct FROM phan_bo_ngan_sach ORDER BY kenh"):
        print(f"  {kenh:<13} {so(dt):>14} đồng  →  {str(p).replace('.', ',')}% ngân sách")

    queries = sorted((SQL / "phan-tich").glob("*.sql"))
    if queries:
        print("\nCác truy vấn trong du-lieu/sql/phan-tich/\n")
        for f in queries:
            text = f.read_text(encoding="utf-8")
            label = next((ln.lstrip("- ").strip() for ln in text.splitlines() if ln.startswith("--")), f.stem)
            try:
                (val,) = con.execute(text).fetchone()
                print(f"  {so(val):>7}  {label}")
            except sqlite3.Error as e:
                print(f"  LỖI {f.name}: {e}")

    for t in ("dashboard_doanh_thu", "phan_bo_ngan_sach"):
        xuat(con, t)
    con.close()
    print("\nĐã ghi du-lieu/ket-qua/dashboard_doanh_thu.csv và phan_bo_ngan_sach.csv")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
