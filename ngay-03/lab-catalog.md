# Lab 3 · Catalog và lineage cho CaseCo

> Ví dụ hư cấu ở CaseCo. Ghi chép của nhóm trong giờ lab, xuất từ trang lab-ngay-3.html.

**Nhóm:** 3liem
**Ngày:** 2/12/2026

## Phân công

| Mảng | Người làm |
| --- | --- |
| Nghiệp vụ: thuật ngữ, catalog, golden record | mynameduyjob, Danh1126 |
| Kỹ thuật: chạy pipeline, lineage tự động, tìm lỗi | ninhtrinhdev |

## Câu hỏi kỹ thuật

1. Kênh nào có một tuần giảm khoảng 18%? Có mấy kênh như vậy?
   - Có 2 kênh: doanh_nghiep giảm 18,4% ở tuần 16/11; doi_tac giảm 18,9% ở tuần 23/11.
2. Nếu `thanh_toan` đổi, những bảng nào phía sau bị ảnh hưởng?
   - 4 bảng bị ảnh hưởng: stg_thanh_toan, doanh_thu_theo_kenh, dashboard_doanh_thu, phan_bo_ngan_sach.
3. Mức giảm nào là lỗi dữ liệu, mức nào là dao động thật? Bằng chứng:
   - doanh_nghiep (−18,4%, tuần 16/11) là dao động thật: số chuyến giảm 205 → 172 (−16,1%), doanh thu mỗi chuyến chỉ giảm 148.259đ → 144.192đ (−2,7%), nên nguyên nhân chính là số chuyến giảm.
   - doi_tac (−18,9%, tuần 23/11) là lỗi dữ liệu: số chuyến tăng 280 → 294 (+5%) nhưng doanh thu mỗi chuyến giảm 151.986đ → 117.412đ (−22,7%).
   - Cột lỗi: don_vi và so_tien trong bảng thanh_toan, tuần 23/11/2026. Có 67 dòng thanh_cong ghi don_vi = nghin_VND, so_tien từ 60 đến 237 (tổng 9.025), các dòng còn lại là VND. Ví dụ TT003786: so_tien = 102, don_vi = nghin_VND, thực chất là 102.000 đồng nhưng bị cộng như 102 đồng.
   - Bước SQL để lọt lỗi: 02_stg_thanh_toan.sql chỉ lọc trang_thai = 'thanh_cong', giữ nguyên don_vi và so_tien, không chuẩn hóa về VND. 03_doanh_thu_theo_kenh.sql dùng SUM(t.so_tien) nên cộng lẫn hai đơn vị, làm doanh thu tuần 23/11 bị tính thiếu.
   - Hướng khắc phục: chuẩn hóa so_tien về VND ở bước 02_stg_thanh_toan.sql trước khi tổng hợp.
4. Ba định nghĩa “chuyến hoàn thành” cho ba con số nào?
   - A (tài xế bấm kết thúc chuyến, bảng chuyen_di: trang_thai = 'hoan_thanh' và ket_thuc_luc trong kỳ) cho 5.083.
   - B (thanh toán thành công, không hoàn tiền trong 7 ngày, bảng thanh_toan) cho 4.894.
   - C (lượt đặt không bị hủy trong 2 phút đầu, nhật ký su_kien_ung_dung) cho 5.247.
   - Ba con số khác nhau vì mỗi định nghĩa dùng một tiêu chí nghiệp vụ và một bảng nguồn khác nhau: A dựa trên trạng thái thực tế của chuyến đi, B dựa trên kết quả thanh toán và hoàn tiền, C dựa trên sự kiện đặt chuyến. Chúng không đại diện cho cùng một tập dữ liệu.

## Phiếu chấm của quan sát viên

| Tiêu chí | Điểm | Ghi chú |
| --- | --- | --- |
| Thuật ngữ đủ ba thành phần | | |
| Người duyệt đúng tầng | | |
| Catalog có owner nghiệp vụ | | |
| Lineage và lỗi | | |
| Hợp đồng kiểm tra được | | |
| Tổng | 0/100 | |
