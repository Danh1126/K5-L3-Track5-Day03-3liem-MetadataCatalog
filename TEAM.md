# TEAM · Track 5 · Day 03

- **Tên nhóm** 3liem
- **Lớp** L3 - Track 5

## Thành viên và mảng trong Lab 3

Điền một dòng cho mỗi thành viên. Lab chia hai mảng: **nghiệp vụ** (thuật ngữ, catalog, golden record, hợp đồng) và **kỹ thuật** (chạy pipeline, lineage tự động, tìm lỗi). Một người làm quan sát viên giữ phiếu chấm.

| STT | Tên GitHub | Họ và tên (bản riêng) | MSSV (bản riêng) | Mảng trong lab | Phần việc phụ trách |
|---:|---|---|---|---|---|
| 1 | mynameduyjob | Phạm Duy Đức | 2A202603611 | Nghiệp vụ A · quan sát viên giữ phiếu chấm | `capstone/thuat-ngu.md` (2 thuật ngữ cuối buổi, ≥10 trước Ngày 4); `capstone/catalog/hop-dong-chuyen-di.md`; `capstone/catalog/golden-record-tai-xe.md` (trước Ngày 4) |
| 2 | Danh1126 | Nguyễn Duy Anh | 2A202603796 | Nghiệp vụ B | `capstone/catalog/README.md` (catalog 11 bộ dữ liệu); `capstone/catalog/lineage-doanh-thu-theo-kenh.md` (lineage vẽ tay); `capstone/van-hanh/charter-v0.md` và `muc-truong-thanh.md` (trước Ngày 4) |
| 3 | ninhtrinhdev | Trịnh Ngọc Ninh | 2A202603996 | Kỹ thuật | chạy pipeline, `lineage.py --tac-dong` và `--ghi`; tìm kênh giảm ~18%; `ngay-03/lab-catalog.md` (bốn câu hỏi kỹ thuật); mục "So với lineage vẽ tay" (cùng người 2); chạy `python3 -m labkit` trước khi đẩy |

## Vai trong ba ca

Vai đổi sau mỗi ca: **dẫn** (giữ nhịp, giữ câu hỏi), **ghi** (điền file kiểm tra nhanh), **trình bày** (nói thay nhóm), **phản biện** (tìm chỗ yếu trong lập luận).

| Ca | Dẫn | Ghi | Trình bày | Phản biện |
|---|---|---|---|---|
| Ca 1 · PHE | Duy Anh | Duy Đức | Duy Anh | Ngọc Ninh |
| Ca 2 · Citigroup | | | | |
| Ca 3 · Target Canada | | | | |

## INDIVIDUAL

Mỗi bạn sao chép mục dưới đây và ghi một việc cụ thể mình đã làm cùng một điều mình học được. Bài viết cá nhân nộp riêng trên LMS.

### @ten-github

- **Phần tôi đã đóng góp**
- **Điều tôi học được**

Fork của bài lab hiển thị công khai. Dùng tên GitHub và để trống hai cột họ tên, MSSV trong bản đẩy lên fork. Nếu lớp cần các thông tin này, điền vào bản riêng và gửi qua kênh do giảng viên chỉ định.


### @Danh1126
- Lập danh mục 11 bộ dữ liệu của CaseCo với đầy đủ chức danh Owner – Steward – Custodian, phân loại dữ liệu cá nhân và các cột trọng yếu; đồng thời vẽ sơ đồ lineage dòng chảy doanh thu theo kênh và soạn khung quản trị Glossary & Catalog trong capstone/van-hanh/charter-v0.md.
- Công cụ quét lineage tự động từ SQL chỉ thấy các bước biến đổi trong CSDL mà bỏ bước ghi dữ liệu từ app, nên bắt buộc phải kết hợp lineage nghiệp vụ vẽ tay, và tách Owner làm chức danh nghiệp vụ




### @mynameduyjob
- **Phần tôi đã đóng góp**: Hoàn thiện ba tài liệu: thuat-ngu.md (10 thuật ngữ, tách "chuyến hoàn thành" thành ba nghĩa), hop-dong-chuyen-di.md (đơn vị tiền, ngưỡng là con số), golden-record-tai-xe.md
- **Điều tôi học được**: 
1. Một con số có thể đúng và vẫn sai về nghĩa. Ba khối cùng gọi "chuyến hoàn thành" nhưng đếm ba thứ khác nhau (chuyến, thanh toán, lượt đặt). Cách xử lý là tách tên, không chọn một nghĩa rồi bỏ hai nghĩa kia.
2. Owner là người chịu trách nhiệm nghiệp vụ, không phải người giữ dữ liệu. Data Engineering là custodian: họ vận hành pipeline nhưng không quyết định ý nghĩa của dữ liệu.

### @ninhtrinhdev
- **Phần tôi đã đóng góp**: Mảng kỹ thuật. Chạy pipeline, `lineage.py --tac-dong thanh_toan` và `--ghi`. Tìm hai kênh giảm khoảng 18% (doanh_nghiep tuần 16/11 giảm 18,4%; doi_tac tuần 23/11 giảm 18,9%) và phân biệt bằng số chuyến và doanh thu mỗi chuyến. Truy ra lỗi của doi_tac: 67 dòng `don_vi = nghin_VND` trong bảng thanh_toan tuần 23/11, lọt qua bước 02 và bị bước 03 cộng lẫn với VND. Điền bốn câu kỹ thuật trong `ngay-03/lab-catalog.md`.
- **Điều tôi học được**:
1. Phân biệt biến động kinh doanh và lỗi dữ liệu. Doanh thu giảm không đồng nghĩa số chuyến giảm. Phải phân tích cả số chuyến và doanh thu trung bình mỗi chuyến.
2. Kiểm tra chất lượng dữ liệu trước khi tổng hợp. Hai giá trị 135 VND và 135 nghin_VND không có cùng ý nghĩa. Nếu cộng trực tiếp sẽ tạo ra doanh thu sai.
3. Truy nguyên lỗi theo pipeline. Không chỉ phát hiện dữ liệu bất thường mà phải xác định lỗi xuất hiện ở đâu: staging (02) hay bước tổng hợp (03).
4. Phân biệt thời điểm ghi nhận dữ liệu. thanh_toan_luc và ket_thuc_luc là hai mốc thời gian khác nhau. Không thể so sánh trực tiếp kết quả nếu chưa thống nhất cách chia kỳ.

Bài học quan trọng nhất: một dashboard có thể tính toán đúng theo SQL nhưng vẫn đưa ra kết quả sai về mặt nghiệp vụ nếu dữ liệu đầu vào không được chuẩn hóa. Cần thận trọng: không nên khẳng định lỗi là nguyên nhân duy nhất nếu chưa kiểm tra toàn bộ dữ liệu và định lượng ảnh hưởng của 67 dòng bất thường.
