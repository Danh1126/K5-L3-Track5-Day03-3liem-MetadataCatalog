-- Định nghĩa A: tài xế bấm kết thúc chuyến (bảng chuyen_di), 2/11–29/11/2026
SELECT COUNT(*)
FROM chuyen_di
WHERE trang_thai = 'hoan_thanh'
  AND ket_thuc_luc >= '2026-11-02' AND ket_thuc_luc < '2026-11-30';
