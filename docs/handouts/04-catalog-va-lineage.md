# Handout 04 · Catalog và lineage

> Dùng ở phần Catalog, lineage của Lab 3 (phút 15–30). File của nhóm: `capstone/catalog/README.md`, `lineage-doanh-thu-theo-kenh.md`, `lineage-tu-dong.md`.

## 1. Một dòng catalog trả lời câu hỏi gì

| Câu hỏi của người dùng | Cột trong `capstone/catalog/README.md` |
| --- | --- |
| Bộ dữ liệu này chứa gì? | Mô tả |
| Hỏi ai khi có thắc mắc về ý nghĩa? | Owner (chức danh nghiệp vụ), Steward |
| Hỏi ai khi bảng không chạy? | Custodian (Data Engineering, IT) |
| Có dữ liệu cá nhân không? | Dữ liệu cá nhân: **Có** hoặc **Không** |
| Cột nào sai thì hậu quả lớn? | CDE (phần tử dữ liệu trọng yếu) |
| Nó từ đâu ra? | Nguồn tạo ra |

Catalog có 11 dòng: 8 bộ dữ liệu trên đường đi của doanh thu và 3 bảng tài xế. Lỗi hay gặp: ghi owner là người tạo bảng hoặc người dùng bảng nhiều nhất. Owner là người chịu trách nhiệm về **ý nghĩa** của dữ liệu.

Mô tả do AI soạn mà chưa ai duyệt: mở đầu bằng `[AI, chưa duyệt]` (xem [handout 07](07-quy-tac-mo-ta-ai.md)).

## 2. Lineage: vẽ tay trước, máy sau

Lineage là đường đi của dữ liệu: bộ dữ liệu nào sinh ra bộ dữ liệu nào. Nhóm làm hai bản:

1. **Vẽ tay** (`lineage-doanh-thu-theo-kenh.md`): mảng nghiệp vụ chọn các cạnh có thật, từ nguồn tới `phan_bo_ngan_sach`, rồi đánh dấu **bước có thể làm con số đổi** và **bước đó làm gì với con số**.
2. **Tự động** (`lineage-tu-dong.md`): mảng kỹ thuật chạy `python3 scripts/lineage.py --ghi`. Công cụ đọc `du-lieu/sql/0*.sql` và suy ra các cạnh.

Rồi **so hai bản** và ghi ít nhất một khác biệt, kèm lý do. Công cụ chỉ thấy những gì nằm trong SQL. Bước nào chạy ngoài SQL thì công cụ không thấy; bước nào nhóm vẽ theo trí nhớ thì có thể sai. Ở Ca 2, Citigroup có hàng nghìn báo cáo và công cụ đắt tiền, vẫn bị phạt vì không theo dõi được một lỗi dữ liệu chạm tới báo cáo nào.

## 3. Phân tích tác động

Câu hỏi: nếu một bộ dữ liệu đổi (đổi đơn vị, đổi schema, đổi cách lọc), những bộ dữ liệu nào phía sau bị ảnh hưởng, và **ai phải được báo trước khi thay đổi có hiệu lực**?

```bash
python3 scripts/lineage.py --tac-dong thanh_toan
```

Danh sách công cụ in ra chỉ là bảng. Người cần được báo là owner và bên dùng của các bảng đó: tra trong catalog.

## 4. Tìm lỗi: lỗi dữ liệu hay dao động thật?

Dashboard có hơn một tuần giảm mạnh. Một mức giảm có thể là thật (khách đi ít hơn) hoặc là lỗi (con số bị tính sai). Để phân biệt, đừng nhìn tổng: tách theo kênh, theo đối tác, theo đơn vị; so số chuyến với doanh thu. Bằng chứng nộp kèm là **một câu truy vấn hoặc một cột**, không phải cảm giác.

Sửa SQL để thử thì được. Trước khi nộp, trả SQL về như cũ: `git checkout du-lieu/sql/`.
