-- Định nghĩa C: lượt đặt không bị hủy trong 2 phút đầu (nhật ký su_kien_ung_dung), 2/11–29/11/2026
SELECT COUNT(*)
FROM su_kien_ung_dung AS d
WHERE d.loai = 'dat'
  AND d.luc >= '2026-11-02' AND d.luc < '2026-11-30'
  AND NOT EXISTS (
      SELECT 1 FROM su_kien_ung_dung AS h
      WHERE h.chuyen_id = d.chuyen_id
        AND h.loai = 'huy'
        AND (julianday(h.luc) - julianday(d.luc)) * 86400 <= 120
  );
