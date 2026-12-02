# Data contract · Bảng dữ liệu chuyến đi (chuyen_di)

> Ví dụ hư cấu ở CaseCo. Hợp đồng giữa bên tạo dữ liệu và các bên dùng. Thay đổi hợp đồng là một quyết định: ghi vào capstone/quyet-dinh/.

**Bên tạo (owner):** Trưởng khối Vận hành
**Custodian:** Data Engineering
**Phiên bản:** 1.0
**Ngày hiệu lực:** 2026-12-21

## Schema và ý nghĩa

| Trường | Kiểu | Bắt buộc | Ý nghĩa |
| --- | --- | --- | --- |
| chuyen_id | văn bản | Có | Mã chuyến, duy nhất |
| hanh_khach_id | văn bản | Có | Mã hành khách |
| tai_xe_id | văn bản | Không | Mã tài xế; trống với 391 dòng, chủ yếu là chuyến hủy trước khi có tài xế nhận |
| kenh | văn bản | Có | ung_dung, doi_tac hoặc doanh_nghiep |
| doi_tac_id | văn bản | Không | Mã đối tác khi kenh là doi_tac |
| trang_thai | văn bản | Có | hoan_thanh hoặc huy |
| dat_luc | thời điểm | Có | Lúc khách đặt, giờ Việt Nam, dạng YYYY-MM-DD HH:MM:SS, không kèm múi giờ |
| ket_thuc_luc | thời điểm | Không | Lúc tài xế bấm kết thúc chuyến; trống với 555 dòng, đều là chuyến hủy |
| gia_cuoc_vnd | số nguyên | Không | Giá cước khách phải trả, đơn vị đồng VND. Đã gồm: giá trước khi hoàn tiền. Thuế, phí, khuyến mãi: xem Vấn đề còn mở |

## Chất lượng

| Quy tắc | Ngưỡng | Đo bằng |
| --- | --- | --- |
| gia_cuoc_vnd không âm | 100% | Truy vấn đếm mỗi ngày |
| Chuyến hoàn thành có gia_cuoc_vnd | 100% | Truy vấn đếm mỗi ngày. Đã kiểm: 0/5.083 chuyến hoàn thành bị trống |
| kenh thuộc danh sách cho phép (ung_dung, doi_tac, doanh_nghiep) | 100% | Truy vấn đếm mỗi ngày |

## Thay đổi

**Báo trước (ngày):** 14
**Báo qua:** Issue có nhãn hop-dong và email nhóm dữ liệu
**Ai duyệt thay đổi:** Chủ tịch hội đồng dữ liệu (vì có nhiều bên dùng)

## Bên dùng

| Bên dùng | Dùng vào việc gì | Người nhận thông báo |
| --- | --- | --- |
| Khối Tài chính | Đối soát thanh toán với chuyến | Trưởng khối Tài chính |
| Khối Vận hành | Đếm chuyến hoàn thành | Trưởng khối Vận hành |
| Marketing | Đo chuyến và lượt đặt để phân bổ ngân sách | Trưởng Marketing |
| Nhóm Phân tích kinh doanh | Dashboard doanh thu theo tuần | Trưởng nhóm Phân tích kinh doanh |

## Vấn đề còn mở

| Vấn đề | Người chịu trách nhiệm | Điều kiện đóng |
| --- | --- | --- |
| Giá cước đã gồm thuế, phí dịch vụ, khuyến mãi hay chưa | Trưởng khối Vận hành | Ghi kết quả vào cột gia_cuoc_vnd ở mục Schema |
| Ngày hiệu lực 2026-12-21 (giả định, ngày duyệt 2026-12-04) | Chủ tịch hội đồng dữ liệu | Đổi nếu ngày duyệt thật khác |
