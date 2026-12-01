# Điểm tự kiểm · Track 5 · Day 03

| Chặng | Việc nhóm làm | Kiểm tra trước khi chuyển bước |
|---|---|---|
| Chấm điểm (2:00–2:20) | Trên trang lab, xem số truy vấn, báo cáo, cột dữ liệu cá nhân và mô hình của 30 bảng; chốt ngưỡng; lấy 20 bảng điểm cao nhất. | Mọi bảng có dữ liệu cá nhân nhạy cảm (CCCD, GPS, điểm tín dụng, khuôn mặt) có trong danh sách 20. Bảng chỉ có dữ liệu cá nhân cơ bản mà nằm ngoài 20 vẫn phải thêm vào catalog. Nhóm nói được vì sao `rev_final_v2` và `dim_date` điểm cao. |
| Catalog (2:20–3:00) | Chia 20 bảng cho các cặp. Mỗi mục: mô tả, owner, steward, nhãn, thuật ngữ, nguồn, trạng thái. | Không owner nào là DE, BI hay steward. Bảng có dữ liệu cá nhân không `public`/`internal`. Đã chọn bảng doanh thu chuẩn và đánh dấu bảng bỏ. |
| Glossary (3:00–3:30) | Sửa 15 dòng nháp, giải quyết ba cặp xung đột, liên kết thuật ngữ với cột. | Không còn hai dòng cùng tên đang hiệu lực. Mỗi định nghĩa có công thức và một ca biên. |
| Độ phủ (3:30–3:45) | Viết SQL độ phủ trong `starter.ipynb` (hoặc chạy `ngay-03/do-phu.sql` bằng DuckDB), ghi bốn số baseline có ngày (30 bảng và top 20) vào `lab-catalog.md` mục 3; charter ghi số "đủ cả ba" của hai tập kèm ngày đo. Cột "Sau lab" trên trang tự tính từ catalog của nhóm. | Có bốn số cho 30 bảng và bốn số cho top 20. Charter có mục tiêu 90 ngày và một chỉ số chất lượng. |
| Peer review (3:45–4:00) | Đưa 3 định nghĩa cho cặp kia viết SQL, so kết quả, sửa định nghĩa lệch. | Ba khối SQL dán vào `lab-catalog.md`, mỗi khối ghi khớp hay không. |
| Nộp (trước 23:59) | Tải tệp từ trang lab vào `ngay-03/`, cập nhật mức trưởng thành, chạy tự kiểm, đẩy lên `main` của fork, nộp link fork trên LMS. | Thấy `Sẵn sàng nộp`. Fork có đủ bảy tệp theo [hướng dẫn](SUBMISSION.md). Reflection đã nộp LMS. |
