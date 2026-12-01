-- Bước 4 · Nhóm Phân tích kinh doanh làm mới mỗi sáng thứ Hai.
-- Dashboard doanh thu theo tuần (tuần bắt đầu thứ Hai), kèm % thay đổi so với tuần trước.
CREATE TABLE dashboard_doanh_thu AS
WITH tuan AS (
    SELECT date(ngay, 'weekday 0', '-6 days') AS tuan_bat_dau,
           kenh,
           SUM(so_chuyen)     AS so_chuyen,
           SUM(doanh_thu_vnd) AS doanh_thu_vnd
    FROM doanh_thu_theo_kenh
    GROUP BY date(ngay, 'weekday 0', '-6 days'), kenh
)
SELECT tuan_bat_dau,
       kenh,
       so_chuyen,
       doanh_thu_vnd,
       ROUND(100.0 * (doanh_thu_vnd - LAG(doanh_thu_vnd) OVER w)
             / LAG(doanh_thu_vnd) OVER w, 1) AS thay_doi_pct
FROM tuan
WINDOW w AS (PARTITION BY kenh ORDER BY tuan_bat_dau);
