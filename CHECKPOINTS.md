# Điểm tự kiểm · Track 5 · Day 03

## Ba ca (theo lịch giảng viên)

| Ca | Đầu ra | Kiểm tra trước khi sang ca sau |
|---|---|---|
| Ca 1 · PHE | `ngay-03/ca-1-thuat-ngu.md` | Bảng A/B/C có đủ sự kiện, khoảng thời gian, nguồn. Nhóm nói được vì sao ba con số "chuyến hoàn thành" của CaseCo khác nhau mà không ai nhập sai. Đã đổi vai. |
| Ca 2 · Citigroup | `ngay-03/ca-2-lineage.md` | Nhóm phân biệt được câu hỏi của catalog và câu hỏi của lineage. Bảng 5 bước có cột "Đổi con số?" và "Báo cho ai". Đã đổi vai. |
| Ca 3 · Target Canada | `ngay-03/ca-3-du-lieu-chu.md` | Mỗi lỗi (đơn vị, thứ tự kích thước, tiền tệ, dữ liệu giả) có chỗ lẽ ra phải chặn. Năm cam kết hợp đồng đều có con số hoặc số ngày. |

## Lab 3 (12:00–13:00 · 45 phút làm, 15 phút demo)

| Chặng | Việc nhóm làm | Kiểm tra trước khi chuyển bước |
|---|---|---|
| Phân công (12:00–12:03) | Chia hai mảng: nghiệp vụ và kỹ thuật; chọn một quan sát viên giữ phiếu chấm. | Bảng phân công trong `lab-catalog.md` có tên GitHub ở cả hai mảng. Mảng kỹ thuật đã chạy `chay_pipeline.py` không lỗi. |
| Thuật ngữ (12:03–12:12) | Viết "Chuyến hoàn thành" và "Doanh thu theo kênh"; chọn người duyệt. | Mỗi thuật ngữ có sự kiện, khoảng thời gian, hệ thống nguồn, cái gì không tính. Người duyệt là một chức danh, không phải "hội đồng". |
| Catalog và lineage (12:12–12:27) | Nghiệp vụ điền catalog (trong giờ ít nhất 8 dòng, đủ 11 dòng trước Ngày 4), vẽ lineage tay. Kỹ thuật chạy `lineage.py --tac-dong thanh_toan` và `--ghi`, đọc SQL. | Ít nhất 8 dòng có owner là chức danh nghiệp vụ. Lineage vẽ tay có bước nằm ngoài SQL. Nhóm biết bảng nào phía sau bị ảnh hưởng nếu `thanh_toan` đổi. |
| Hợp đồng và tìm lỗi (12:27–12:39) | Nghiệp vụ viết hợp đồng `chuyen_di`. Kỹ thuật tìm vì sao một kênh giảm khoảng 18%. | Hợp đồng có đơn vị tiền, ngưỡng là con số, số ngày báo trước. Nhóm chỉ ra mức giảm nào là lỗi dữ liệu, mức nào là thật, có bằng chứng. |
| Xuất file và tự chấm (12:39–12:45) | Quan sát viên chấm theo 5 tiêu chí; xuất file từ trang lab vào repo, chạy `python3 -m labkit`. | Phiếu chấm có điểm. Đã bổ sung các ô còn thiếu sau khi xuất và soát năm tệp theo [checklist cuối buổi](SUBMISSION.md#kiểm-tra-trước-khi-nộp). |
| Demo (12:45–13:00) | Mỗi nhóm khoảng 2 phút: mức giảm nào là lỗi dữ liệu, bằng chứng truy được (bảng, bước SQL, dòng dữ liệu), owner nào phải được báo. | Người trình bày chỉ vào file trong fork, không đọc từ trí nhớ. |

## Sau buổi

| Mốc | Kiểm tra |
|---|---|
| Trước buổi Ngày 4 | Có 11 dòng catalog, ít nhất 10 thuật ngữ, golden record tài xế mỗi trường có nguồn sự thật, lineage tự động mới nhất và một khác biệt có lý do. Đã cập nhật charter và dòng Metadata trong bảng trưởng thành. Bài viết cá nhân đã nộp LMS. Xem [checklist trước Day 04](SUBMISSION.md#kiểm-tra-trước-khi-nộp). |
