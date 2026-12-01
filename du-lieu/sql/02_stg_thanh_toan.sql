-- Bước 2 · Data Engineering chạy mỗi đêm.
-- Giữ các thanh toán thành công từ hệ thống thanh toán.
CREATE TABLE stg_thanh_toan AS
SELECT thanh_toan_id,
       chuyen_id,
       doi_tac_id,
       so_tien,
       don_vi,
       thanh_toan_luc,
       hoan_tien_luc
FROM thanh_toan
WHERE trang_thai = 'thanh_cong';
