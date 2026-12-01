# Handout 09 · Việc trước buổi Ngày 4

Ngày 3 trả lời "con số nghĩa là gì, từ đâu ra, của ai". Ngày 4 hỏi tiếp: **mỗi bước trên đường đi có giữ con số đúng không?** Có hai việc: một việc nhóm, một việc cá nhân.

## 1. Bài nhóm: đẩy lên fork

Đẩy tiếp lên nhánh `main` của **cùng fork** đã nộp cuối buổi. Kiểm tra tự động theo [RUBRIC](../../RUBRIC.md#bài-nhóm-trước-buổi-ngày-4-kiểm-tra-tự-động).

- `capstone/catalog/README.md` đủ 11 dòng: owner là chức danh nghiệp vụ, cột dữ liệu cá nhân ghi Có hoặc Không.
- `capstone/thuat-ngu.md` ít nhất 10 thuật ngữ, mỗi thuật ngữ có sự kiện, khoảng thời gian, hệ thống nguồn, steward, người duyệt.
- Chạy `python3 scripts/lineage.py --ghi` và ghi ít nhất một khác biệt giữa lineage tự động và lineage vẽ tay, kèm lý do ([handout 04](04-catalog-va-lineage.md)).
- Nếu cuối buổi nhóm dưới 60 điểm Lab 3: sửa theo góp ý trên cùng fork.

Chạy `python3 -m labkit --ngay-4` trước khi đẩy rồi đối chiếu [checklist của mốc Ngày 4](../../SUBMISSION.md#kiểm-tra-trước-khi-nộp), gồm mục Glossary & catalog trong charter và dòng Metadata trong bảng trưởng thành.

## 2. Bài viết cá nhân: nộp trên LMS

Làm một mình, **tối đa 500 chữ kèm một hình lineage**, nộp trên LMS trước buổi Ngày 4. Không nộp qua repo.

Chọn **một con số quan trọng ở nơi bạn làm** (hoặc ở CaseCo nếu chưa đi làm) và viết bốn phần:

| Phần | Trọng số | Viết gì |
|---|---|---|
| Định nghĩa | 25% | Sự kiện, khoảng thời gian, hệ thống nguồn, và cái gì **không** tính ([handout 03](03-dinh-dang-glossary.md)) |
| Lineage | 30% | Tối đa 6 bước. Đánh dấu bước nào làm đổi con số, và ai cần được báo khi bước đó đổi |
| Owner và cam kết | 25% | Owner là một chức danh nghiệp vụ, có steward; một điều khoản kiểm tra được: đơn vị, ngưỡng là con số, hoặc số ngày báo trước ([handout 06](06-data-contract.md)) |
| Liên hệ ca học | 20% | Một chi tiết cụ thể từ ca PHE, Citigroup hoặc Target Canada, và vì sao giống hoặc khác |

Tiêu chí đầy đủ ở [RUBRIC](../../RUBRIC.md#bài-viết-cá-nhân-lms--trước-buổi-ngày-4).

### Tự soát trước khi nộp

- Owner là phòng ban, "IT" hay "Data Engineering", hoặc định nghĩa không có khoảng thời gian: bị trừ ngay.
- Lineage không quá 6 bước; điều khoản cam kết có con số.
- Không có dữ liệu cá nhân hay thông tin mật nơi làm việc: đổi tên hệ thống, làm tròn số nếu cần.
- Học viên cần hỗ trợ tiếp cận báo giảng viên để được sắp xếp.
