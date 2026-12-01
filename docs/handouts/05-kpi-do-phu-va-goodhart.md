# Handout 05 · KPI độ phủ metadata và luật Goodhart

> Dùng ở phần 1:30–1:45 và chặng "Độ phủ" của lab. Ý tưởng scorecard metadata diễn giải theo DAMA-DMBOK2 (hình 84, tr. 396; tr. 423).

## 1. Bốn số độ phủ

Với một tập bảng (30 bảng, hoặc top 20 ưu tiên), tính tỷ lệ bảng có:

| KPI | Một bảng được tính là "có" khi |
|---|---|
| `pct_owner` | cột owner không trống (sau khi bỏ khoảng trắng) |
| `pct_description` | cột mô tả không trống |
| `pct_label` | cột nhãn phân loại không trống |
| `pct_all_three` | cả ba điều trên cùng đúng |

Mẫu SQL chung trên một bảng đồ chơi (không phải bảng của lab):

```sql
-- tỷ lệ sản phẩm có giá
SELECT round(avg(CASE WHEN price IS NOT NULL THEN 1 ELSE 0 END), 4) AS pct_price
FROM toy_products;
```

`avg` của một cột 0/1 chính là tỷ lệ. Với chuỗi, nhớ coi `''` và `'   '` là trống.

Ghi **baseline có ngày** (đo trên `catalog_hien_trang`, trước khi nhóm sửa) cho cả 30 bảng và top 20. Sau lab, đo lại top 20 từ `catalog.yaml` của nhóm.

## 2. Luật Goodhart

> Khi một chỉ số trở thành mục tiêu, nó không còn là chỉ số tốt nữa. (Diễn giải phổ biến theo Charles Goodhart, 1975, qua cách phát biểu của Marilyn Strathern.)

Nếu thưởng cho "% bảng có mô tả", người ta sẽ điền "Bảng dữ liệu." vào 3.000 ô trong một buổi chiều. KPI lên 100%, không ai tìm được bảng doanh thu nhanh hơn.

| Cách "đánh lừa" KPI độ phủ | Chỉ số chất lượng đi kèm để chặn |
|---|---|
| Mô tả một câu vô nghĩa | Tỷ lệ mô tả qua **phép thử SQL** của người khác (peer review) |
| Owner là tên đội kỹ thuật | Tỷ lệ owner khớp RACI nghiệp vụ |
| Gắn nhãn `internal` cho mọi bảng | Số bảng có dữ liệu cá nhân mang nhãn thấp hơn `confidential` (phải bằng 0) |
| AI viết hàng loạt mô tả | Tỷ lệ mô tả `ai_unreviewed`; chỉ `human` và `ai_reviewed` được tính vào KPI |
| Mọi bảng đều `certified` | Số bảng certified cho mỗi thuật ngữ chính (mục tiêu = 1) |
| Catalog đầy đủ nhưng không ai dùng | Thời gian người mới tìm đúng bảng; số câu hỏi "bảng nào là…" trong kênh hỗ trợ |

## 3. Đặt mục tiêu trong charter

Mục "Glossary & catalog" trong `capstone/van-hanh/charter-v0.md` cần:

- baseline có ngày: số "đủ cả ba" cho top 20 và cho 30 bảng (bảng đủ bốn số × hai tập để ở mục 3 của `ngay-03/lab-catalog.md`);
- mục tiêu 90 ngày cho **top 20**, không phải cho 3.000 bảng;
- **ít nhất một chỉ số chất lượng** từ bảng trên, đi kèm KPI độ phủ;
- ai đo, bao lâu đo một lần.

Mục tiêu "100% bảng có đủ metadata trong 1 tháng" là dấu hiệu nhóm chưa đọc mục 2.
