# Handout 02 · Ba loại metadata

> Dùng ở phần 0:10–0:30. Diễn giải theo DAMA-DMBOK2, chương Metadata Management (tr. 400–401).

**Metadata là dữ liệu mô tả dữ liệu.** Nó trả lời ba nhóm câu hỏi khác nhau, do ba nhóm người khác nhau giữ.

| Loại | Trả lời câu | Ví dụ | Ai thường giữ | Tự động thu được? |
|---|---|---|---|---|
| **Kỹ thuật** | Dữ liệu nằm đâu, hình dạng ra sao? | tên bảng, tên cột, kiểu dữ liệu, khóa chính, phân vùng, hệ thống nguồn | Data Engineering | Phần lớn có, đọc từ schema |
| **Nghiệp vụ** | Dữ liệu nghĩa là gì, ai chịu trách nhiệm? | định nghĩa, công thức, đơn vị, owner, steward, nhãn phân loại, miền giá trị hợp lệ, lỗi đã biết | Owner và steward nghiệp vụ | **Không**, phải có người viết và duyệt |
| **Vận hành** | Dữ liệu đang sống thế nào? | lần chạy job gần nhất, job nào ghi, số truy vấn mỗi tuần, lỗi chất lượng gần nhất, độ tươi | Nền tảng, tự ghi log | Có, từ log |

Điểm mấu chốt: công cụ catalog nào cũng **tự quét được metadata kỹ thuật và vận hành**. Phần khó, phần làm cho catalog có ích, là **metadata nghiệp vụ**, và đó là việc của con người.

## Bài tập: phân loại 15 trường về bảng `trips`

Đánh K (kỹ thuật), N (nghiệp vụ) hay V (vận hành) cho từng dòng.

| # | Trường | K / N / V |
|---:|---|---|
| 1 | Tên cột `fare_vnd` | |
| 2 | Kiểu dữ liệu của `start_time` là TIMESTAMP | |
| 3 | `trip_id` là khóa chính | |
| 4 | Bảng phân vùng theo ngày `start_time` | |
| 5 | "Một dòng là một chuyến đặt, kể cả chuyến bị hủy" | |
| 6 | "Doanh thu chỉ tính chuyến `status = completed`" | |
| 7 | Owner là COO | |
| 8 | Steward là OPS-STEWARD | |
| 9 | Nhãn sơ bộ: confidential | |
| 10 | `status` chỉ nhận completed, cancelled, no_show | |
| 11 | "`trip_distance` của app đối tác tính bằng dặm trước 2026-03" (lỗi đã biết) | |
| 12 | Job `load_trips` chạy lần cuối 02:15 hôm nay | |
| 13 | Job nào ghi vào bảng | |
| 14 | 120 truy vấn mỗi tuần | |
| 15 | Lỗi chất lượng gần nhất: 3 dòng `fare_vnd` âm, ngày 28/11 | |

<details><summary>Đáp án để tự so sau khi thảo luận</summary>

K: 1, 2, 3, 4 · N: 5, 6, 7, 8, 9, 10, 11 · V: 12, 13, 14, 15.

Dòng 10 và 11 hay bị xếp nhầm sang K. Miền giá trị hợp lệ và lỗi đã biết là **ý nghĩa** của dữ liệu; một hệ thống không tự biết `status` đáng lẽ chỉ có ba giá trị.

</details>

## Glossary, data dictionary, catalog khác nhau thế nào

| | Business glossary | Data dictionary | Data catalog |
|---|---|---|---|
| Đơn vị mô tả | Một **khái niệm** nghiệp vụ ("Doanh thu thuần") | Một **cột** trong một bảng | Một **tài sản** (bảng, báo cáo, mô hình, API) |
| Có gắn hệ thống không? | Không; một thuật ngữ có thể ứng với nhiều cột ở nhiều bảng | Có | Có |
| Ai viết | Owner nghiệp vụ, steward | Data Engineering | Cả hai, cộng phần tự quét |

Catalog tốt **liên kết** cả ba: mục catalog của `fct_revenue_daily` chỉ tới thuật ngữ "Doanh thu gộp" trong glossary (bảng này cộng giá cước chuyến completed, chưa trừ hoàn tiền), và cột `revenue_vnd` trong data dictionary.

> Câu hỏi bỏ phiếu mở màn: "Có data catalog rồi thì không cần glossary." Đồng ý hay không? Giữ câu trả lời; cuối ngày bỏ phiếu lại trong reflection.
