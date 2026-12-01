-- Định nghĩa B: thanh toán thành công, trừ hoàn tiền trong 7 ngày (bảng thanh_toan), 2/11–29/11/2026
SELECT COUNT(*)
FROM thanh_toan
WHERE trang_thai = 'thanh_cong'
  AND thanh_toan_luc >= '2026-11-02' AND thanh_toan_luc < '2026-11-30'
  AND (hoan_tien_luc IS NULL OR hoan_tien_luc = ''
       OR julianday(hoan_tien_luc) - julianday(thanh_toan_luc) > 7);
