# Handout 08 · Phiếu ra lớp, mức trưởng thành và reflection

## Phiếu ra lớp (5 phút cuối lý thuyết, trên LMS)

Trả lời ngắn, mỗi câu 2–4 dòng. Tiêu chí ở [RUBRIC](../../RUBRIC.md#phiếu-ra-lớp-cá-nhân--5-phút--trên-lms).

1. Golden record là gì? Cho một ví dụ ở CaseCo.
2. Một data contract tối thiểu gồm những phần nào?

## Cập nhật mức trưởng thành: dòng "Metadata và glossary"

Trong `capstone/van-hanh/muc-truong-thanh.md`, chấm lại dòng này theo bằng chứng **có trong repo hôm nay**. Mọi điểm từ 2 trở lên phải có đường dẫn file.

| Điểm | Mô tả | Bằng chứng tối thiểu |
|---:|---|---|
| 1 | Không có catalog hay glossary; ai cần thì hỏi người quen | Không cần |
| 2 | Có danh sách bảng, nhưng owner, mô tả, nhãn rời rạc; thuật ngữ mâu thuẫn chưa ai xử lý | `data/catalog_hien_trang.csv` cùng baseline độ phủ |
| 3 | Bảng quan trọng (theo điểm ưu tiên có lý do) có owner nghiệp vụ, mô tả, nhãn; glossary có định nghĩa và owner; đã đo baseline | `ngay-03/bang-diem-uu-tien.csv`, `catalog.yaml`, `glossary.csv`, `do-phu.sql` |
| 4 | Thêm luồng duyệt chạy được (đề xuất → duyệt → hiệu lực), định nghĩa qua peer review, có chỉ số chất lượng đi kèm độ phủ, có nhịp rà lại | Như trên cùng `lab-catalog.md` (peer review) và charter có luồng duyệt, nhịp rà |
| 5 | Catalog được dùng và đo việc dùng; contract tự kiểm cho bảng certified; agent đọc catalog và chỉ dùng bảng certified | Số liệu sử dụng, contract chạy tự động. **Không đạt được trong một ngày lab** |

Sau lab, hầu hết nhóm ở mức 3. Ghi 4 chỉ khi charter thật sự có luồng duyệt và nhịp rà lại, và peer review đã sửa ít nhất một định nghĩa.

## Reflection cá nhân

**Làm một mình · tối đa 300 chữ · nộp LMS mục "Reflection Ngày 3" trước 23:59 cùng ngày.** Chấm 100 điểm theo [RUBRIC](../../RUBRIC.md#reflection-cá-nhân-100-điểm). Khung viết *What? So what? Now what?* (Borton 1970; Rolfe, Freshwater & Jasper 2001).

**(1) Diễn biến · What? (20 điểm).** Nhóm đã tranh luận về quyết định nào: owner của một bảng, nhãn, bảng doanh thu chuẩn, hay một định nghĩa? Lập luận nào thắng, dựa trên con số hay dữ liệu nào?

**(2) Peer review · So what? (25 điểm).** Chọn một định nghĩa của nhóm mà cặp kia viết SQL ra kết quả khác (hoặc suýt khác). Chữ nào trong định nghĩa gây hiểu hai cách? Nhóm đã sửa thành gì?

**(3) Áp dụng · Now what?**
- **(3a) Một thuật ngữ thật (25 điểm).** Chọn một thuật ngữ ở nơi bạn làm hoặc học (nếu chưa có, dùng CaseCo) đang được hiểu hai cách. Viết: định nghĩa một câu, công thức, owner (**một chức danh**), một ca biên.
- **(3b) Một chỉ số chất lượng metadata (20 điểm).** Đề xuất một chỉ số đi kèm "% bảng có mô tả" để chặn việc làm đẹp số liệu. Đo gì, ai đo, bao lâu một lần?

**(4) Bỏ phiếu lại (10 điểm).** Đầu buổi bạn bỏ phiếu cho câu *"Có data catalog rồi thì không cần glossary."* Giờ bạn giữ hay đổi? Dẫn một chi tiết từ lab, ca [Mars Climate Orbiter](../ho-so-ca/mars-climate-orbiter.md) hoặc [Equifax](../ho-so-ca/equifax-danh-muc-tai-san.md).

### Lưu ý

- Owner ở (3a) là hai người, một phòng ban chung chung hay "đội data" thì phần owner được 0 điểm.
- Không đưa thông tin mật của nơi làm việc hay dữ liệu cá nhân của bất kỳ ai vào bài. Thay số thật bằng số minh họa.
- Học viên cần hỗ trợ tiếp cận báo giảng viên trên lớp để được sắp xếp.
