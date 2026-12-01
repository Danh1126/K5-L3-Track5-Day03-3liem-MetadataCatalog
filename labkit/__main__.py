"""``python3 -m labkit [--ngay-4] [ĐƯỜNG_DẪN]``: kiểm tra bài trước khi đẩy lên fork."""
from __future__ import annotations

import argparse
import sys

from labkit.submit import check_submission


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python3 -m labkit", description="Kiểm tra bài Lab Ngày 3 trước khi nộp.")
    ap.add_argument("path", nargs="?", default=".", help="gốc repo của nhóm (mặc định: thư mục hiện tại)")
    ap.add_argument("--ngay-4", action="store_true", help="kiểm theo mốc trước buổi Ngày 4")
    args = ap.parse_args(argv)
    return 0 if check_submission(args.path, ngay4=args.ngay_4) else 1


if __name__ == "__main__":
    sys.exit(main())
