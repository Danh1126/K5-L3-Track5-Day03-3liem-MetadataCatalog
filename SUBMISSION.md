# Nộp bài · Track 5 · Day 03

## Bài nhóm

Mỗi nhóm làm bài trên **một fork chung** của [repo đề bài](https://github.com/VinUni-AI20k/K5-L3-Track5-Day03-MetadataCatalog) và nộp **link fork** trên LMS. Không mở pull request vào repo đề bài: repo đó là của chương trình. Bài được chấm là nhánh `main` của fork tại commit cuối cùng trước mỗi mốc.

| Mốc | Nộp gì | Chấm |
|---|---|---|
| **Cuối buổi** | Sáu file của Lab 3 (bảng dưới) và ba file kiểm tra nhanh | 100 điểm theo [phiếu chấm Lab 3](RUBRIC.md#lab-3--catalog-và-lineage-cho-caseco-nhóm--10-điểm); dưới 6 thì sửa trên fork trước buổi sau |
| **Trước buổi Ngày 4** | Catalog đủ 11 dòng, ít nhất 10 thuật ngữ, `lineage-tu-dong.md` và một khác biệt so với bản vẽ tay | [Kiểm tra tự động](RUBRIC.md#bài-nhóm-trước-buổi-ngày-4-kiểm-tra-tự-động) |

1. Một người trong nhóm bấm **Fork** trên GitHub rồi thêm các thành viên còn lại làm collaborator của fork (Settings → Collaborators). Đặt tên fork theo mẫu `K5-L3-Track5-DAY03-TenNhom-MetadataCatalog`, ví dụ `K5-L3-Track5-DAY03-NhomSaoMai-MetadataCatalog`. Tên nhóm viết liền, không dấu, không khoảng trắng. [Quy ước chung về repo và bài nộp](https://docs.google.com/document/d/1B8_fm3z2rF3puF3ehDucY5ZThoDqWEu2QV7tPaaq13g/edit).
2. Clone **fork của nhóm** về máy và chạy `python3 check_setup.py` (chỉ cần Python 3.9 trở lên, không cài thư viện).
3. Mảng nghiệp vụ mở `docs/lab/lab-ngay-3.html` bằng trình duyệt, điền và bấm xuất; lưu đè các file Markdown vào đúng chỗ trong repo. Mảng kỹ thuật chạy `python3 scripts/chay_pipeline.py` và `python3 scripts/lineage.py --ghi`.
4. Điền [mẫu phân công](TEAM.md), chỉ dùng tên GitHub.
5. Chạy lệnh tự kiểm ở gốc repo. Khi thấy `Sẵn sàng nộp`, commit và đẩy lên nhánh `main` của fork. Mở fork trên GitHub, kiểm tra đủ file và đúng nội dung mới nhất.

```bash
python3 -m labkit
```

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

Kết quả tự kiểm phản ánh hình thức bài. Giảng viên chấm nội dung theo [Rubric](RUBRIC.md). Dòng `[LƯU Ý]` không chặn nộp nhưng nên đọc; dòng `[LỖI]` hay `[THIẾU]` phải sửa.

Mỗi thành viên tự gửi **cùng link fork của nhóm** (dạng `https://github.com/<tên-github>/K5-L3-Track5-DAY03-TenNhom-MetadataCatalog`) từ tài khoản LMS của mình ở mục nộp bài do giảng viên hoặc Key Coach thông báo. Giữ fork ở chế độ mặc định (riêng tư); giảng viên và coach của chương trình đọc được fork vì fork của repo riêng tư thừa hưởng quyền của repo gốc. Commit đẩy sau mốc không được tính cho mốc đó, trừ khi giảng viên cho phép. [Quy ước nộp bài nhóm](https://docs.google.com/document/d/1B8_fm3z2rF3puF3ehDucY5ZThoDqWEu2QV7tPaaq13g/edit).

## Bài cá nhân

- **Phiếu ra lớp:** hai câu trên giấy, 5 phút cuối buổi, nộp tại lớp. [Tiêu chí chấm](RUBRIC.md#phiếu-ra-lớp-cá-nhân--trên-giấy--có-chấm).
- **Bài viết cá nhân:** tối đa 500 chữ và một hình lineage, nộp trên LMS trước buổi Ngày 4. Đề và tiêu chí: [RUBRIC](RUBRIC.md#bài-viết-cá-nhân-lms--trước-buổi-ngày-4), [handout 09](docs/handouts/09-bai-ve-nha-truoc-ngay-4.md).
