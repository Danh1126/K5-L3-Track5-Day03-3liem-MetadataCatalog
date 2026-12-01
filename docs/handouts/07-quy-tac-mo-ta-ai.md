# Handout 07 · AI viết mô tả catalog: quy tắc

> Dùng khi nhóm điền cột Mô tả của catalog (Lab 3) và khi viết mục "Quy tắc mô tả do AI viết" trong charter. Thông tin sản phẩm cập nhật đến 11/2026; công cụ thay đổi nhanh, kiểm tra lại trang chính thức trước khi trích.

## 1. Bối cảnh

Hầu hết công cụ catalog lớn đã có tính năng AI gợi ý mô tả bảng và cột, và nhiều công cụ mở catalog cho agent qua giao thức MCP (Model Context Protocol). Một vài mốc:

| Công cụ | Điều đáng chú ý cho bài học |
|---|---|
| Databricks Unity Catalog | AI gợi ý mô tả; người dùng phải xem lại trước khi lưu. Có Domains, Metrics và Glossary trong catalog |
| DataHub | Có MCP server và Agent Registry (bản Cloud 2.1); mô tả AI chưa được duyệt được đánh dấu riêng |
| OpenMetadata | Bản 2.0 (24/8/2026) tích hợp sẵn MCP server; thuật ngữ glossary có luồng duyệt (reviewer phải chấp thuận) |
| Microsoft Purview | Unified Catalog đang được thay; được duy trì tới 12/11/2027, phần quản trị chuyển sang Fabric OneLake catalog |

Điểm chung: các công cụ **phân biệt mô tả người viết và mô tả máy đề xuất**, và đặt một bước duyệt ở giữa.

## 2. Quy tắc của lớp

1. Mô tả do AI soạn mà chưa ai duyệt bắt đầu bằng `[AI, chưa duyệt]` trong cột Mô tả của `capstone/catalog/README.md`.
2. Dòng còn tiền tố đó **không tính** là "mô tả đã duyệt" khi `python3 -m labkit` đo độ phủ "đủ cả ba" (owner, mô tả đã duyệt, dữ liệu cá nhân).
3. Steward đọc, sửa, rồi bỏ tiền tố. Bỏ tiền tố nghĩa là steward chịu trách nhiệm như thể tự viết.
4. AI **không** chọn owner, steward, cột dữ liệu cá nhân hay CDE. Đó là quyết định có trách nhiệm giải trình.
5. Không đưa giá trị thật trong cột có dữ liệu cá nhân (họ tên, số điện thoại, tài khoản nhận tiền) vào prompt; chỉ đưa tên cột, kiểu, số liệu tổng hợp.

## 3. Vì sao cần quy tắc

- **Mô tả trôi chảy nhưng sai** là loại lỗi khó thấy nhất. AI nhìn cột `so_tien` của `thanh_toan` sẽ viết "số tiền thanh toán, đơn vị đồng" rất tự tin, dù chưa ai kiểm tra mọi dòng có cùng một đơn vị hay không. Nếu sai, nó sai đúng ở chỗ làm hỏng dashboard.
- **Agent đọc catalog để chọn bảng.** Mô tả sai trong catalog trở thành câu trả lời sai của agent, ở tốc độ máy.
- **Chỉ số bị thổi phồng.** Một lệnh AI có thể đẩy "% bảng có mô tả" lên 100% trong một giờ. Vì vậy độ phủ chỉ tính mô tả đã duyệt, và charter cần thêm một chỉ số chất lượng đi kèm.

## 4. Thảo luận nhanh

> **"CaseCo nên cho AI viết mô tả cho cả 3.000 bảng trong tuần này."**

Ủng hộ: 3.000 bảng × 10 phút là 500 giờ người; bảng không ai dùng thì mô tả nháp vẫn hơn trống. Phản đối: ai duyệt 3.000 mô tả; bảng nào AI sẽ mô tả sai một cách tự tin nhất? Mỗi nhóm ghi **một quy tắc** vào mục "Quy tắc mô tả do AI viết" của `capstone/van-hanh/charter-v0.md`.
