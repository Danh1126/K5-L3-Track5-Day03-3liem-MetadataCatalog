-- Bước 5 · Marketing dùng mỗi thứ Hai để chia ngân sách quảng cáo tuần tới.
-- Tỷ lệ ngân sách của mỗi kênh tỷ lệ với doanh thu tuần gần nhất trên dashboard.
CREATE TABLE phan_bo_ngan_sach AS
SELECT d.tuan_bat_dau,
       d.kenh,
       d.doanh_thu_vnd,
       ROUND(100.0 * d.doanh_thu_vnd / SUM(d.doanh_thu_vnd) OVER (), 1) AS ty_le_ngan_sach_pct
FROM dashboard_doanh_thu AS d
WHERE d.tuan_bat_dau = (SELECT MAX(tuan_bat_dau) FROM dashboard_doanh_thu);
