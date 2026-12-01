# Nộp bài · Track 5 · Day 03

## Bài nhóm

Mỗi nhóm làm bài trên **một fork chung** của [repo đề bài](https://github.com/VinUni-AI20k/K5-L3-Track5-Day03-MetadataCatalog) và nộp **link fork** trên LMS. Không mở pull request vào repo đề bài: repo đó là của chương trình. Bài được chấm là nhánh `main` của fork tại commit cuối cùng trước mỗi mốc.

Các mốc dưới đây theo lịch lớp, giờ Việt Nam (UTC+7).

| Mốc | Nộp gì | Chấm |
|---|---|---|
| **Cuối buổi** | Sáu file của Lab 3 (bảng dưới) và ba file kiểm tra nhanh | 100 điểm theo [phiếu chấm Lab 3](RUBRIC.md#lab-3--catalog-và-lineage-cho-caseco-nhóm--100-điểm). Dưới 60 điểm thì sửa trên fork trước buổi sau |
| **Trước buổi Ngày 4** | Catalog đủ 11 dòng, ít nhất 10 thuật ngữ, `lineage-tu-dong.md` và một khác biệt so với bản vẽ tay. Hoàn thiện mục Glossary & catalog trong charter và cập nhật dòng Metadata trong bảng trưởng thành | [Kiểm tra tự động](RUBRIC.md#bài-nhóm-trước-buổi-ngày-4-kiểm-tra-tự-động) |

1. Một người trong nhóm bấm **Fork** trên GitHub rồi thêm các thành viên còn lại làm collaborator của fork (Settings → Collaborators). Đặt tên fork theo mẫu `K5-L3-Track5-DAY03-TenNhom-MetadataCatalog`, ví dụ `K5-L3-Track5-DAY03-NhomSaoMai-MetadataCatalog`. Tên nhóm viết liền, không dấu, không khoảng trắng. [Quy ước chung về repo và bài nộp](https://docs.google.com/document/d/1B8_fm3z2rF3puF3ehDucY5ZThoDqWEu2QV7tPaaq13g/edit).
2. Clone **fork của nhóm** về máy và chạy `python3 check_setup.py` (chỉ cần Python 3.9 trở lên, không cài thư viện).
3. Mảng nghiệp vụ mở `docs/lab/lab-ngay-3.html` bằng trình duyệt, điền và tải sáu tệp Markdown. Lưu vào đúng đường dẫn trong bảng, sau đó bổ sung những ô trang lab chưa xuất được. Mảng kỹ thuật chạy `python3 scripts/chay_pipeline.py` và `python3 scripts/lineage.py --ghi`.
4. Điền [mẫu phân công](TEAM.md), chỉ dùng tên GitHub.
5. Làm theo [checklist đúng mốc](#kiểm-tra-trước-khi-nộp). Commit và đẩy lên nhánh `main` của fork, rồi mở fork trên GitHub để kiểm tra đủ tệp và đúng nội dung mới nhất.

| File | Nội dung |
|---|---|
| `capstone/thuat-ngu.md` | Cuối buổi: 2 thuật ngữ. Trước Ngày 4: ít nhất 10. Mỗi thuật ngữ có sự kiện, khoảng thời gian, hệ thống nguồn, steward, người duyệt |
| `capstone/catalog/README.md` | Catalog 11 bộ dữ liệu: owner (chức danh nghiệp vụ), steward, custodian, dữ liệu cá nhân Có/Không, CDE |
| `capstone/catalog/lineage-doanh-thu-theo-kenh.md` | Lineage vẽ tay, bước làm đổi số, ai cần được báo; mục cuối so với lineage tự động |
| `capstone/catalog/golden-record-tai-xe.md` | Nguồn sự thật và quy tắc chọn giá trị cho tài xế ở ba hệ thống |
| `capstone/catalog/hop-dong-chuyen-di.md` | Hợp đồng dữ liệu `chuyen_di`: đơn vị, ngưỡng là con số, số ngày báo trước |
| `ngay-03/lab-catalog.md` | Phân công, bốn câu hỏi kỹ thuật, phiếu chấm của quan sát viên |
| `capstone/catalog/lineage-tu-dong.md` | Sinh bằng `python3 scripts/lineage.py --ghi`, không sửa tay (trừ mục "So với lineage vẽ tay") |
| `capstone/van-hanh/charter-v0.md` | Mục "Glossary & catalog" điền đủ |
| `capstone/van-hanh/muc-truong-thanh.md` | Dòng Metadata cập nhật theo bằng chứng hôm nay |
| `ngay-03/ca-1-thuat-ngu.md`, `ca-2-lineage.md`, `ca-3-du-lieu-chu.md` | Kiểm tra nhanh sau mỗi ca. Không chấm, lệnh tự kiểm không bắt buộc |

## Kiểm tra trước khi nộp

**Cuối buổi**

- Kiểm đủ sáu tệp Lab 3 và ba bài kiểm tra nhanh. Glossary có ít nhất hai thuật ngữ.
- Mở lại catalog vừa xuất và bổ sung mô tả của ba bảng `tai_xe_*`. Kiểm tra owner, steward, custodian, cột dữ liệu cá nhân và cột CDE.
- Trong bản lineage vẽ tay, điền phép biến đổi cho từng bước và ghi ai cần được báo. Nếu một ô không áp dụng cho bước đó, ghi rõ “Không áp dụng”. Viết kết quả kỹ thuật thành ít nhất một gạch đầu dòng bắt đầu bằng `- `.
- Chạy tự kiểm từ gốc repo. Checker hiện kiểm cả charter và bảng trưởng thành ở mốc này. Báo Lab Coach nếu các tệp đến hạn đã đủ mà lệnh vẫn báo thiếu phần của mốc sau.

**Trước buổi Ngày 4**

- Tự đếm ít nhất **10 thuật ngữ** và kiểm đủ **11 dòng catalog**. Checker hiện có thể in `Sẵn sàng nộp` kèm cảnh báo nếu mới có 2–9 thuật ngữ.
- Chạy lại lineage tự động. Ghi ít nhất một khác biệt với bản vẽ tay và lý do. Kiểm lại mục Glossary & catalog của charter và bằng chứng cho dòng Metadata trong bảng trưởng thành.

```bash
python3 -m labkit
```

Trên Windows, bật UTF-8 theo [phần chuẩn bị](README.md#trước-buổi-học), rồi dùng `py -m labkit` hoặc `python -m labkit`. Lệnh tự kiểm giúp phát hiện lỗi hình thức. Giảng viên chấm nội dung theo [rubric](RUBRIC.md).

Mỗi thành viên tự gửi **cùng link fork của nhóm** (dạng `https://github.com/<tên-github>/K5-L3-Track5-DAY03-TenNhom-MetadataCatalog`) từ tài khoản LMS của mình ở mục nộp bài do giảng viên hoặc Key Coach thông báo. Repo đề bài là công khai và fork của nhóm cũng hiển thị công khai. Dùng tên GitHub trong `TEAM.md` và chỉ đẩy nội dung của tình huống giả lập. Nếu lớp yêu cầu bài nộp riêng tư, hỏi Key Coach về cách nộp trước khi đưa bài lên GitHub. [Quyền hiển thị của fork](https://docs.github.com/en/pull-requests/reference/forks#visibility-of-forks). Commit đẩy sau mốc không được tính cho mốc đó, trừ khi giảng viên cho phép. [Quy ước nộp bài nhóm](https://docs.google.com/document/d/1B8_fm3z2rF3puF3ehDucY5ZThoDqWEu2QV7tPaaq13g/edit).

## Bài cá nhân

- **Phiếu ra lớp:** hai câu trên giấy, 5 phút cuối buổi, nộp tại lớp. [Tiêu chí chấm](RUBRIC.md#phiếu-ra-lớp-cá-nhân--trên-giấy--có-chấm).
- **Bài viết cá nhân:** tối đa 500 chữ và một hình lineage, nộp trên LMS trước buổi Ngày 4. Đề và tiêu chí: [RUBRIC](RUBRIC.md#bài-viết-cá-nhân-lms--trước-buổi-ngày-4), [handout 09](docs/handouts/09-bai-ve-nha-truoc-ngay-4.md).
