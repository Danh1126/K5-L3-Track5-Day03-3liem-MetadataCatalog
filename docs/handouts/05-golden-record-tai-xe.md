# Handout 05 · Golden record cho dữ liệu tài xế

> Làm sau buổi, trước Ngày 4 (không làm trong giờ lab). File của nhóm: `capstone/catalog/golden-record-tai-xe.md`.

## 1. Dữ liệu chủ và golden record

**Dữ liệu chủ** (master data) là dữ liệu về các thực thể cốt lõi mà nhiều quy trình dùng chung: khách hàng, tài xế, sản phẩm, cửa hàng. Nó được nhập một lần và được dùng lại khắp nơi, nên sai một lần là sai ở mọi nơi. Ở Ca 3, Target Canada nhập dữ liệu hàng hóa cho hàng chục nghìn mặt hàng dưới áp lực tiến độ; dữ liệu sai đi thẳng vào chuỗi cung ứng.

**Golden record** là bản ghi tốt nhất của một thực thể, ghép từ nhiều nguồn theo **quy tắc chọn nguồn** (survivorship) đã viết ra trước.

## 2. Ba hệ thống cùng giữ tài xế ở CaseCo

| Hệ thống | File | Ai cập nhật | Mạnh ở |
| --- | --- | --- | --- |
| Ứng dụng tài xế | `tai_xe_ung_dung.csv` | Tài xế tự sửa | Thông tin tài xế vừa đổi |
| Hồ sơ tài xế | `tai_xe_ho_so.csv` | Nhóm Quản lý tài xế, sau khi kiểm giấy tờ | Họ tên, biển số đã xác minh |
| Thanh toán | `tai_xe_thanh_toan.csv` | Hệ thống thanh toán | Tài khoản nhận tiền |

Mở ba file, tìm `TX0023`, so từng trường.

## 3. Viết quy tắc chọn nguồn

Cho mỗi trường (họ tên, số điện thoại liên lạc, biển số, tài khoản nhận tiền), ghi:

- **Nguồn ưu tiên 1 và 2**, kèm lý do: nguồn nào đã được xác minh, nguồn nào là nơi trường đó sinh ra.
- **Khi hai nguồn mâu thuẫn**: một quy tắc kiểm tra được. "Lấy bản mới nhất" chỉ đúng nếu ngày cập nhật đáng tin; "lấy bản đúng" không phải là quy tắc.

Gợi ý: trường nào sai thì tiền đi nhầm người? Trường đó cần quy tắc chặt nhất, và có thể cần người xác nhận chứ không gộp tự động.

## 4. Bản ghi trùng

Ứng dụng tài xế có 5 mã kết thúc bằng `-B`: cùng một người đăng ký hai lần. Quy tắc gộp của nhóm phải nói: dựa vào trường nào để biết là một người, giữ mã nào, các chuyến cũ của mã bị gộp đi đâu, và ai duyệt việc gộp.

## 5. Owner và steward

Owner của dữ liệu tài xế là một chức danh nghiệp vụ, không phải hệ thống nào đang chứa nó. Steward là người theo dõi bản ghi trùng và mâu thuẫn hằng ngày.
