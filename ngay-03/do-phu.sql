-- do-phu.sql · Nhóm …
-- KPI độ phủ metadata. Chạy trong DuckDB: python -c "import labkit; con = labkit.connect(); print(con.sql(open('ngay-03/do-phu.sql').read()))"
-- hoặc dán từng câu vào starter.ipynb.
--
-- Định nghĩa "có" cho một trường: không NULL và không chỉ toàn khoảng trắng.
-- Ô "đủ cả ba" = owner_role, description và classification_label cùng có.
-- Viết hai câu: (1) trên toàn bộ catalog_hien_trang; (2) chỉ trên 20 bảng ưu tiên của nhóm.

-- (1) Độ phủ hiện trạng, toàn catalog
-- TODO: SELECT ... FROM catalog_hien_trang;

-- (2) Độ phủ hiện trạng, 20 bảng ưu tiên
-- Gợi ý: đọc ngay-03/bang-diem-uu-tien.csv bằng read_csv_auto rồi JOIN theo table_name.
-- TODO: SELECT ... FROM catalog_hien_trang JOIN read_csv_auto('ngay-03/bang-diem-uu-tien.csv') ...;
