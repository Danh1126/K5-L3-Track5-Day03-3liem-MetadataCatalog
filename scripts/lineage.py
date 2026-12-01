#!/usr/bin/env python3
"""Lineage tự động: đọc các file SQL của pipeline và suy ra bảng nào sinh ra bảng nào.

    python3 scripts/lineage.py                       # in danh sách cạnh
    python3 scripts/lineage.py --tac-dong thanh_toan # bảng nào phía sau bị ảnh hưởng nếu thanh_toan đổi
    python3 scripts/lineage.py --ghi                 # ghi capstone/catalog/lineage-tu-dong.md

Chỉ đọc ``du-lieu/sql/0*.sql`` (các bước của pipeline), không đọc ``phan-tich/``.
Công cụ chỉ thấy những gì nằm trong SQL: bước nào chạy ngoài SQL (ví dụ ứng dụng tự ghi bảng
chuyến đi từ nhật ký sự kiện) thì không có trong kết quả. Đó là lý do vẫn phải vẽ tay và so sánh.

Khi ghi file, công cụ cũng đối chiếu với catalog ``capstone/catalog/README.md`` và cảnh báo
bộ dữ liệu nào xuất hiện trong lineage mà chưa có dòng trong catalog.
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SQL = ROOT / "du-lieu" / "sql"
CATALOG = ROOT / "capstone" / "catalog" / "README.md"
OUT = ROOT / "capstone" / "catalog" / "lineage-tu-dong.md"

CREATE = re.compile(r"\bCREATE\s+(?:TABLE|VIEW)\s+(?:IF\s+NOT\s+EXISTS\s+)?([A-Za-z_][\w]*)\s+AS\b", re.I)
SOURCE = re.compile(r"\b(?:FROM|JOIN)\s+([A-Za-z_][\w]*)", re.I)
CTE = re.compile(r"(?:\bWITH|,)\s*([A-Za-z_][\w]*)\s+AS\s*\(", re.I)


def strip_comments(text: str) -> str:
    text = re.sub(r"/\*.*?\*/", " ", text, flags=re.S)
    return re.sub(r"--[^\n]*", " ", text)


def edges() -> list[tuple[str, str, str]]:
    """(nguồn, đích, file) cho mỗi cạnh tìm thấy, theo thứ tự file."""
    out = []
    for f in sorted(SQL.glob("0*.sql")):
        text = strip_comments(f.read_text(encoding="utf-8"))
        for stmt in text.split(";"):
            m = CREATE.search(stmt)
            if not m:
                continue
            target = m.group(1)
            ctes = {c.lower() for c in CTE.findall(stmt)}
            seen = []
            for src in SOURCE.findall(stmt):
                if src.lower() in ctes or src == target or src in seen:
                    continue
                seen.append(src)
                out.append((src, target, f.name))
    return out


def downstream(start: str, es) -> list[str]:
    nxt: dict[str, list[str]] = {}
    for a, b, _ in es:
        nxt.setdefault(a, []).append(b)
    seen, order, q = {start}, [], deque([start])
    while q:
        for b in nxt.get(q.popleft(), []):
            if b not in seen:
                seen.add(b)
                order.append(b)
                q.append(b)
    return order


def catalog_names() -> set[str]:
    if not CATALOG.exists():
        return set()
    names = set()
    for line in CATALOG.read_text(encoding="utf-8").splitlines():
        if line.startswith("|"):
            first = line.strip("|").split("|")[0].strip().strip("`")
            if re.fullmatch(r"[a-z_][a-z0-9_]*", first):
                names.add(first)
    return names


def write_md(es) -> list[str]:
    nodes = list(dict.fromkeys([n for a, b, _ in es for n in (a, b)]))
    known = catalog_names()
    missing = [n for n in nodes if n not in known]
    lines = [
        "# Lineage tự động · sinh từ SQL",
        "",
        "> Ví dụ hư cấu ở CaseCo. File này do `python3 scripts/lineage.py --ghi` sinh ra từ "
        "`du-lieu/sql/0*.sql`. Đừng sửa tay: sửa SQL rồi chạy lại.",
        "",
        "```mermaid",
        "flowchart LR",
        *[f"    {a} --> {b}" for a, b, _ in es],
        "```",
        "",
        "| Nguồn | Đích | Tìm thấy trong |",
        "| --- | --- | --- |",
        *[f"| {a} | {b} | `du-lieu/sql/{f}` |" for a, b, f in es],
        "",
        "## Đối chiếu với catalog",
        "",
    ]
    if missing:
        lines += [f"- Cảnh báo: `{n}` có trong lineage nhưng chưa có dòng trong `README.md`." for n in missing]
    else:
        lines.append("- Mọi bộ dữ liệu trong lineage đều đã có dòng trong catalog.")
    lines += [
        "",
        "## So với lineage vẽ tay",
        "",
        "> Ghi ít nhất một khác biệt giữa sơ đồ này và sơ đồ vẽ tay, và vì sao công cụ không thấy "
        "(hoặc vì sao nhóm vẽ sai). Có thể ghi ở đây hoặc ở mục cuối của `lineage-doanh-thu-theo-kenh.md`.",
        "",
        "-",
        "",
    ]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    if OUT.exists():  # giữ phần nhóm đã viết ở mục "So với lineage vẽ tay"
        old = OUT.read_text(encoding="utf-8")
        mark = "## So với lineage vẽ tay"
        if mark in old:
            lines = lines[: lines.index(mark)] + old[old.index(mark):].splitlines() + [""]
    OUT.write_text("\n".join(lines).rstrip("\n") + "\n", encoding="utf-8")
    return missing


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--tac-dong", metavar="BANG", help="liệt kê các bộ dữ liệu phía sau bị ảnh hưởng")
    ap.add_argument("--ghi", action="store_true", help="ghi capstone/catalog/lineage-tu-dong.md")
    args = ap.parse_args()
    es = edges()
    if not es:
        print("Không tìm thấy câu CREATE TABLE … AS nào trong du-lieu/sql/0*.sql")
        return 1
    if args.tac_dong:
        names = {n for a, b, _ in es for n in (a, b)}
        if args.tac_dong not in names:
            print(f"'{args.tac_dong}' không xuất hiện trong lineage. Có: {', '.join(sorted(names))}")
            return 1
        imp = downstream(args.tac_dong, es)
        print(f"Nếu {args.tac_dong} đổi, các bộ dữ liệu phía sau bị ảnh hưởng ({len(imp)}):")
        for n in imp:
            print(f"  - {n}")
        return 0
    print(f"{len(es)} cạnh tìm thấy trong SQL:")
    for a, b, f in es:
        print(f"  {a} --> {b}    ({f})")
    if args.ghi:
        missing = write_md(es)
        print(f"\nĐã ghi {OUT.relative_to(ROOT)}")
        for n in missing:
            print(f"  Cảnh báo: {n} có trong lineage nhưng chưa có dòng trong catalog")
    return 0


if __name__ == "__main__":
    sys.exit(main())
