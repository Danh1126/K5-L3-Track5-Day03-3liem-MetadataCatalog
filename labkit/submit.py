"""Kiểm tra hình thức bài Lab Ngày 3 trước khi đẩy lên fork và nộp link.

    python3 -m labkit            # mốc cuối buổi, repo ở thư mục hiện tại
    python3 -m labkit --ngay-4   # mốc trước buổi Ngày 4
    python3 -m labkit ĐƯỜNG_DẪN  # kiểm tra repo khác

Chỉ kiểm tra hình thức và các quy tắc đã ghi trong từng file (owner là chức danh, người duyệt
không ghi "hội đồng", mọi bộ dữ liệu trong lineage có dòng catalog...). Đúng sai về nội dung do
coach chấm theo ``RUBRIC.md``. Chỉ dùng thư viện chuẩn của Python 3.9+.
"""
from __future__ import annotations

import re
from pathlib import Path

THUAT_NGU = "capstone/thuat-ngu.md"
CATALOG = "capstone/catalog/README.md"
LINEAGE = "capstone/catalog/lineage-doanh-thu-theo-kenh.md"
LINEAGE_AUTO = "capstone/catalog/lineage-tu-dong.md"
GOLDEN = "capstone/catalog/golden-record-tai-xe.md"
CONTRACT = "capstone/catalog/hop-dong-chuyen-di.md"
LAB = "ngay-03/lab-catalog.md"
CHARTER = "capstone/van-hanh/charter-v0.md"
MATURITY = "capstone/van-hanh/muc-truong-thanh.md"
#: Mốc cuối buổi: năm file làm trong giờ lab. Mốc Ngày 4 thêm golden record, lineage tự động, charter, bảng trưởng thành.
REQUIRED_LAB = (THUAT_NGU, CATALOG, LINEAGE, CONTRACT, LAB)
REQUIRED = REQUIRED_LAB + (GOLDEN, LINEAGE_AUTO, CHARTER, MATURITY)

#: Mười một bộ dữ liệu có sẵn trong catalog mẫu; nhóm được thêm dòng, không được bỏ dòng.
DATASETS = ("su_kien_ung_dung", "chuyen_di", "thanh_toan", "stg_chuyen_di", "stg_thanh_toan",
            "doanh_thu_theo_kenh", "dashboard_doanh_thu", "phan_bo_ngan_sach",
            "tai_xe_ung_dung", "tai_xe_ho_so", "tai_xe_thanh_toan")
#: Ba bộ dữ liệu tài xế đi cùng golden record nên owner của chúng được kiểm ở mốc Ngày 4.
DRIVER_DATASETS = ("tai_xe_ung_dung", "tai_xe_ho_so", "tai_xe_thanh_toan")
AI_TAG = "[AI, chưa duyệt]"
MIN_TERMS_LAB = 2
MIN_TERMS_DAY4 = 10
SCORE_CRITERIA = ("Thuật ngữ đủ ba thành phần", "Người duyệt đúng tầng", "Catalog có owner nghiệp vụ",
                  "Lineage và lỗi", "Hợp đồng kiểm tra được")

_EDGE = re.compile(r"([A-Za-z_]\w*)\s*(?:\[[^\]]*\]|\([^)]*\))?\s*-[-.]*>\s*(?:\|[^|]*\|\s*)?([A-Za-z_]\w*)")
_PATH = re.compile(r"\]\(([^)]+)\)|\x60([^\x60]+)\x60|(?<!\S)([\w./-]+\.\w+)")
_UNIT_START = re.compile(r"(?i)^(phòng|khối|nhóm|đội|bộ phận|ban|trung tâm|công ty|team)\b")


def _blank(v: str) -> bool:
    return v.strip() in {"", "…", "...", "-", "—"}


def _cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def _tables(text: str) -> list[tuple[list[str], list[dict[str, str]]]]:
    """Mọi bảng Markdown trong file: (tiêu đề cột, các dòng dạng dict)."""
    out, lines, i = [], text.splitlines(), 0
    while i < len(lines):
        if (lines[i].lstrip().startswith("|") and i + 1 < len(lines)
                and re.fullmatch(r"\|?[\s:|-]+\|?", lines[i + 1].strip()) and "-" in lines[i + 1]):
            head = _cells(lines[i])
            rows, i = [], i + 2
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append(dict(zip(head, _cells(lines[i]) + [""] * len(head))))
                i += 1
            out.append((head, rows))
        else:
            i += 1
    return out


def _table_with(text: str, col: str) -> list[dict[str, str]]:
    for head, rows in _tables(text):
        if col in head:
            return rows
    return []


def _section(text: str, title: str) -> str:
    m = re.search(rf"^##+ {re.escape(title)}[^\n]*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return m.group(1) if m else ""


def _field(text: str, label: str) -> str:
    m = re.search(rf"^\*\*{re.escape(label)}:\*\*[ \t]*(.*)$", text, re.M)
    return m.group(1).strip() if m else ""


def _bullets(sec: str) -> list[str]:
    return [ln.strip()[1:].strip() for ln in sec.splitlines()
            if ln.strip()[:1] in ("-", "*") and not _blank(ln.strip()[1:])]


def _mermaid_edges(text: str) -> list[tuple[str, str]]:
    out = []
    for block in re.findall(r"```mermaid[ \t]*\n(.*?)```", text, re.S):
        for line in block.splitlines():
            out += _EDGE.findall(line)
    return out


def owner_problem(owner: str) -> str | None:
    """Lý do một ô owner không hợp lệ, hoặc None nếu nó là chức danh của một người."""
    o = owner.strip()
    low = o.lower()
    if "hội đồng" in low and not low.startswith("chủ tịch"):
        return "hội đồng không làm owner, ghi chức danh một người"
    if "data engineering" in low or re.search(r"\b(it|cntt|de)\b", low):
        return "IT và Data Engineering là custodian, không làm owner"
    if "steward" in low or "custodian" in low:
        return "steward hoặc custodian không làm owner"
    if _UNIT_START.match(o):
        return "owner là một chức danh (ví dụ 'Trưởng khối …'), không phải tên một đơn vị"
    return None


def _check_owner(where: str, owner: str) -> bool:
    if _blank(owner):
        print(f"  [THIẾU] {where}: chưa ghi owner")
        return False
    why = owner_problem(owner)
    if why:
        print(f"  [LỖI] {where}: owner '{owner}': {why}")
        return False
    return True


def _check_catalog(text: str, warn: list[str], ngay4: bool = False) -> tuple[bool, set[str]]:
    ok = True
    rows = _table_with(text, "Bộ dữ liệu")
    by_name = {r["Bộ dữ liệu"].strip("` "): r for r in rows if not _blank(r["Bộ dữ liệu"])}
    for d in DATASETS:
        if d not in by_name:
            print(f"  [LỖI] catalog: thiếu dòng '{d}' (không được xoá dòng có sẵn)")
            ok = False
    n_owner = n_desc = n_pii = n_full = n_ai = 0
    for name, r in by_name.items():
        owner, desc, pii = r.get("Owner", ""), r.get("Mô tả", ""), r.get("Dữ liệu cá nhân", "").strip()
        if not ngay4 and name in DRIVER_DATASETS and _blank(owner):
            warn.append(f"catalog '{name}': chưa ghi owner (điền cùng golden record, trước Ngày 4)")
            good_owner = False
        else:
            good_owner = _check_owner(f"catalog '{name}'", owner)
            ok &= good_owner
        n_owner += good_owner
        if not _blank(owner) and r.get("Custodian", "").strip().lower() == owner.strip().lower():
            print(f"  [LỖI] catalog '{name}': owner và custodian trùng nhau")
            ok = False
        good_desc = not _blank(desc) and not desc.startswith(AI_TAG)
        if _blank(desc):
            print(f"  [THIẾU] catalog '{name}': chưa có mô tả")
            ok = False
        n_ai += desc.startswith(AI_TAG)
        n_desc += good_desc
        if pii not in ("Có", "Không"):
            print(f"  [LỖI] catalog '{name}': cột 'Dữ liệu cá nhân' phải ghi Có hoặc Không, đang ghi '{pii}'")
            ok = False
        n_pii += pii in ("Có", "Không")
        n_full += good_owner and good_desc and pii in ("Có", "Không")
    total = len(by_name)
    print(f"  Độ phủ catalog: owner {n_owner}/{total} · mô tả đã duyệt {n_desc}/{total} · "
          f"dữ liệu cá nhân {n_pii}/{total} · đủ cả ba {n_full}/{total}")
    if n_ai:
        warn.append(f"catalog có {n_ai} mô tả '{AI_TAG}': chưa tính là đã có mô tả cho tới khi steward duyệt")
    return ok, set(by_name)


def _check_terms(text: str, warn: list[str], ngay4: bool = False) -> bool:
    ok = True
    rows = [r for r in _table_with(text, "Thuật ngữ") if not _blank(r.get("Thuật ngữ", ""))]
    need = ("Định nghĩa", "Sự kiện", "Khoảng thời gian", "Hệ thống nguồn", "Steward", "Người duyệt")
    for r in rows:
        term = r["Thuật ngữ"]
        missing = [c for c in need if _blank(r.get(c, ""))]
        if missing:
            print(f"  [THIẾU] thuật ngữ '{term}': chưa điền {', '.join(missing)}")
            ok = False
        approver = r.get("Người duyệt", "").strip().lower()
        if "hội đồng" in approver and not approver.startswith("chủ tịch"):
            print(f"  [LỖI] thuật ngữ '{term}': người duyệt ghi chức danh người ký, không ghi 'hội đồng'")
            ok = False
        if r.get("Định nghĩa", "").startswith(AI_TAG):
            warn.append(f"thuật ngữ '{term}' còn '{AI_TAG}': chưa tính là định nghĩa đã duyệt")
    need_n = MIN_TERMS_DAY4 if ngay4 else MIN_TERMS_LAB
    if len(rows) < need_n:
        print(f"  [THIẾU] {THUAT_NGU}: cần ít nhất {need_n} thuật ngữ (đang có {len(rows)})")
        ok = False
    elif len(rows) < MIN_TERMS_DAY4:
        warn.append(f"{THUAT_NGU} có {len(rows)} thuật ngữ; trước Ngày 4 cần ít nhất {MIN_TERMS_DAY4}")
    return ok


def _check_nodes(where: str, edges: list[tuple[str, str]], known: set[str]) -> bool:
    ok = True
    for n in dict.fromkeys(n for e in edges for n in e):
        if n not in known:
            print(f"  [LỖI] {where}: '{n}' có trong sơ đồ nhưng chưa có dòng trong catalog")
            ok = False
    return ok


def _check_lineage(text: str, known: set[str]) -> bool:
    ok = True
    edges = _mermaid_edges(text)
    if len(edges) < 3:
        print(f"  [THIẾU] {LINEAGE}: sơ đồ mermaid cần ít nhất 3 cạnh 'a --> b' (đang có {len(edges)})")
        ok = False
    ok &= _check_nodes(LINEAGE, edges, known)
    steps = [r for r in _table_with(text, "Bước") if any(not _blank(v) for v in r.values())]
    if not steps:
        print(f"  [THIẾU] {LINEAGE}: bảng các bước chưa có dòng nào")
        ok = False
    elif any(_blank(v) for r in steps for v in r.values()):
        print(f"  [THIẾU] {LINEAGE}: bảng các bước còn ô trống")
        ok = False
    if "(chưa" in _section(text, "Phân tích tác động"):
        print(f"  [THIẾU] {LINEAGE}: mục 'Phân tích tác động' còn '(chưa …)'")
        ok = False
    if not _bullets(_section(text, "Kết quả của mảng kỹ thuật")):
        print(f"  [THIẾU] {LINEAGE}: mục 'Kết quả của mảng kỹ thuật' chưa có gạch đầu dòng nào")
        ok = False
    return ok


def _check_lineage_auto(text: str, known: set[str], hand: str = "") -> bool:
    edges = _mermaid_edges(text)
    ok = _check_nodes(LINEAGE_AUTO, edges, known)
    if not edges:
        print(f"  [LỖI] {LINEAGE_AUTO}: không có cạnh nào; chạy lại python3 scripts/lineage.py --ghi")
        ok = False
    # khác biệt vẽ tay / tự động: ghi ở cuối file vẽ tay hoặc trong file tự động đều được
    if not (_bullets(_section(text, "So với lineage vẽ tay"))
            or _bullets(_section(hand, "So với lineage tự động"))):
        print(f"  [THIẾU] {LINEAGE}: mục 'So với lineage tự động' cần ít nhất một khác biệt "
              f"(hoặc ghi trong mục 'So với lineage vẽ tay' của {LINEAGE_AUTO})")
        ok = False
    return ok


def _check_golden(text: str) -> bool:
    ok = _check_owner(GOLDEN, _field(text, "Owner của dữ liệu tài xế"))
    if _blank(_field(text, "Steward")):
        print(f"  [THIẾU] {GOLDEN}: chưa ghi steward")
        ok = False
    for r in _table_with(text, "Trường"):
        cols = ("Nguồn ưu tiên 1", "Nguồn ưu tiên 2", "Khi hai nguồn mâu thuẫn")
        missing = [c for c in cols if _blank(r.get(c, ""))]
        if missing:
            print(f"  [THIẾU] {GOLDEN} '{r['Trường']}': chưa điền {', '.join(missing)}")
            ok = False
        elif r[cols[0]].strip().lower() == r[cols[1]].strip().lower():
            print(f"  [LỖI] {GOLDEN} '{r['Trường']}': nguồn ưu tiên 1 và 2 trùng nhau")
            ok = False
    if not _bullets(_section(text, "Bản ghi trùng")):
        print(f"  [THIẾU] {GOLDEN}: mục 'Bản ghi trùng' chưa có quy tắc gộp")
        ok = False
    return ok


def _check_contract(text: str) -> bool:
    ok = _check_owner(CONTRACT, _field(text, "Bên tạo (owner)"))
    for label in ("Phiên bản", "Ngày hiệu lực", "Báo qua", "Ai duyệt thay đổi"):
        if _blank(_field(text, label)):
            print(f"  [THIẾU] {CONTRACT}: chưa ghi '{label}'")
            ok = False
    if not re.fullmatch(r"\d+(\s*ngày)?", _field(text, "Báo trước (ngày)")):
        print(f"  [LỖI] {CONTRACT}: 'Báo trước (ngày)' phải là một số ngày")
        ok = False
    for r in _table_with(text, "Trường"):
        if _blank(r.get("Ý nghĩa", "")):
            print(f"  [THIẾU] {CONTRACT}: trường '{r['Trường']}' chưa ghi ý nghĩa")
            ok = False
    rules = [r for r in _table_with(text, "Quy tắc") if not _blank(r.get("Quy tắc", ""))]
    if not rules:
        print(f"  [THIẾU] {CONTRACT}: mục Chất lượng cần ít nhất một quy tắc")
        ok = False
    for r in rules:
        if not re.search(r"\d", r.get("Ngưỡng", "")):
            print(f"  [LỖI] {CONTRACT}: quy tắc '{r['Quy tắc']}' cần ngưỡng là một con số kiểm tra được")
            ok = False
        if _blank(r.get("Đo bằng", "")):
            print(f"  [THIẾU] {CONTRACT}: quy tắc '{r['Quy tắc']}' chưa ghi đo bằng gì")
            ok = False
    for r in _table_with(text, "Bên dùng"):
        if _blank(r.get("Dùng vào việc gì", "")) or _blank(r.get("Người nhận thông báo", "")):
            print(f"  [THIẾU] {CONTRACT}: bên dùng '{r['Bên dùng']}' còn ô trống")
            ok = False
    return ok


def _check_lab(text: str, warn: list[str]) -> bool:
    ok = True
    for label in ("Nhóm", "Ngày"):
        if _blank(_field(text, label)):
            print(f"  [THIẾU] {LAB}: chưa ghi '{label}'")
            ok = False
    for r in _table_with(text, "Mảng"):
        if _blank(r.get("Người làm", "")):
            print(f"  [THIẾU] {LAB}: bảng Phân công còn mảng chưa có người làm")
            ok = False
            break
    answers = re.findall(r"^\d+\.[^\n]*\n((?:[ \t]+-[^\n]*(?:\n|$))*)", _section(text, "Câu hỏi kỹ thuật"), re.M)
    empty = [str(i + 1) for i, a in enumerate(answers) if not _bullets(a)]
    if len(answers) < 4 or empty:
        print(f"  [THIẾU] {LAB}: câu hỏi kỹ thuật chưa trả lời: {', '.join(empty) or 'thiếu câu hỏi'}")
        ok = False
    scores = {r["Tiêu chí"]: r.get("Điểm", "").strip() for r in _table_with(text, "Tiêu chí")}
    total, filled = 0, True
    for c in SCORE_CRITERIA:
        s = scores.get(c, "")
        if s not in ("0", "10", "20"):
            print(f"  [THIẾU] {LAB}: phiếu chấm '{c}' cần điểm 0, 10 hoặc 20 (do nhóm quan sát chấm)")
            filled = False
        else:
            total += int(s)
    if filled and not re.fullmatch(rf"{total}\s*/\s*100", scores.get("Tổng", "")):
        print(f"  [LỖI] {LAB}: dòng Tổng phải là {total}/100")
        filled = False
    if filled and total < 60:
        warn.append(f"phiếu chấm quan sát viên {total}/100 (dưới 60): sửa theo ghi chú rồi nhờ chấm lại")
    return ok and filled


def _check_charter(text: str) -> bool:
    sec = _section(text, "Glossary & catalog")
    if not sec.strip() or "…" in sec:
        print(f"  [THIẾU] {CHARTER}: mục 'Glossary & catalog' chưa điền đủ")
        return False
    return True


def _check_maturity(text: str, root: Path) -> bool:
    ok, dims = True, 0
    for line in text.splitlines():
        cells = _cells(line)
        if (not line.strip().startswith("|") or len(cells) < 3 or cells[1] == "Điểm (1–5)"
                or set("".join(cells)) <= set("-: ")):
            continue
        dims += 1
        dim, score, proof = cells[:3]
        if not re.fullmatch(r"[1-5]", score):
            print(f"  [LỖI] mức trưởng thành '{dim}': điểm phải là số 1–5, đang ghi '{score}'")
            ok = False
        elif dim == "Metadata và glossary" and int(score) >= 2:
            refs = [next(p for p in m.groups() if p) for m in _PATH.finditer(proof)]
            if not any((root / r.split("#")[0]).is_file() for r in refs if ".." not in r and not r.startswith("/")):
                print(f"  [LỖI] mức trưởng thành '{dim}': điểm {score} cần đường dẫn tới một file có thật trong repo này")
                ok = False
    if dims != 6:
        print("  [LỖI] bảng mức trưởng thành phải có đủ 6 chiều")
        ok = False
    return ok


def check_submission(root: str | Path = ".", ngay4: bool = False) -> bool:
    """Kiểm tra bài Ngày 3 trước khi đẩy lên fork và nộp link.

    Args:
        root: gốc repo của nhóm.
        ngay4: kiểm theo mốc trước buổi Ngày 4 (≥10 thuật ngữ, lineage tự động và một khác biệt,
            charter, bảng trưởng thành). Mặc định là mốc cuối buổi.

    Returns:
        True nếu sẵn sàng nộp.
    """
    root = Path(root).resolve()
    ok, warn = True, []
    text: dict[str, str] = {}
    print(f"Mốc {'trước buổi Ngày 4' if ngay4 else 'cuối buổi'}")
    for rel in REQUIRED if ngay4 else REQUIRED_LAB:
        p = root / rel
        print(f"  [{'OK' if p.is_file() else 'THIẾU'}] {rel}")
        ok &= p.is_file()
        if p.is_file():
            text[rel] = p.read_text(encoding="utf-8")
    for rel, t in text.items():
        lines = [ln for ln in t.splitlines() if not ln.lstrip().startswith(">")]
        if rel == CATALOG and not ngay4:  # dòng tài xế được điền cùng golden record, trước Ngày 4
            lines = [ln for ln in lines if not re.match(r"\|\s*`?(" + "|".join(DRIVER_DATASETS) + r")`?\s*\|", ln)]
        blanks = sum(ln.count("…") for ln in lines)
        if blanks and rel != CHARTER:  # charter: chỉ mục Glossary & catalog bắt buộc ở Ngày 3
            ok = False
            print(f"  [THIẾU] {rel} còn {blanks} chỗ '…' chưa điền")

    known: set[str] = set()
    if CATALOG in text:
        good, known = _check_catalog(text[CATALOG], warn, ngay4)
        ok &= good
    checks = [
        (THUAT_NGU, lambda t: _check_terms(t, warn, ngay4)),
        (LINEAGE, lambda t: _check_lineage(t, known)),
        (LINEAGE_AUTO, lambda t: _check_lineage_auto(t, known, text.get(LINEAGE, ""))),
        (GOLDEN, _check_golden),
        (CONTRACT, _check_contract),
        (LAB, lambda t: _check_lab(t, warn)),
        (CHARTER, _check_charter),
        (MATURITY, lambda t: _check_maturity(t, root)),
    ]
    for rel, fn in checks:
        if rel in text:
            ok &= fn(text[rel])

    for w in warn:
        print(f"  [CẢNH BÁO] {w}")
    print("Sẵn sàng nộp" if ok else "Chưa đủ: bổ sung rồi chạy lại")
    if ok and not ngay4:
        print("Trước buổi Ngày 4, chạy lại với --ngay-4")
    return bool(ok)


if __name__ == "__main__":
    import sys

    from labkit.__main__ import main

    sys.exit(main())
