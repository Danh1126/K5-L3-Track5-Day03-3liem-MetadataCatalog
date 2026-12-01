# Handout 09 · Chuẩn bị trước Ngày 4: Lineage và chất lượng dữ liệu

> Khoảng 45 phút, làm cá nhân, không nộp. Ngày 4 sẽ dùng lại catalog và glossary của nhóm hôm nay.

Ngày 3 trả lời "bảng nào, nghĩa là gì, của ai". Ngày 4 hỏi tiếp: **con số đó đi qua những bước nào, và mỗi bước có giữ đúng không?**

## 1. Đọc (20 phút)

- Xem lại mục data contract trong [handout 06](06-mdm-va-data-contract.md), đặc biệt phần chất lượng và độ tươi.
- Mở `data/` và tìm đường đi của doanh thu: `trips` → `stg_trips` → `fct_trips` → `fct_revenue_daily` → BC01. Đường của `rev_final_v2` → BC02 thì sao? Bạn có tìm được nó lấy dữ liệu từ đâu không?

## 2. Ba câu hỏi để mang tới lớp (15 phút)

1. Nếu cột `trip_distance` của app đối tác đổi từ dặm sang km giữa tháng, những bảng và báo cáo nào trong catalog của nhóm bị ảnh hưởng? Bạn dựa vào đâu để biết?
2. Chọn một thuật ngữ trong glossary của nhóm. Viết ba kiểm tra chất lượng cho bảng nguồn certified của nó (ví dụ: không âm, không trùng khóa, có dữ liệu trước 06:00).
3. Bảng `rev_final_v2` không có lineage ghi lại. Nếu buộc phải giữ nó thêm một tháng cho HĐQT, bạn sẽ ghi gì vào catalog?

## 3. Chuẩn bị kỹ thuật (10 phút)

- Kéo bản mới nhất của repo nhóm Ngày 3 (nhánh `main` của fork, gồm cả chỗ sửa sau góp ý nếu có).
- Kiểm tra máy còn chạy được `python check_setup.py`.
- Ngày 4 điền mục "Lineage và chất lượng dữ liệu" trong `capstone/van-hanh/charter-v0.md`.
