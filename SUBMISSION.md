# Nộp bài · Track 5 · Day 03

## Bài nhóm

Mỗi nhóm làm bài trên **một fork chung** của [repo đề bài](https://github.com/VinUni-AI20k/K5-L3-Track5-Day03-MetadataCatalog) và nộp **link fork** trên LMS. Không mở pull request vào repo đề bài: repo đó là của chương trình. Bài được chấm là nhánh `main` của fork tại commit cuối cùng trước **23:59 cùng ngày, giờ Việt Nam (UTC+7)**.

1. Một người trong nhóm bấm **Fork** trên GitHub rồi thêm các thành viên còn lại làm collaborator của fork (Settings → Collaborators). Đặt tên fork theo mẫu `K5-L3-Track5-DAY03-TenNhom-MetadataCatalog`, ví dụ `K5-L3-Track5-DAY03-NhomSaoMai-MetadataCatalog`. Tên nhóm viết liền, không dấu, không khoảng trắng. [Quy ước chung về repo và bài nộp](https://docs.google.com/document/d/1B8_fm3z2rF3puF3ehDucY5ZThoDqWEu2QV7tPaaq13g/edit).
2. Clone **fork của nhóm** về máy. Mở `docs/lab/lab-ngay-3.html` bằng trình duyệt. Trang cho tải `bang-diem-uu-tien.csv`, `catalog.yaml`, `glossary.csv`, `do-phu.sql` và `lab-catalog.md`; lưu đè vào thư mục `ngay-03/`. Điền tiếp mục "Glossary & catalog" trong charter và dòng metadata trong bảng mức trưởng thành.
3. Điền [mẫu phân công](TEAM.md), chỉ dùng tên GitHub.
4. Cài thư viện (một lần) và chạy lệnh tự kiểm ở gốc repo. Khi thấy `Sẵn sàng nộp`, commit và đẩy lên nhánh `main` của fork. Mở fork trên GitHub, kiểm tra đủ bảy tệp và đúng nội dung mới nhất.

| Tệp | Nội dung |
|---|---|
| `ngay-03/bang-diem-uu-tien.csv` | Điểm 4 thành phần và tổng cho đủ 30 bảng, xếp hạng (20 dòng đầu là top 20) |
| `ngay-03/catalog.yaml` | 20 mục catalog: mô tả, owner, steward, nhãn, thuật ngữ, nguồn, trạng thái |
| `ngay-03/glossary.csv` | ≥15 thuật ngữ còn hiệu lực, có công thức, owner, steward, cột liên kết |
| `ngay-03/do-phu.sql` | SQL KPI độ phủ, trên 30 bảng và trên top 20 |
| `ngay-03/lab-catalog.md` | Ngưỡng, ba bảng cần bàn, baseline, peer review, phần mở rộng |
| `capstone/van-hanh/charter-v0.md` | Mục "Glossary & catalog" điền đủ |
| `capstone/van-hanh/muc-truong-thanh.md` | 6 chiều, dòng Metadata và glossary cập nhật theo bằng chứng hôm nay |

```bash
pip install -r requirements.txt
```

```bash
python -c "import labkit as L; raise SystemExit(0 if L.check_submission('.') else 1)"
```

Lệnh tự kiểm chạy thử `do-phu.sql` bằng DuckDB nên cần cài thư viện trước. Kết quả tự kiểm phản ánh hình thức bài. Giảng viên chấm nội dung theo [Rubric](RUBRIC.md). Dòng `[LƯU Ý]` không chặn nộp nhưng nên đọc; dòng `[LỖI]` hay `[THIẾU]` phải sửa.

Mỗi thành viên tự gửi **cùng link fork của nhóm** (dạng `https://github.com/<tên-github>/K5-L3-Track5-DAY03-TenNhom-MetadataCatalog`) từ tài khoản LMS của mình ở mục nộp bài do giảng viên hoặc Key Coach thông báo. Giữ fork ở chế độ mặc định (riêng tư); giảng viên và coach của chương trình đọc được fork vì fork của repo riêng tư thừa hưởng quyền của repo gốc. Commit đẩy sau hạn không được tính, trừ khi giảng viên cho phép. [Quy ước nộp bài nhóm](https://docs.google.com/document/d/1B8_fm3z2rF3puF3ehDucY5ZThoDqWEu2QV7tPaaq13g/edit).

## Bài cá nhân

- **Phiếu ra lớp:** trả lời hai câu trên LMS trong 5 phút cuối phần lý thuyết. [Tiêu chí chấm](RUBRIC.md#phiếu-ra-lớp-cá-nhân--5-phút--trên-lms).
- **Reflection Ngày 3:** tự viết tối đa 300 chữ, nộp LMS trước 23:59 cùng ngày. Đề ở [handout 08](docs/handouts/08-exit-ticket-va-reflection.md#reflection-cá-nhân).
