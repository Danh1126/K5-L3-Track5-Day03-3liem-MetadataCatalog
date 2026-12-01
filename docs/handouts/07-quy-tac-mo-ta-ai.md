# Handout 07 · AI viết mô tả catalog: quy tắc và tranh luận

> Dùng ở phần tranh luận 2:00–2:10 và phần mở rộng của lab. Thông tin sản phẩm cập nhật đến 11/2026; công cụ thay đổi nhanh, kiểm tra lại trang chính thức trước khi trích.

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

1. Mọi mô tả AI soạn bắt đầu bằng `[AI, chưa duyệt]` và ghi `description_source: ai_unreviewed`.
2. Mô tả `ai_unreviewed` **không tính** vào KPI độ phủ.
3. Steward đọc, sửa, rồi đổi sang `ai_reviewed` và bỏ tiền tố. Steward chịu trách nhiệm như thể tự viết.
4. AI **không** chọn owner, nhãn phân loại hay `trust_status`. Đó là quyết định có trách nhiệm giải trình.
5. Không đưa dữ liệu thật (giá trị trong cột có dữ liệu cá nhân) vào prompt; chỉ đưa tên cột, kiểu, số liệu tổng hợp.

## 3. Vì sao cần quy tắc

- **Mô tả trôi chảy nhưng sai** là loại lỗi khó thấy nhất. AI nhìn cột `rev_final_v2.doanh_thu_rong` sẽ viết "doanh thu ròng theo ngày" rất tự tin, dù không ai biết bảng đó trừ những gì.
- **Agent đọc catalog để chọn bảng.** Mô tả sai trong catalog trở thành câu trả lời sai của agent, ở tốc độ máy.
- **KPI bị thổi phồng.** Một lệnh AI có thể đẩy "% có mô tả" từ 40% lên 100% trong một giờ (xem [handout 05](05-kpi-do-phu-va-goodhart.md)).

## 4. Tranh luận (10 phút)

> **"CaseCo nên cho AI viết mô tả cho cả 3.000 bảng trong tuần này."**

Chia hai phe. Mỗi phe có 3 phút, rồi 4 phút phản biện tự do. Mỗi lập luận phải dẫn một chi tiết: một bảng trong `data/`, một con số độ phủ, hay một tính năng công cụ ở mục 1.

Gợi ý câu hỏi cho phe ủng hộ: 3.000 bảng × 10 phút = 500 giờ người; bảng nào không ai dùng thì mô tả nháp vẫn hơn trống? Gợi ý cho phe phản đối: ai duyệt 3.000 mô tả; bảng nào AI sẽ mô tả sai một cách tự tin nhất?

Kết thúc: lớp không bỏ phiếu thắng thua; mỗi nhóm ghi **một quy tắc** họ sẽ đưa vào charter (mục "Quy tắc mô tả do AI viết").
