# Golden record · Tài xế

> Ví dụ hư cấu ở CaseCo. Ba hệ thống cùng giữ thông tin tài xế: tai_xe_ung_dung, tai_xe_ho_so, tai_xe_thanh_toan. File này ghi quy tắc chọn nguồn (survivorship) cho từng trường.

**Owner của dữ liệu tài xế:** Trưởng nhóm Quản lý tài xế
**Steward:** Steward dữ liệu tài xế
**Ngày hiệu lực:** 2026-12-21

| Trường | Nguồn ưu tiên 1 | Nguồn ưu tiên 2 | Khi hai nguồn mâu thuẫn |
| --- | --- | --- | --- |
| Họ tên | Hồ sơ giấy tờ | Ứng dụng tài xế | Giữ bản có dấu theo giấy tờ. Bản viết hoa không dấu của hệ thống thanh toán chỉ dùng để khớp, không ghi đè. |
| Số điện thoại liên lạc | Ứng dụng tài xế (tài xế tự sửa) | Hồ sơ giấy tờ | Giữ số ứng dụng. Nếu hệ thống thanh toán có số khác, ghi chú để xác minh với tài xế, không tự đổi. |
| Biển số xe | Hồ sơ giấy tờ | Ứng dụng tài xế | Giữ biển số giấy tờ. Xác minh với tài xế nếu khác, vì có thể đã đổi xe. |
| Tài khoản nhận tiền | Hệ thống thanh toán | Không áp dụng, chỉ một nguồn có trường này | Giữ nguồn duy nhất. Mọi thay đổi phải được xác minh trước khi ghi. |

## Bản ghi trùng

Ứng dụng tài xế có các mã kết thúc bằng -B: cùng một người đăng ký hai lần. Quy tắc gộp của nhóm:

- Khóa gộp: số điện thoại và biển số. Đã kiểm trên 5/5 cặp -B: họ tên, số điện thoại và biển số giống nhau.
- Giữ mã gốc, không giữ mã -B, bất kể cap_nhat. Trong cả 5 cặp, bản -B có cap_nhat mới hơn, nên chọn theo thời gian sẽ sai.
- Không có chuyến nào trong chuyen_di gắn với mã -B, nên gộp không làm đổi lịch sử chuyến.
- Mỗi lần gộp ghi một issue: mã gốc, mã bị gộp, thời điểm, người duyệt.
- Steward dữ liệu tài xế duyệt. Nếu việc gộp ảnh hưởng tài khoản nhận tiền, báo Trưởng khối Tài chính trước khi gộp.

## Vấn đề còn mở

| Vấn đề | Người chịu trách nhiệm | Điều kiện đóng |
| --- | --- | --- |
| Biển số không đồng nhất định dạng (ví dụ TX0084 viết 29D--xxx.87) | Steward dữ liệu tài xế | Chuẩn hóa định dạng trước khi so khớp |
| 17/120 tài xế có số điện thoại ở hệ thống thanh toán khác hai nguồn còn lại (kết quả đếm trong truy-van-mau.txt) | Steward dữ liệu tài xế | Xác minh từng trường hợp với tài xế; hiện giữ số của ứng dụng |
| Ngày hiệu lực 2026-12-21 (giả định, ngày duyệt 2026-12-04) | Chủ tịch hội đồng dữ liệu | Đổi nếu ngày duyệt thật khác |
