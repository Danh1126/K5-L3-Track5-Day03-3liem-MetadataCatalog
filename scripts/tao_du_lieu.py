#!/usr/bin/env python3
"""Sinh dữ liệu giả lập CaseCo cho Lab Ngày 3 (seed cố định, chạy lại ra đúng cùng số).

    python3 scripts/tao_du_lieu.py

Ghi vào ``du-lieu/raw/``:

- ``su_kien_ung_dung.csv``  nhật ký sự kiện ứng dụng (dat, nhan, don, ket_thuc, huy)
- ``chuyen_di.csv``         bảng chuyến đi, mỗi chuyến một dòng
- ``thanh_toan.csv``        thanh toán từ hệ thống thanh toán
- ``tai_xe_ung_dung.csv``, ``tai_xe_ho_so.csv``, ``tai_xe_thanh_toan.csv``  ba nguồn thông tin tài xế

Toàn bộ là dữ liệu hư cấu. Số điện thoại và tài khoản đã che, không có người thật nào.
Chỉ dùng thư viện chuẩn của Python 3.9+.
"""
from __future__ import annotations

import csv
import random
import unicodedata
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "du-lieu" / "raw"
SEED = 20261123

WEEKS = [datetime(2026, 11, 2), datetime(2026, 11, 9), datetime(2026, 11, 16), datetime(2026, 11, 23)]
BUG_WEEK = 3  # từ tuần 23/11 hệ thống thanh toán ghi HK02 theo nghìn đồng

# (số chuyến hoàn thành, doanh thu mà pipeline hiện tại tính ra) cho từng kênh, từng tuần.
TARGETS = {
    "doanh_nghiep": [(160, 23_800_000), (205, 30_393_000), (172, 24_801_000), (180, 26_090_000)],
    "doi_tac": [(262, 39_950_000), (268, 40_840_000), (280, 42_556_000), (294, 34_519_025)],
    "ung_dung": [(800, 96_040_000), (812, 98_312_000), (820, 99_105_000), (830, 100_870_000)],
}
HK02_BUG_ROWS = 67          # số dòng HK02 ghi nghìn đồng trong tuần lỗi
HK02_BUG_SUM = 9_025        # tổng so_tien của các dòng đó (đơn vị nghìn đồng)
FAILED = 112                # thanh toán thất bại
REFUND_7D = 77              # hoàn tiền trong 7 ngày
REFUND_LATE = 21            # hoàn tiền sau 7 ngày
CANCEL_FAST = 391           # hủy trong 2 phút đầu
CANCEL_SLOW = 164           # hủy sau 2 phút
N_DRIVERS = 120
DUP_DRIVERS = ["TX0007", "TX0031", "TX0058", "TX0084", "TX0102"]

HO = ["Nguyễn", "Trần", "Lê", "Phạm", "Hoàng", "Vũ", "Võ", "Đặng", "Bùi", "Đỗ", "Ngô", "Dương", "Lý"]
DEM = ["Văn", "Thị", "Minh", "Quốc", "Thu", "Hữu", "Ngọc", "Thanh", "Đức", "Kim"]
TEN = ["An", "Bình", "Châu", "Dũng", "Giang", "Hà", "Hải", "Hùng", "Lan", "Long", "Mai", "Nam",
       "Phúc", "Quân", "Sơn", "Tâm", "Thảo", "Trang", "Tuấn", "Vy", "Yến", "Khoa", "Linh", "Đạt"]
BANKS = ["Ngân hàng A", "Ngân hàng B", "Ngân hàng C", "Ngân hàng D"]


def bo_dau(s: str) -> str:
    s = s.replace("Đ", "D").replace("đ", "d")
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def ts(d: datetime) -> str:
    return d.strftime("%Y-%m-%d %H:%M:%S")


def chia_tong(rng: random.Random, n: int, total: int, lo: int, hi: int) -> list[int]:
    """n số nguyên trong [lo, hi], tổng đúng bằng total."""
    if not lo * n <= total <= hi * n:
        raise ValueError(f"không chia được {total} thành {n} phần trong [{lo}, {hi}]")
    vals = [rng.randint(lo, hi) for _ in range(n)]
    diff = total - sum(vals)
    while diff:
        i = rng.randrange(n)
        step = 1 if diff > 0 else -1
        if lo <= vals[i] + step <= hi:
            vals[i] += step
            diff -= step
    return vals


def thoi_diem(rng: random.Random, week: int) -> datetime:
    day = WEEKS[week] + timedelta(days=rng.randrange(7))
    return day + timedelta(seconds=rng.randint(6 * 3600, 21 * 3600))


def tao_tai_xe(rng: random.Random):
    ung_dung, ho_so, thanh_toan = [], [], []
    for i in range(1, N_DRIVERS + 1):
        tid = f"TX{i:04d}"
        if tid == "TX0023":  # bản ghi dùng trong bài golden record
            ten = "Hoàng Thị An"
            sdt_app = sdt_hs = "09xx xxx 521"
            sdt_tt = "09xx xxx 802"
            bien_app, bien_hs = "51A-xxx.63", "51A-xxx.12"
            bank = "Ngân hàng C"
            cap = ("2024-12-03", "2025-06-17", "2026-11-05")
        else:
            ten = f"{rng.choice(HO)} {rng.choice(DEM)} {rng.choice(TEN)}"
            sdt_app = sdt_hs = f"09xx xxx {rng.randint(100, 999)}"
            sdt_tt = sdt_app if rng.random() < 0.85 else f"09xx xxx {rng.randint(100, 999)}"
            bien_hs = f"{rng.choice(['29', '30', '51', '59'])}{rng.choice('ABCDEFGH')}-xxx.{rng.randint(10, 99)}"
            bien_app = bien_hs if rng.random() < 0.9 else f"{bien_hs[:4]}-xxx.{rng.randint(10, 99)}"
            bank = rng.choice(BANKS)
            cap = (f"2025-{rng.randint(1, 12):02d}-{rng.randint(1, 28):02d}",
                   f"2025-{rng.randint(1, 12):02d}-{rng.randint(1, 28):02d}",
                   f"2026-{rng.randint(1, 11):02d}-{rng.randint(1, 28):02d}")
        ung_dung.append([tid, bo_dau(ten), sdt_app, bien_app, cap[0]])
        ho_so.append([tid, ten, sdt_hs, bien_hs, cap[1]])
        thanh_toan.append([tid, bo_dau(ten).upper(), sdt_tt, f"{bank} · xxxx{rng.randint(1000, 9999)}", cap[2]])
        if tid in DUP_DRIVERS:  # cùng một người đăng ký hai lần trên ứng dụng
            ung_dung.append([tid + "-B", bo_dau(ten), sdt_app, bien_app,
                             f"2026-{rng.randint(1, 10):02d}-{rng.randint(1, 28):02d}"])
    return ung_dung, ho_so, thanh_toan


def main() -> None:
    rng = random.Random(SEED)
    drivers = [f"TX{i:04d}" for i in range(1, N_DRIVERS + 1)]

    # 1. Chuyến hoàn thành theo từng ô (kênh, tuần).
    trips = []  # dict cho mỗi chuyến
    for kenh, cells in TARGETS.items():
        for w, (n, _) in enumerate(cells):
            for k in range(n):
                dat = thoi_diem(rng, w)
                doi_tac = ""
                if kenh == "doi_tac":
                    doi_tac = rng.choice(["HK01", "HK03"]) if (w == BUG_WEEK and k >= HK02_BUG_ROWS) else (
                        "HK02" if w == BUG_WEEK else rng.choice(["HK01", "HK02", "HK02", "HK03"]))
                trips.append({"kenh": kenh, "week": w, "dat": dat, "doi_tac": doi_tac, "ok": True})

    # 2. Trạng thái thanh toán: thất bại, hoàn tiền (không đụng vào các dòng HK02 tuần lỗi).
    eligible = [t for t in trips if not (t["doi_tac"] == "HK02" and t["week"] == BUG_WEEK)]
    picks = rng.sample(eligible, FAILED + REFUND_7D + REFUND_LATE)
    for t in picks[:FAILED]:
        t["pay"] = "that_bai"
    for t in picks[FAILED:FAILED + REFUND_7D]:
        t["refund"] = rng.randint(1, 6)
    for t in picks[FAILED + REFUND_7D:]:
        t["refund"] = rng.randint(8, 20)

    # 3. Giá cước: tổng thanh toán thành công của mỗi ô khớp đúng con số pipeline tính ra.
    for kenh, cells in TARGETS.items():
        for w, (_, total) in enumerate(cells):
            cell = [t for t in trips if t["kenh"] == kenh and t["week"] == w]
            for t in cell:
                if t.get("pay") == "that_bai":
                    t["gia"] = rng.randint(60, 250) * 1000
            ok = [t for t in cell if t.get("pay") != "that_bai"]
            if kenh == "doi_tac" and w == BUG_WEEK:
                bug = [t for t in ok if t["doi_tac"] == "HK02"]
                rest = [t for t in ok if t["doi_tac"] != "HK02"]
                assert len(bug) == HK02_BUG_ROWS
                for t, v in zip(bug, chia_tong(rng, len(bug), HK02_BUG_SUM, 60, 250)):
                    t["gia"] = v * 1000
                    t["nghin"] = True
                total_vnd = total - HK02_BUG_SUM
                ok = rest
            else:
                total_vnd = total
            for t, v in zip(ok, chia_tong(rng, len(ok), total_vnd // 1000, 60, 250)):
                t["gia"] = v * 1000

    # 4. Chuyến bị hủy.
    for i in range(CANCEL_FAST + CANCEL_SLOW):
        w = rng.randrange(4)
        kenh = rng.choices(list(TARGETS), weights=[15, 22, 63])[0]
        doi_tac = rng.choice(["HK01", "HK02", "HK03"]) if kenh == "doi_tac" else ""
        trips.append({"kenh": kenh, "week": w, "dat": thoi_diem(rng, w), "doi_tac": doi_tac,
                      "ok": False, "fast": i < CANCEL_FAST})

    trips.sort(key=lambda t: t["dat"])

    chuyen, su_kien, thanh_toan = [], [], []
    for idx, t in enumerate(trips, 1):
        cid = f"CD{idx:06d}"
        dat = t["dat"]
        su_kien.append([cid, "dat", ts(dat)])
        kh = f"KH{rng.randint(1, 3200):05d}"
        if t["ok"]:
            tx = rng.choice(drivers)
            nhan = dat + timedelta(seconds=rng.randint(20, 240))
            don = nhan + timedelta(seconds=rng.randint(120, 600))
            ket = don + timedelta(minutes=rng.randint(8, 50))
            su_kien += [[cid, "nhan", ts(nhan)], [cid, "don", ts(don)], [cid, "ket_thuc", ts(ket)]]
            chuyen.append([cid, kh, tx, t["kenh"], t["doi_tac"], "hoan_thanh", ts(dat), ts(ket), t["gia"]])
            tt_luc = ket + timedelta(seconds=rng.randint(5, 90))
            hoan = ts(tt_luc + timedelta(days=t["refund"], hours=rng.randint(0, 12))) if "refund" in t else ""
            so_tien = t["gia"] // 1000 if t.get("nghin") else t["gia"]
            don_vi = "nghin_VND" if t.get("nghin") else "VND"
            thanh_toan.append([cid, t["doi_tac"], so_tien, don_vi, t.get("pay", "thanh_cong"), ts(tt_luc), hoan])
        else:
            if t["fast"]:
                huy = dat + timedelta(seconds=rng.randint(10, 115))
                tx = ""
            else:
                nhan = dat + timedelta(seconds=rng.randint(20, 100))
                su_kien.append([cid, "nhan", ts(nhan)])
                huy = dat + timedelta(seconds=rng.randint(130, 900))
                tx = rng.choice(drivers)
            su_kien.append([cid, "huy", ts(huy)])
            chuyen.append([cid, kh, tx, t["kenh"], t["doi_tac"], "huy", ts(dat), "", ""])

    thanh_toan.sort(key=lambda r: r[5])
    thanh_toan = [[f"TT{i:06d}"] + r for i, r in enumerate(thanh_toan, 1)]
    su_kien.sort(key=lambda r: (r[2], r[0]))
    su_kien = [[f"SK{i:07d}"] + r for i, r in enumerate(su_kien, 1)]

    tx_app, tx_hs, tx_tt = tao_tai_xe(rng)

    RAW.mkdir(parents=True, exist_ok=True)
    files = {
        "su_kien_ung_dung": (["su_kien_id", "chuyen_id", "loai", "luc"], su_kien),
        "chuyen_di": (["chuyen_id", "hanh_khach_id", "tai_xe_id", "kenh", "doi_tac_id", "trang_thai",
                       "dat_luc", "ket_thuc_luc", "gia_cuoc_vnd"], chuyen),
        "thanh_toan": (["thanh_toan_id", "chuyen_id", "doi_tac_id", "so_tien", "don_vi", "trang_thai",
                        "thanh_toan_luc", "hoan_tien_luc"], thanh_toan),
        "tai_xe_ung_dung": (["tai_xe_id", "ho_ten", "sdt", "bien_so", "cap_nhat"], tx_app),
        "tai_xe_ho_so": (["tai_xe_id", "ho_ten", "sdt", "bien_so", "cap_nhat"], tx_hs),
        "tai_xe_thanh_toan": (["tai_xe_id", "ho_ten", "sdt", "tai_khoan_nhan_tien", "cap_nhat"], tx_tt),
    }
    for name, (header, rows) in files.items():
        with (RAW / f"{name}.csv").open("w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(header)
            w.writerows(rows)
        print(f"  du-lieu/raw/{name}.csv: {len(rows):,} dòng".replace(",", "."))
    print("Xong. Bước tiếp theo: python3 scripts/chay_pipeline.py")


if __name__ == "__main__":
    main()
