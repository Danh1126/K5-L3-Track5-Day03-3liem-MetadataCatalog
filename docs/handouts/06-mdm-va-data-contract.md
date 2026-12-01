# Handout 06 · MDM, golden record và data contract

> Dùng ở phần 1:45–2:00 (K11, K12). Phần mở rộng của lab dùng `data/mdm_ung_vien_trung.csv`. Mẫu hợp đồng diễn giải theo Open Data Contract Standard (ODCS) của Bitol.

## 1. Master data và golden record

**Master data** là dữ liệu về các thực thể cốt lõi dùng chung nhiều hệ thống: khách hàng, tài xế, xe, sản phẩm, chi nhánh. Ở CaseCo, một khách hàng có thể nằm trong CRM (app gọi xe) và LOS (hệ thống cho vay) với hai mã khác nhau.

**Golden record** là bản ghi tốt nhất về một thực thể, được dựng bằng cách:

1. **Khớp (match):** tìm các bản ghi cùng một người dù viết khác nhau.
2. **Hợp nhất (merge):** gom chúng thành một nhóm, giữ liên kết về bản gốc.
3. **Chọn giá trị (survivorship):** với từng trường, quy tắc nào quyết định giữ giá trị nào.

Ví dụ trong dữ liệu lab:

| record_id | source_system | full_name | phone | district |
|---|---|---|---|---|
| CRM-1001 | CRM | Nguyễn Minh Khoa | 0901234117 | Quận 7 |
| LOS-5521 | LOS | Nguyen Minh Khoa | 901234117 | Q7 |

Chuẩn hóa trước khi khớp: bỏ dấu và viết thường tên, thêm số 0 đầu cho SĐT, quy "Q7" về "Quận 7". Sau chuẩn hóa, hai dòng trùng tên, SĐT, quận.

**Quy tắc survivorship** hay gặp (chọn theo từng trường, ghi lý do):

| Quy tắc | Ví dụ |
|---|---|
| Nguồn tin cậy nhất | Họ tên theo LOS vì LOS đối chiếu CCCD |
| Mới nhất | Địa chỉ theo `updated_at` gần nhất |
| Đầy đủ nhất | Email: lấy giá trị không trống |
| Phổ biến nhất | Quận xuất hiện nhiều nhất trong các nguồn |

Rủi ro: gộp nhầm hai người khác nhau (cùng tên, cùng quận) tệ hơn để trùng. Ca không chắc chắn cần steward duyệt tay.

## 2. Data contract

**Data contract** là thỏa thuận giữa bên **sản xuất** dữ liệu và bên **dùng**, viết thành tệp máy đọc được, kiểm tra tự động. Catalog mô tả dữ liệu đang thế nào; contract cam kết dữ liệu **phải** thế nào.

Tối thiểu một contract cần năm nhóm nội dung:

| Nhóm | Ví dụ cho `fct_revenue_daily` |
|---|---|
| **Schema** | cột `booking_date` DATE, `city` VARCHAR, `revenue_vnd` BIGINT, `trip_count` INT; khóa (booking_date, city) |
| **Ngữ nghĩa** | `revenue_vnd` theo thuật ngữ glossary đã duyệt, đơn vị VND, chưa VAT |
| **Chất lượng và độ tươi (SLA)** | không âm, không trùng khóa; có số ngày hôm qua trước 06:00 |
| **Người chịu trách nhiệm hai phía** | bên sản xuất: DE-STEWARD; bên dùng: FIN-STEWARD; owner CFO-OFFICE |
| **Phiên bản** | thay đổi phá vỡ (đổi tên, đổi nghĩa cột) phải tăng phiên bản chính và báo trước |

ODCS (Bitol, Linux Foundation AI & Data) là một chuẩn mở dạng YAML cho các nội dung này. Hôm nay chỉ cần nắm khái niệm; Ngày 4 (lineage và chất lượng dữ liệu) sẽ dùng lại.

## 3. Ba thứ liên quan nhau

- **Glossary** chốt nghĩa của "Doanh thu thuần".
- **Catalog** chỉ ra bảng nào là nguồn certified của thuật ngữ đó.
- **Contract** cam kết bảng đó giữ đúng nghĩa và đúng giờ, và báo trước khi đổi.

Thiếu glossary, contract không có nghĩa để cam kết. Thiếu contract, catalog đúng hôm nay có thể sai ngày mai.
