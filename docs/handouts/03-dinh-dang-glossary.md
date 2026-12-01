# Handout 03 · Định dạng một mục glossary

> Dùng ở phần 0:30–1:05. Diễn giải theo DAMA-DMBOK2 (business glossary, tr. 403–404) và luồng duyệt thuật ngữ của các công cụ catalog mã nguồn mở.

## 1. Vì sao cần định dạng

Một định nghĩa tốt phải qua được **phép thử SQL**: đưa cho một người khác, chỉ cho đọc định nghĩa và công thức, họ viết SQL ra **cùng con số** với bạn. Nếu không, định nghĩa chưa xong. Phần peer review của lab là phép thử này.

## 2. Các trường của một mục (khớp cột trong `ngay-03/glossary.csv`)

| Trường | Bắt buộc | Viết gì |
|---|---|---|
| `term` | Có | Tên thuật ngữ, duy nhất trong các mục đang hiệu lực |
| `definition` | Có | Một câu: là gì, **tính gì và không tính gì**, đơn vị |
| `calculation_formula` | Có (với chỉ số) | Công thức dùng tên cột thật, ví dụ `sum(fare_vnd) where status='completed'` |
| `owner_role` | Có | Chức danh nghiệp vụ chịu trách nhiệm định nghĩa |
| `steward_role` | Có | Người giữ định nghĩa hằng ngày |
| `status` | Có | `draft` → `in_review` → `approved`; thay thế thì `retired` |
| `linked_columns` | Có | `bang.cot`, phân cách bằng `;`, phải có thật trong `data/` |
| `source_report` | Nên có | Báo cáo dùng thuật ngữ (BC01…) |
| `synonyms` | Nên có | Tên khác cùng nghĩa |
| `not_to_confuse_with` | Nên có | Thuật ngữ gần giống mà khác nghĩa |
| `edge_cases` | Có | Ít nhất một ca biên và cách xử lý |
| `updated_date` | Có | YYYY-MM-DD |

## 3. Mẫu đã điền

| Trường | Giá trị |
|---|---|
| term | Doanh thu thuần |
| definition | Tổng giá cước các chuyến hoàn thành trong kỳ, trừ khuyến mãi và hoàn tiền cho khách, chưa gồm VAT, đơn vị VND. |
| calculation_formula | `sum(fare_vnd) - sum(promo_vnd) - sum(refund_vnd)` với `status='completed'`, theo ngày `start_time` giờ Việt Nam |
| owner_role | CFO-OFFICE |
| steward_role | FIN-STEWARD |
| status | approved |
| synonyms | Net revenue |
| not_to_confuse_with | GMV (tổng giá trị giao dịch, chưa trừ gì) |
| edge_cases | Chuyến qua nửa đêm tính vào ngày bắt đầu; hoàn tiền phát sinh tháng sau trừ vào tháng phát sinh hoàn tiền |

*(Cột `promo_vnd`, `refund_vnd` chỉ là ví dụ minh họa định dạng. Trong lab, chỉ liên kết tới cột có thật.)*

**Xung đột tên.** Khi hai báo cáo dùng một tên cho hai nghĩa, có hai cách: **tách tên** (ví dụ "Doanh thu gộp" và "Doanh thu thuần", mỗi cái một mục) hoặc **chốt một nghĩa** và cho mục kia `retired` kèm ghi chú thay bằng gì. Không giữ hai mục cùng tên đang hiệu lực.

## 4. Bài tập nhanh: năm mục lỗi

Mỗi mục dưới đây sai ít nhất một điều. Chỉ ra lỗi rồi viết lại.

| # | Mục | Gợi ý tìm lỗi |
|---:|---|---|
| 1 | **Khách hàng active**: khách hàng còn hoạt động. | Định nghĩa vòng tròn |
| 2 | **Tỷ lệ hủy chuyến**: số chuyến hủy chia tổng chuyến. Owner: DE-LEAD. | Owner; mẫu số gồm gì? |
| 3 | **Doanh thu**: xem bảng `rev_final_v2`. | Định nghĩa bằng vị trí lưu, không phải ý nghĩa |
| 4 | **Nợ xấu**: khoản vay có vấn đề, tính theo chuẩn ngành. | "Có vấn đề", "chuẩn ngành" không viết được SQL |
| 5 | **Quãng đường chuyến**: giá trị cột `trip_distance`. | Thiếu đơn vị (xem [Mars Climate Orbiter](../ho-so-ca/mars-climate-orbiter.md)) |

Những từ báo hiệu định nghĩa chưa qua phép thử SQL: *hoạt động, có vấn đề, hợp lệ, chính thức, chuẩn, gần đây, thường xuyên, khoảng*.
