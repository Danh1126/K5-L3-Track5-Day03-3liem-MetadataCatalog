# Charter quản trị dữ liệu CaseCo · v0 · Nhóm 2 (3liem)

> Charter này lớn dần qua 13 ngày. Ngày 3 chỉ bắt buộc mục "Glossary & catalog". Các mục khác để nguyên dòng "Điền ở Ngày …".

## Phạm vi và mục tiêu

Điền ở Ngày 12.

## Vai trò

Chép bảng RACI nhóm làm ở Ngày 2 vào đây ở Ngày 12.

## Glossary & catalog

- Ai sở hữu chương trình catalog (chức danh): Chủ tịch hội đồng dữ liệu (chịu trách nhiệm chung toàn chương trình; steward dữ liệu vận hành và duy trì nội dung hàng ngày).
- Baseline độ phủ "đủ cả ba" (owner, mô tả đã duyệt, dữ liệu cá nhân) trên các dòng catalog, ngày đo (lấy từ `python3 -m labkit`): 11/11 bộ dữ liệu (100%) đạt đủ cả ba tiêu chí, đo ngày 2026-12-02 (chạy lại `python3 -m labkit --ngay-4` sau khi cập nhật repo để lấy số liệu thực tế của nhóm).
- Mục tiêu sau 90 ngày (số, hạn và một chỉ số chất lượng đi kèm): Đạt 100% độ phủ (đủ owner, mô tả đã duyệt, phân loại dữ liệu cá nhân) cho toàn bộ các bảng đang chạy trên production và 100% các chỉ số trọng yếu (KPI) trên báo cáo điều hành có thuật ngữ đã duyệt trước ngày 2027-03-02; chỉ số chất lượng đi kèm: tỷ lệ sự cố báo cáo sai lệch do hiểu nhầm định nghĩa hoặc thiếu metadata giảm xuống 0 vụ/tháng và ≥ 95% thay đổi schema của các bảng CDE được thông báo trước ít nhất 14 ngày.
- Quy tắc mô tả do AI viết: Mọi mô tả do AI sinh ra bắt buộc mở đầu bằng nhãn `[AI, chưa duyệt]` và chưa được tính là đã có mô tả hợp lệ. Chỉ sau khi Steward rà soát nội dung thực tế, đối chiếu với dữ liệu gốc và gỡ bỏ nhãn này thì dòng dữ liệu mới được tính vào độ phủ.
- Luồng duyệt thuật ngữ (ai đề xuất, ai duyệt, trạng thái nào):
  - **Đề xuất:** Steward dữ liệu hoặc các bên dùng nghiệp vụ soạn thảo định nghĩa (đủ sự kiện, khoảng thời gian, hệ thống nguồn, trường hợp loại trừ) → trạng thái `Nháp (Chờ duyệt)`.
  - **Phê duyệt:** Thuật ngữ dùng nội bộ một khối do Trưởng khối nghiệp vụ (Owner) ký; thuật ngữ dùng chung nhiều khối do Chủ tịch hội đồng dữ liệu ký → chuyển trạng thái `Đã duyệt` kèm số phiên bản (ví dụ `1.0`) và ngày hiệu lực.
  - **Cập nhật/Ngừng dùng:** Mọi thay đổi về cách tính phải nâng phiên bản mới và ghi quyết định; bản cũ chuyển sang trạng thái `Ngừng dùng`.
- Nhịp rà lại catalog và glossary: Rà soát định kỳ hàng quý (3 tháng/lần) toàn bộ danh mục và thuật ngữ; rà soát đột xuất ngay khi có hệ thống/bảng dữ liệu mới đưa vào vận hành, có thay đổi cấu trúc dữ liệu (schema) hoặc phát sinh sự cố sai lệch số liệu.
- Chỉ số này có thể bị "làm đẹp" thế nào, và nhóm chặn bằng cách nào:
  - Cách làm đẹp: Gán tên phòng ban/IT/Data Engineering làm owner cho đủ cột; dùng AI sinh mô tả chung chung rồi xóa hàng loạt nhãn `[AI, chưa duyệt]` mà không kiểm chứng; điền bừa "Không" cho cột dữ liệu cá nhân để tránh quy trình kiểm duyệt PII.
  - Cách chặn: Chạy kiểm tra tự động (`labkit`) để từ chối owner thuộc khối kỹ thuật/phòng ban và phát hiện mô tả sao chép rập khuôn; áp dụng quy tắc 4 mắt (Owner nghiệp vụ ký xác nhận độc lập với Steward trước khi tính vào độ phủ); DPO kiểm tra chéo ngẫu nhiên các bảng đánh dấu "Không" có dữ liệu cá nhân.

## Lineage và chất lượng dữ liệu

Điền ở Ngày 4.

## Bảo vệ dữ liệu cá nhân

Điền ở Ngày 6.

## Vòng đời và lưu giữ

Điền ở Ngày 8.