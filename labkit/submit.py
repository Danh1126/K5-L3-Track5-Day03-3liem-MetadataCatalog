"""Kiểm tra bài Ngày 3 của nhóm trước khi đẩy lên fork và nộp link.

Chỉ kiểm hình thức và các quy tắc của catalog, glossary (đủ tệp, đã điền, tên bảng và cột có thật,
owner là chức danh nghiệp vụ, không còn thuật ngữ trùng...). Chọn bảng, viết định nghĩa đúng hay chưa
do giảng viên chấm theo ``RUBRIC.md``.
"""
from __future__ import annotations

import csv
import os
import re
from collections import Counter
from pathlib import Path

from labkit.data import BUSINESS_TABLES, DATA, columns

#: Tệp bắt buộc, tính từ gốc repo của nhóm.
REQUIRED = (
    "ngay-03/bang-diem-uu-tien.csv",
    "ngay-03/catalog.yaml",
    "ngay-03/glossary.csv",
    "ngay-03/do-phu.sql",
    "ngay-03/lab-catalog.md",
    "capstone/van-hanh/charter-v0.md",
    "capstone/van-hanh/muc-truong-thanh.md",
)

LABELS = ("public", "internal", "confidential", "restricted")
TRUST = ("certified", "in_review", "unverified", "deprecated")
DESC_SOURCE = ("human", "ai_unreviewed", "ai_reviewed")
TERM_STATUS = ("draft", "approved", "retired")

#: Bảng có tên, giấy tờ, điện thoại, email, địa chỉ, GPS hoặc khuôn mặt (mức 2–3): bắt buộc có trong
#: catalog và không được public/internal. Bảng chỉ có mã định danh (mức 1) do nhóm tự chọn nhãn, ghi lý do.
PII_HEAVY = ("customers", "drivers", "loan_applications", "dms_events", "credit_score_model_out")
PII_OTHER = ("stg_customers",)

#: do-phu.sql chỉ được đọc dữ liệu: mỗi câu mở đầu bằng một trong các từ khoá này.
READ_ONLY_START = ("select", "with", "from", "values", "table", "describe", "summarize", "(")

#: Cụm từ không kiểm tra được trong định nghĩa; gặp thì cảnh báo, không đánh trượt.
VAGUE = ("phù hợp", "hợp lệ", "thông thường", "tương ứng", "v.v", "liên quan", "khi cần")

SCORE_COLS = ("score_query", "score_report", "score_pii", "score_model_agent")
BASELINE_ROWS = ("owner_role", "description", "classification_label", "đủ cả ba")
_NUM = re.compile(r"^(0(\.\d+)?|1(\.0+)?|\.\d+)$")
_PATH = re.compile(r"\]\(([^)]+)\)|\x60([^\x60]+)\x60|(?<!\S)([\w./-]+\.\w+)")


def _blank(v) -> bool:
    s = "" if v is None else str(v).strip()
    return s == "" or s.upper() == "TODO" or s == "…"


def _known_roles() -> set[str]:
    """Chức danh nghiệp vụ có trong dữ liệu: cột accountable của RACI mẫu, chủ báo cáo và người nhận báo cáo."""
    roles = {"CEO", "HĐQT"}
    with open(DATA / "raci_mau_n2.csv", encoding="utf-8") as f:
        roles |= {r["accountable"].strip() for r in csv.DictReader(f)}
    with open(DATA / "bao_cao_dieu_hanh.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            roles.add(r["owner_role"].strip())
            roles |= {a.strip() for a in r["audience"].split(";")}
    return roles - {""}


def _query_counts() -> Counter:
    with open(DATA / "query_log.csv", encoding="utf-8") as f:
        return Counter(r["table_name"] for r in csv.DictReader(f))


def _not_owner(owner: str) -> str | None:
    """Lý do một giá trị không được làm owner, hoặc None."""
    up = owner.upper()
    if up.startswith("DE") or "CUSTODIAN" in up or up == "BI-01":
        return "Data Engineering/BI là custodian, không là owner"
    if "STEWARD" in up:
        return "steward lo chất lượng hằng ngày, không là owner"
    return None


def _check_priority(path: Path, warn: list[str]) -> tuple[bool, list[str]]:
    ok = True
    with open(path, encoding="utf-8", newline="") as f:
        rows = [r for r in csv.DictReader(f) if any((v or "").strip() for v in r.values())]
    if len(rows) < 20:
        print(f"  [LỖI] bang-diem-uu-tien.csv: cần ít nhất 20 dòng, đang có {len(rows)}")
        ok = False
    elif len(rows) < len(BUSINESS_TABLES):
        warn.append(f"bang-diem-uu-tien.csv có {len(rows)} dòng: nộp đủ {len(BUSINESS_TABLES)} bảng để coach kiểm được ranh giới top 20")
    counts = _query_counts()
    names: list[str] = []
    for i, r in enumerate(rows, 1):
        name = (r.get("table_name") or "").strip()
        names.append(name)
        if name not in BUSINESS_TABLES:
            print(f"  [LỖI] bang-diem-uu-tien.csv dòng {i}: '{name}' không phải một trong 30 bảng nghiệp vụ")
            ok = False
            continue
        try:
            scores = [int((r.get(c) or "").strip()) for c in SCORE_COLS]
            total = int((r.get("score_total") or "").strip())
        except ValueError:
            print(f"  [LỖI] bang-diem-uu-tien.csv '{name}': bốn cột điểm và score_total phải là số nguyên")
            ok = False
            continue
        if any(not 0 <= s <= 3 for s in scores):
            print(f"  [LỖI] bang-diem-uu-tien.csv '{name}': mỗi điểm thành phần nằm trong 0–3")
            ok = False
        if total != sum(scores):
            print(f"  [LỖI] bang-diem-uu-tien.csv '{name}': score_total {total} khác tổng bốn điểm {sum(scores)}")
            ok = False
        q = (r.get("queries_4w") or "").strip()
        if q.isdigit() and int(q) != counts.get(name, 0):
            warn.append(f"bang-diem-uu-tien.csv '{name}': queries_4w ghi {q}, query_log đếm được {counts.get(name, 0)}")
    dup = [n for n, c in Counter(names).items() if c > 1 and n]
    if dup:
        print(f"  [LỖI] bang-diem-uu-tien.csv: bảng lặp lại {', '.join(dup)}")
        ok = False
    return ok, names[:20]


def _check_catalog(path: Path, top20: list[str], glossary_terms: set[str], warn: list[str]) -> tuple[bool, list[dict]]:
    try:
        import yaml
    except ImportError:
        print("  [LỖI] chưa cài pyyaml: pip install -r requirements.txt")
        return False, []
    try:
        doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError as e:
        print(f"  [LỖI] catalog.yaml không đọc được: {str(e).splitlines()[0]}")
        return False, []
    entries = [e for e in (doc.get("tables") or []) if isinstance(e, dict)]
    ok = True
    roles = _known_roles()
    seen: dict[str, dict] = {}
    for e in entries:
        name = str(e.get("name") or "").strip()
        if name == "TEN_BANG":
            print("  [THIẾU] catalog.yaml còn mục mẫu TEN_BANG")
            ok = False
            continue
        if name not in BUSINESS_TABLES:
            print(f"  [LỖI] catalog.yaml: '{name}' không phải một trong 30 bảng nghiệp vụ")
            ok = False
            continue
        if name in seen:
            print(f"  [LỖI] catalog.yaml: '{name}' xuất hiện hai lần")
            ok = False
        seen[name] = e
        fields = ("business_description", "owner", "steward", "classification_label",
                  "description_source", "source_system", "last_updated", "trust_status")
        missing = [k for k in fields if _blank(e.get(k))]
        if missing:
            print(f"  [THIẾU] catalog.yaml '{name}': chưa điền {', '.join(missing)}")
            ok = False
        owner = str(e.get("owner") or "").strip()
        if owner and not _blank(owner):
            why = _not_owner(owner)
            if why:
                print(f"  [LỖI] catalog.yaml '{name}': owner '{owner}': {why}")
                ok = False
            elif owner not in roles:
                warn.append(f"catalog.yaml '{name}': owner '{owner}' không có trong RACI mẫu hay danh sách chủ báo cáo")
            if owner == str(e.get("steward") or "").strip():
                warn.append(f"catalog.yaml '{name}': owner và steward là cùng một người")
        label = str(e.get("classification_label") or "").strip()
        if label and not _blank(label) and label not in LABELS:
            print(f"  [LỖI] catalog.yaml '{name}': classification_label phải là {' | '.join(LABELS)}")
            ok = False
        trust = str(e.get("trust_status") or "").strip()
        if trust and not _blank(trust) and trust not in TRUST:
            print(f"  [LỖI] catalog.yaml '{name}': trust_status phải là {' | '.join(TRUST)}")
            ok = False
        src = str(e.get("description_source") or "").strip()
        if src and src not in DESC_SOURCE:
            print(f"  [LỖI] catalog.yaml '{name}': description_source phải là {' | '.join(DESC_SOURCE)}")
            ok = False
        desc = str(e.get("business_description") or "")
        if src == "ai_unreviewed" and not desc.startswith("[AI, chưa duyệt]"):
            print(f"  [LỖI] catalog.yaml '{name}': mô tả AI chưa duyệt phải mở đầu bằng '[AI, chưa duyệt]'")
            ok = False
        if (name in PII_HEAVY or name in PII_OTHER) and label in ("public", "internal"):
            print(f"  [LỖI] catalog.yaml '{name}': bảng có dữ liệu cá nhân không thể là {label}")
            ok = False
        if name == "revenue_new_DO_NOT_USE" and trust != "deprecated":
            print("  [LỖI] catalog.yaml 'revenue_new_DO_NOT_USE': bảng ghi rõ không dùng nữa thì trust_status là deprecated")
            ok = False
        for t in e.get("glossary_terms") or []:
            if str(t).strip() not in glossary_terms:
                warn.append(f"catalog.yaml '{name}': thuật ngữ '{t}' không có trong glossary.csv")
    for name in top20:
        if name in BUSINESS_TABLES and name not in seen:
            print(f"  [THIẾU] catalog.yaml chưa có '{name}' (nằm trong 20 bảng ưu tiên của nhóm)")
            ok = False
    for name in PII_HEAVY:
        if name not in seen:
            print(f"  [THIẾU] catalog.yaml chưa có '{name}': bảng chứa định danh cá nhân phải vào catalog")
            ok = False
    for name in PII_OTHER:
        if name not in seen:
            print(f"  [THIẾU] catalog.yaml chưa có '{name}': bảng này chứa tên, số điện thoại khách nên phải vào catalog")
            ok = False
    return ok, list(seen.values())


def _check_glossary(path: Path, warn: list[str]) -> tuple[bool, set[str]]:
    ok = True
    cols = columns()
    with open(path, encoding="utf-8", newline="") as f:
        rows = [r for r in csv.DictReader(f) if (r.get("term") or "").strip()]
    live = [r for r in rows if (r.get("status") or "").strip() != "retired"]
    terms = Counter(r["term"].strip() for r in live)
    for t, c in terms.items():
        if c > 1:
            print(f"  [LỖI] glossary.csv: '{t}' còn {c} định nghĩa chưa retired: chưa giải quyết xung đột")
            ok = False
    if len(terms) < 15:
        print(f"  [LỖI] glossary.csv: cần ít nhất 15 thuật ngữ đang dùng, đang có {len(terms)}")
        ok = False
    for r in rows:
        t = r["term"].strip()
        status = (r.get("status") or "").strip()
        if status not in TERM_STATUS:
            print(f"  [LỖI] glossary.csv '{t}': status phải là {' | '.join(TERM_STATUS)}")
            ok = False
        if status == "retired":
            continue
        d = (r.get("definition") or "").strip()
        if _blank(d):
            print(f"  [THIẾU] glossary.csv '{t}': chưa có định nghĩa")
            ok = False
        for v in VAGUE:
            if v in d.lower():
                warn.append(f"glossary.csv '{t}': định nghĩa có cụm '{v}', khó viết thành SQL")
        owner = (r.get("owner_role") or "").strip()
        if _blank(owner):
            print(f"  [THIẾU] glossary.csv '{t}': chưa có owner_role")
            ok = False
        elif _not_owner(owner):
            print(f"  [LỖI] glossary.csv '{t}': owner_role '{owner}': {_not_owner(owner)}")
            ok = False
        if _blank(r.get("steward_role")):
            print(f"  [THIẾU] glossary.csv '{t}': chưa có steward_role")
            ok = False
        if _blank(r.get("calculation_formula")):
            warn.append(f"glossary.csv '{t}': chưa có calculation_formula")
        linked = [x.strip() for x in (r.get("linked_columns") or "").split(";") if x.strip()]
        if not linked:
            print(f"  [THIẾU] glossary.csv '{t}': chưa gắn cột nào (linked_columns dạng bang.cot;bang.cot)")
            ok = False
        for ref in linked:
            table, _, col = ref.partition(".")
            if table not in cols or col not in cols[table]:
                print(f"  [LỖI] glossary.csv '{t}': cột '{ref}' không có trong kho")
                ok = False
    return ok, set(terms)


def _check_sql(path: Path, root: Path) -> bool:
    text = path.read_text(encoding="utf-8")
    body = "\n".join(ln for ln in text.splitlines() if not ln.strip().startswith("--"))
    ok = True
    if "TODO" in body or "SELECT" not in body.upper() or "catalog_hien_trang" not in body:
        print("  [THIẾU] do-phu.sql: cần câu SELECT trên catalog_hien_trang, không còn TODO")
        return False
    try:
        import duckdb  # noqa: F401
        from labkit.data import connect
    except ImportError:
        print("  [CẢNH BÁO] chưa cài duckdb nên không chạy thử do-phu.sql")
        return True
    stmts = [s.strip() for s in body.split(";") if s.strip()]
    for i, stmt in enumerate(stmts):
        if not stmt.lower().startswith(READ_ONLY_START):
            print(f"  [LỖI] do-phu.sql câu {i + 1}: chỉ viết câu đọc dữ liệu (SELECT hoặc WITH), gặp '{stmt.split()[0]}'")
            return False
    import threading  # noqa: PLC0415

    con = connect(verbose=False)
    cwd = os.getcwd()
    os.chdir(root)
    timer = threading.Timer(20, con.interrupt)
    timer.start()
    try:
        for i, stmt in enumerate(stmts):
            try:
                if len(con.sql(stmt).limit(1001).fetchall()) > 1000:
                    print(f"  [LỖI] do-phu.sql câu {i + 1} trả quá 1000 dòng: chỉ cần trả các con số độ phủ")
                    ok = False
            except Exception as e:  # noqa: BLE001 - báo lỗi SQL cho sinh viên
                print(f"  [LỖI] do-phu.sql câu {i + 1} chạy lỗi: {str(e).splitlines()[0]}")
                ok = False
    finally:
        timer.cancel()
        os.chdir(cwd)
        con.close()
    return ok


def _section(text: str, title: str) -> str:
    m = re.search(rf"^##\s+{re.escape(title)}.*?$(.*?)(?=^##\s|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def _check_report(path: Path) -> bool:
    text = path.read_text(encoding="utf-8")
    ok = True
    base = _section(text, "3. Baseline")
    found = 0
    for line in base.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 4 and cells[0].lower() in BASELINE_ROWS:
            found += 1
            for c in cells[1:4]:
                if c != "…" and not _NUM.match(c):
                    print(f"  [LỖI] lab-catalog.md baseline '{cells[0]}': '{c}' phải là số từ 0 đến 1")
                    ok = False
    if found < 4:
        print("  [LỖI] lab-catalog.md: bảng baseline phải đủ 4 dòng owner_role, description, classification_label, đủ cả ba")
        ok = False
    peer = _section(text, "4. Peer review")
    blocks = [b for b in re.findall(r"```sql(.*?)```", peer, re.S)
              if re.sub(r"--.*", "", b).strip() not in ("", "…")]
    if len(blocks) < 3:
        print(f"  [THIẾU] lab-catalog.md: peer review cần 3 khối SQL do cặp kia viết, đang có {len(blocks)}")
        ok = False
    return ok


def _check_charter(path: Path) -> bool:
    sec = _section(path.read_text(encoding="utf-8"), "Glossary & catalog")
    if not sec.strip() or "…" in sec:
        print("  [THIẾU] charter-v0.md: mục 'Glossary & catalog' chưa điền đủ")
        return False
    return True


def _check_maturity(path: Path, root: Path) -> bool:
    ok, dims = True, 0
    for line in path.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.strip().startswith("|") or len(cells) < 3 or cells[1] == "Điểm (1–5)" or set("".join(cells)) <= set("-: "):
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


def check_submission(root: str | Path = ".") -> bool:
    """Kiểm tra bài Ngày 3 trước khi đẩy lên fork và nộp link.

    Args:
        root: gốc repo của nhóm.

    Returns:
        True nếu sẵn sàng nộp.
    """
    root = Path(root).resolve()
    ok, warn = True, []
    have: dict[str, Path] = {}
    for rel in REQUIRED:
        p = root / rel
        print(f"  [{'OK' if p.is_file() else 'THIẾU'}] {rel}")
        ok &= p.is_file()
        if p.is_file():
            have[rel] = p
    for rel, p in have.items():
        if p.suffix != ".md":
            continue
        blanks = sum(ln.count("…") for ln in p.read_text(encoding="utf-8").splitlines()
                     if not ln.lstrip().startswith(">"))
        if blanks:
            ok = False
            print(f"  [THIẾU] {rel} còn {blanks} chỗ '…' chưa điền")

    top20: list[str] = []
    terms: set[str] = set()
    if "ngay-03/bang-diem-uu-tien.csv" in have:
        good, top20 = _check_priority(have["ngay-03/bang-diem-uu-tien.csv"], warn)
        ok &= good
    if "ngay-03/glossary.csv" in have:
        good, terms = _check_glossary(have["ngay-03/glossary.csv"], warn)
        ok &= good
    if "ngay-03/catalog.yaml" in have:
        good, _ = _check_catalog(have["ngay-03/catalog.yaml"], top20, terms, warn)
        ok &= good
    if "ngay-03/do-phu.sql" in have:
        ok &= _check_sql(have["ngay-03/do-phu.sql"], root)
    if "ngay-03/lab-catalog.md" in have:
        ok &= _check_report(have["ngay-03/lab-catalog.md"])
    if "capstone/van-hanh/charter-v0.md" in have:
        ok &= _check_charter(have["capstone/van-hanh/charter-v0.md"])
    if "capstone/van-hanh/muc-truong-thanh.md" in have:
        ok &= _check_maturity(have["capstone/van-hanh/muc-truong-thanh.md"], root)

    for w in warn:
        print(f"  [CẢNH BÁO] {w}")
    print("Sẵn sàng nộp" if ok else "Chưa đủ: bổ sung rồi chạy lại")
    return ok


if __name__ == "__main__":
    import sys

    sys.exit(0 if check_submission(sys.argv[1] if len(sys.argv) > 1 else ".") else 1)
