"""``python3 -m labkit [ĐƯỜNG_DẪN]``: kiểm tra bài trước khi đẩy lên fork."""
import sys

from labkit.submit import check_submission

sys.exit(0 if check_submission(sys.argv[1] if len(sys.argv) > 1 else ".") else 1)
