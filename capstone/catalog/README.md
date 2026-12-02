# Catalog dữ liệu CaseCo

> Ví dụ hư cấu ở CaseCo. Owner của file này: steward dữ liệu. Bắt đầu ở Lab 3 (Ngày 3), cập nhật suốt khóa.

Catalog trả lời: có dữ liệu gì, ở đâu, của ai, nghĩa là gì. Lineage nằm ở các file `lineage-*.md` cùng thư mục.

Quy tắc, kiểm tra tự động sẽ báo lỗi nếu sai:

- Owner là **một chức danh**, không phải một đơn vị. IT và Data Engineering là custodian, không làm owner.
- Cột “Dữ liệu cá nhân” ghi **Có** hoặc **Không**.
- Mỗi bộ dữ liệu xuất hiện trong một sơ đồ lineage phải có một dòng ở đây.
- Mô tả do AI viết mà chưa ai duyệt: mở đầu bằng `[AI, chưa duyệt]`. Dòng đó chưa được tính là đã có mô tả.

| Bộ dữ liệu | Mô tả | Owner | Steward | Custodian | Dữ liệu cá nhân | CDE | Nguồn tạo ra |
| --- | --- | --- | --- | --- | --- | --- | --- |
| su_kien_ung_dung | Nhật ký sự kiện trên ứng dụng: đặt xe, nhận chuyến, đón, kết thúc, hủy | Trưởng đội ứng dụng đặt xe | Steward dữ liệu chuyến đi | Data Engineering | Có | su_kien_id, chuyen_id, hanh_khach_id, thoi_diem | Ứng dụng đặt xe |
| chuyen_di | Bảng dữ liệu chuyến đi đã ghi nhận, mỗi chuyến một dòng | Trưởng khối Vận hành | Steward dữ liệu chuyến đi | Data Engineering | Có | chuyen_id, hanh_khach_id, tai_xe_id, kenh, trang_thai, gia_cuoc_vnd | Ứng dụng đặt xe |
| thanh_toan | Giao dịch thanh toán từ cổng thanh toán cho từng chuyến đi | Trưởng khối Tài chính | Steward dữ liệu doanh thu | Data Engineering | Có | thanh_toan_id, chuyen_id, so_tien, don_vi_tien, trang_thai | Hệ thống thanh toán |
| stg_chuyen_di | Danh sách chuyến đi đã hoàn thành sau bước làm sạch và lọc | Trưởng khối Vận hành | Steward dữ liệu chuyến đi | Data Engineering | Có | chuyen_id, kenh, ket_thuc_luc, gia_cuoc_vnd | du-lieu/sql/01_stg_chuyen_di.sql |
| stg_thanh_toan | Các giao dịch thanh toán thành công sau bước lọc và chuẩn hóa | Trưởng khối Tài chính | Steward dữ liệu doanh thu | Data Engineering | Không | thanh_toan_id, chuyen_id, so_tien_vnd | du-lieu/sql/02_stg_thanh_toan.sql |
| doanh_thu_theo_kenh | Tổng hợp doanh thu hợp lệ theo từng ngày và từng kênh đặt xe | Trưởng khối Tài chính | Steward dữ liệu doanh thu | Data Engineering | Không | ngay, kenh, tong_doanh_thu_vnd, so_chuyen | du-lieu/sql/03_doanh_thu_theo_kenh.sql |
| dashboard_doanh_thu | Báo cáo tổng hợp doanh thu theo tuần phục vụ điều hành | Trưởng nhóm Phân tích kinh doanh | Steward dữ liệu doanh thu | Data Engineering | Không | tuan, kenh, doanh_thu_tuan_vnd, ty_le_tang_truong | du-lieu/sql/04_dashboard_doanh_thu.sql |
| phan_bo_ngan_sach | Tỷ lệ phân bổ ngân sách Marketing theo từng kênh dựa trên doanh thu | Trưởng Marketing | Steward dữ liệu doanh thu | Data Engineering | Không | kenh, ty_trong_doanh_thu, ngan_sach_phan_bo_vnd | du-lieu/sql/05_phan_bo_ngan_sach.sql |
| tai_xe_ung_dung | Hồ sơ tài xế tự khai báo trên ứng dụng (có chứa các mã trùng đuôi -B) | Trưởng nhóm Quản lý tài xế | Steward dữ liệu tài xế | Data Engineering | Có | tai_xe_id, ho_ten, so_dien_thoai, bien_so_xe | Ứng dụng tài xế |
| tai_xe_ho_so | Hồ sơ gốc của tài xế đã qua kiểm duyệt và đối chiếu giấy tờ pháp lý | Trưởng nhóm Quản lý tài xế | Steward dữ liệu tài xế | Data Engineering | Có | tai_xe_id, ho_ten, so_dien_thoai, bien_so_xe, ngay_cap_nhat | Nhóm Quản lý tài xế |
| tai_xe_thanh_toan | Thông tin tài khoản ngân hàng nhận thu nhập của tài xế trong hệ thống thanh toán | Trưởng khối Tài chính | Steward dữ liệu tài xế | Data Engineering | Có | tai_xe_id, so_tai_khoan, ngan_hang | Hệ thống thanh toán |

Cột CDE: ghi tên các cột là phần tử dữ liệu trọng yếu (sai thì ảnh hưởng lớn, hoặc vào báo cáo quan trọng), ví dụ `gia_cuoc_vnd`.
