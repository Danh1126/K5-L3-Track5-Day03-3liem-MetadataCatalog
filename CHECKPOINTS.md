# Điểm tự kiểm · Track 5 · Day 03

## Ba ca (10:30–12:00)

Xem [bảng phân ca và vai bốc thăm](README.md#bảng-phân-ca) trước khi chuẩn bị.

| Ca | Đầu ra | Kiểm tra trước khi sang ca sau |
|---|---|---|
| Ca 1 · PHE (10:30–11:00) | `ngay-03/ca-1-thuat-ngu.md` | Bảng A/B/C có đủ sự kiện, khoảng thời gian, nguồn. Nhóm nói được vì sao ba con số "chuyến hoàn thành" của CaseCo khác nhau mà không ai nhập sai. |
| Ca 2 · Citigroup (11:00–11:30) | `ngay-03/ca-2-lineage.md` | Nhóm phân biệt được câu hỏi của catalog và câu hỏi của lineage. Bảng 5 bước có cột "Đổi con số?" và "Báo cho ai". |
| Ca 3 · Target Canada (11:30–12:00) | `ngay-03/ca-3-du-lieu-chu.md` | Mỗi lỗi (đơn vị, thứ tự kích thước, tiền tệ, dữ liệu giả) có chỗ lẽ ra phải chặn. Năm cam kết hợp đồng đều có con số hoặc số ngày. |

## Lab 3 (50 phút)

| Chặng | Việc nhóm làm | Kiểm tra trước khi chuyển bước |
|---|---|---|
| Phân công (5′) | Chia hai mảng: nghiệp vụ và kỹ thuật; chọn một quan sát viên giữ phiếu chấm. | Bảng phân công trong `lab-catalog.md` có tên GitHub ở cả hai mảng. Mảng kỹ thuật đã chạy `chay_pipeline.py` không lỗi. |
| Thuật ngữ (10′) | Viết "Chuyến hoàn thành" và "Doanh thu theo kênh"; chọn người duyệt. | Mỗi thuật ngữ có sự kiện, khoảng thời gian, hệ thống nguồn, cái gì không tính. Người duyệt là một chức danh, không phải "hội đồng". |
| Catalog và lineage (15′) | Nghiệp vụ điền catalog 11 bộ dữ liệu, vẽ lineage tay. Kỹ thuật chạy `lineage.py --tac-dong thanh_toan` và `--ghi`, đọc SQL. | Ít nhất 8 dòng có owner là chức danh nghiệp vụ. Lineage vẽ tay có bước nằm ngoài SQL. Nhóm biết bảng nào phía sau bị ảnh hưởng nếu `thanh_toan` đổi. |
| Golden record và hợp đồng (12′) | Viết quy tắc chọn giá trị cho tài xế ở ba hệ thống; viết hợp đồng `chuyen_di`. Kỹ thuật tìm vì sao một kênh giảm khoảng 18%. | Mỗi trường của tài xế có nguồn sự thật. Hợp đồng có đơn vị tiền, ngưỡng là con số, số ngày báo trước. Nhóm chỉ ra mức giảm nào là lỗi dữ liệu, mức nào là thật, có bằng chứng. |
| Chữa (8′) | Quan sát viên chấm theo 5 tiêu chí; xuất file từ trang lab vào repo. | Phiếu chấm có điểm. Đã bổ sung các ô còn thiếu sau khi xuất và soát sáu tệp theo [checklist cuối buổi](SUBMISSION.md#kiểm-tra-trước-khi-nộp). |

## Sau buổi

| Mốc | Kiểm tra |
|---|---|
| Trước buổi Ngày 4 | Có 11 dòng catalog, ít nhất 10 thuật ngữ, lineage tự động mới nhất và một khác biệt có lý do. Đã cập nhật charter và dòng Metadata trong bảng trưởng thành. Bài viết cá nhân đã nộp LMS. Xem [checklist trước Day 04](SUBMISSION.md#kiểm-tra-trước-khi-nộp). |
