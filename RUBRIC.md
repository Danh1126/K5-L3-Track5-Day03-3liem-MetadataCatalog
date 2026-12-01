# Rubric · Track 5 · Ngày 3

Bốn phần được chấm: **Lab 3 theo nhóm (100 điểm)**, **phiếu ra lớp cá nhân (trên giấy)**, **bài nhóm trước Ngày 4 (kiểm tra tự động)** và **bài viết cá nhân trước Ngày 4**. Ba file kiểm tra nhanh `ngay-03/ca-*.md` không chấm điểm. Phần tự chấm trên [trang lab](docs/lab/lab-ngay-3.html) để nhóm tự kiểm; điểm chính thức theo trang này.

## Ba lỗi bị trừ ở mọi bài

1. **Owner là Data Engineering, một phòng ban hay "IT".** Owner là một chức danh nghiệp vụ chịu trách nhiệm về ý nghĩa và cách dùng con số.
2. **Định nghĩa không có khoảng thời gian.** "Chuyến hoàn thành" phải nói tính theo mốc nào (lúc đặt, lúc trả khách, lúc thanh toán) và trong khoảng nào.
3. **Ngưỡng chất lượng trong hợp đồng không phải con số.** "Đảm bảo đầy đủ", "kịp thời" không kiểm tra được.

## Lab 3 · Catalog và lineage cho CaseCo (nhóm · 100 điểm)

5 tiêu chí, mỗi tiêu chí 20 điểm, chấm một trong ba mức 0, 10 hoặc 20. Chấm trên sáu file của Lab 3 trên nhánh `main` của fork nhóm. **Dưới 60 điểm:** nhóm sửa trên fork trước buổi sau.

| Tiêu chí (20 điểm) | 20 điểm | 10 điểm | 0 điểm |
|---|---|---|---|
| Thuật ngữ đủ ba thành phần | Cả hai thuật ngữ ("Chuyến hoàn thành", "Doanh thu theo kênh") có sự kiện, khoảng thời gian và hệ thống nguồn | Một thuật ngữ đủ, hoặc cả hai thiếu một thành phần | Định nghĩa chung chung, không có thành phần nào kiểm được |
| Người duyệt đúng tầng | Thuật ngữ dùng chung nhiều khối do **một chức danh** ở đúng tầng ký, không ghi "hội đồng" | Có người duyệt nhưng sai tầng (quá thấp so với phạm vi dùng) | Không có người duyệt, hoặc ghi "hội đồng", "ban lãnh đạo" |
| Catalog có owner nghiệp vụ | Ít nhất 8 dòng có owner là chức danh nghiệp vụ; owner, steward, custodian tách đúng | 5–7 dòng đúng | Dưới 5 dòng, hoặc owner phần lớn là Data Engineering / IT |
| Lineage và lỗi | Có đủ các cạnh thật, không có cạnh sai; chỉ ra mức giảm nào là lỗi dữ liệu, mức nào là dao động thật, kèm bằng chứng truy được | Lineage gần đủ hoặc có một cạnh sai; nói được có lỗi nhưng bằng chứng chưa đủ | Không có lineage, hoặc coi cả hai mức giảm là cùng một loại |
| Hợp đồng kiểm tra được | Có đơn vị tiền, ngưỡng chất lượng là con số, số ngày báo trước khi đổi cấu trúc | Có hai trong ba | Có một hoặc không có |

Quan sát viên ghi điểm vào mục "Phiếu chấm của quan sát viên" trong `ngay-03/lab-catalog.md`; giảng viên rà lại khi chấm.

> [!NOTE]
> `python3 -m labkit` (cuối buổi) và `python3 -m labkit --ngay-4` (trước Ngày 4) chỉ soát hình thức: đủ file, không còn chỗ trống, owner không phải custodian, cột dữ liệu cá nhân ghi Có hoặc Không, lineage dùng tên bộ dữ liệu có thật. Giảng viên đánh giá owner, định nghĩa và bằng chứng theo bảng trên. Xem [checklist nộp bài](SUBMISSION.md#kiểm-tra-trước-khi-nộp) của từng mốc.

## Phiếu ra lớp (cá nhân · trên giấy · có chấm)

Hai câu, 5 phút cuối buổi, nộp giấy tại lớp, không nộp qua repo. Mỗi câu 0/1/2.

> 1. Cơ quan quản lý hỏi con số doanh thu tháng trước của CaseCo từ đâu ra. Hai tài liệu nào trả lời được?
> 2. "Chuyến hoàn thành là chuyến khách hài lòng." Định nghĩa này thiếu gì?

| Điểm | Mỗi câu |
|---|---|
| 2 | Trả lời đúng và nói được vì sao, dùng thuật ngữ của buổi học |
| 1 | Đúng một phần, hoặc đúng nhưng không giải thích |
| 0 | Sai hoặc bỏ trống |

## Bài nhóm trước buổi Ngày 4 (kiểm tra tự động)

Đẩy tiếp lên nhánh `main` của cùng fork trước buổi Ngày 4.

| Việc | Kiểm tra |
|---|---|
| `capstone/catalog/README.md` đủ 11 dòng | Owner là chức danh nghiệp vụ; cột dữ liệu cá nhân ghi Có hoặc Không |
| `capstone/thuat-ngu.md` ít nhất 10 thuật ngữ | Tự đếm số dòng thuật ngữ. Mỗi thuật ngữ có sự kiện, khoảng thời gian, hệ thống nguồn, steward và người duyệt |
| Chạy `python3 scripts/lineage.py --ghi` và ghi ít nhất một điểm khác giữa lineage tự động và lineage vẽ tay | Ghi ở mục cuối của `lineage-doanh-thu-theo-kenh.md` hoặc mục "So với lineage vẽ tay" của `lineage-tu-dong.md`; công cụ cảnh báo bộ dữ liệu có trong lineage mà chưa có trong catalog |

## Bài viết cá nhân (LMS · trước buổi Ngày 4)

Chọn **một con số quan trọng ở nơi bạn làm** (hoặc ở CaseCo nếu chưa đi làm). Tối đa 500 chữ, kèm một hình lineage. Làm một mình.

| Phần | Trọng số | Đạt đủ |
|---|---|---|
| Định nghĩa | 25% | Có sự kiện, khoảng thời gian, hệ thống nguồn và cái gì **không** tính |
| Lineage | 30% | Tối đa 6 bước, đánh dấu bước nào làm đổi con số và ai cần được báo khi bước đó đổi |
| Owner và cam kết | 25% | Owner là một chức danh nghiệp vụ, có steward; một điều khoản cam kết kiểm tra được (đơn vị, ngưỡng là con số, hoặc số ngày báo trước) |
| Liên hệ ca học | 20% | Dẫn ít nhất một chi tiết cụ thể từ ca PHE, Citigroup hoặc Target Canada và nói vì sao giống hoặc khác |

Trước khi nộp, tự soát: đủ bốn phần; lineage ≤ 6 bước; owner không phải phòng ban hay "IT"; điều khoản có con số; tối đa 500 chữ; hình lineage đính kèm trên LMS; **không có dữ liệu cá nhân hay thông tin mật nơi làm việc** (đổi tên hệ thống, làm tròn số nếu cần).
