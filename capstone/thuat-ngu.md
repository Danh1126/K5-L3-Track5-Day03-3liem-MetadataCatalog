# Thuật ngữ nghiệp vụ

> Ví dụ hư cấu ở CaseCo. Owner của file này: steward dữ liệu. Bắt đầu dùng từ Ngày 3.

Một định nghĩa dùng được phải nói rõ **sự kiện**, **khoảng thời gian** và **hệ thống nguồn**. Thuật ngữ dùng chung cho nhiều khối do hội đồng dữ liệu duyệt: ghi chức danh người ký, không ghi "hội đồng".

Kiểm tra tự động báo lỗi khi một dòng đã có định nghĩa mà thiếu sự kiện, khoảng thời gian, hệ thống nguồn, steward hoặc người duyệt.

| Thuật ngữ | Định nghĩa | Sự kiện | Khoảng thời gian | Hệ thống nguồn | Không tính | Steward | Người duyệt | Phiên bản | Ngày hiệu lực |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Chuyến hoàn thành | Chuyến mà tài xế đã bấm kết thúc, đếm theo ngày kết thúc, giờ Việt Nam. Chỉ dùng cho khối Vận hành. | Tài xế bấm kết thúc chuyến (trang_thai = hoan_thanh) | ket_thuc_luc trong kỳ, 00:00 đến 23:59 giờ Việt Nam | Bảng chuyen_di | Chuyến hủy; chuyến không có ket_thuc_luc | Steward dữ liệu chuyến đi | Trưởng khối Vận hành | 1.0 | 2026-12-21 |
| Thanh toán hợp lệ | Thanh toán thành công và không bị hoàn tiền trong 7 ngày đầu. Chỉ dùng cho khối Tài chính. | Thanh toán có trang_thai = thanh_cong | thanh_toan_luc trong kỳ, giờ Việt Nam | Bảng thanh_toan | Thanh toán thất bại; thanh toán có hoan_tien_luc trong 7 ngày kể từ thanh_toan_luc | Steward dữ liệu doanh thu | Trưởng khối Tài chính | 1.0 | 2026-12-21 |
| Lượt đặt không hủy sớm | Lượt đặt xe không bị hủy trong 2 phút đầu. Đếm theo thời điểm đặt. Chỉ dùng cho Marketing. | Lượt đặt (loai = dat) không có lượt hủy trong 120 giây sau lúc đặt | luc của lượt đặt trong kỳ, giờ Việt Nam | Bảng su_kien_ung_dung | Lượt đặt có lượt hủy trong 0 đến 120 giây sau lúc đặt | Steward dữ liệu chuyến đi | Trưởng Marketing | 1.0 | 2026-12-21 |
| Lượt đặt | Một lần khách đặt chuyến trên ứng dụng. | Sự kiện loai = dat trong nhật ký ứng dụng | luc trong kỳ, giờ Việt Nam | Bảng su_kien_ung_dung | Sự kiện thử nghiệm (nếu có cờ) | Steward dữ liệu chuyến đi | Trưởng đội ứng dụng đặt xe | 1.0 | 2026-12-21 |
| Doanh thu theo kênh | Tổng tiền thanh toán thành công của các chuyến kết thúc trong một ngày, theo từng kênh, kèm số chuyến hoàn thành. | Chuyến hoàn thành có thanh toán thành công | Ngày của ket_thuc_luc, giờ Việt Nam; một dòng mỗi ngày mỗi kênh | stg_chuyen_di và stg_thanh_toan | Thanh toán thất bại; tiền hoàn trừ theo ngày chuyến | Steward dữ liệu doanh thu | Chủ tịch hội đồng dữ liệu | 0.1 | 2026-12-21 |
| Kênh | Nguồn đặt chuyến, chia thành ba giá trị: ứng dụng, đối tác, doanh nghiệp. | Chuyến được gán một kênh khi đặt | Thuộc tính của chuyến, không theo kỳ | Bảng chuyen_di, cột kenh | Giá trị ngoài ba giá trị trên | Steward dữ liệu chuyến đi | Trưởng khối Vận hành | 1.0 | 2026-12-21 |
| Tuần kinh doanh | Tuần bắt đầu từ thứ Hai, theo giờ Việt Nam, dùng để gom doanh thu trên dashboard. | Ngày của bản ghi doanh thu | 00:00 thứ Hai đến 23:59 Chủ nhật | Bảng doanh_thu_theo_kenh | Tuần chưa đủ 7 ngày dữ liệu | Steward dữ liệu doanh thu | Trưởng nhóm Phân tích kinh doanh | 1.0 | 2026-12-21 |
| Hoàn tiền | Thanh toán được trả lại khách, tính trong 7 ngày kể từ lúc thanh toán. | Có hoan_tien_luc | hoan_tien_luc trong 7 ngày kể từ thanh_toan_luc | Bảng thanh_toan | Hoàn tiền sau 7 ngày | Steward dữ liệu doanh thu | Trưởng khối Tài chính | 1.0 | 2026-12-21 |
| Giá cước | Giá khách phải trả cho chuyến, đơn vị đồng VND, số nguyên. Chi tiết gồm/chưa gồm nằm ở hợp đồng chuyen_di. | Giá cước được ghi khi chuyến kết thúc | Theo chuyến | Bảng chuyen_di, cột gia_cuoc_vnd | Chuyến chưa hoàn thành | Steward dữ liệu chuyến đi | Trưởng khối Vận hành | 1.0 | 2026-12-21 |
| Tỷ trọng ngân sách Marketing | Tỷ lệ ngân sách quảng cáo chia cho từng kênh, cập nhật mỗi thứ Hai dựa trên doanh thu dashboard. | Tỷ lệ được Marketing ghi nhận trong bảng phân bổ | Cập nhật mỗi thứ Hai | Bảng phan_bo_ngan_sach | Kênh không có doanh thu trong kỳ | Steward dữ liệu doanh thu | Trưởng Marketing | 1.0 | 2026-12-21 |

## Vấn đề còn mở

| Vấn đề | Người chịu trách nhiệm | Điều kiện đóng |
| --- | --- | --- |
| Gồm hay chưa gồm thuế, phí, khuyến mãi trong Giá cước | Trưởng khối Vận hành | Ghi kết quả vào định nghĩa Giá cước |
| Ngày hiệu lực 2026-12-21 (giả định, ngày duyệt 2026-12-04) | Chủ tịch hội đồng dữ liệu | Đổi nếu ngày duyệt thật khác |
| Doanh thu theo kênh đang ở phiên bản 0.1 | Steward dữ liệu doanh thu | Sửa 03_doanh_thu_theo_kenh.sql, rồi đổi sang 1.0 |
| Cờ chuyến thử nghiệm trong chuyen_di | Steward dữ liệu chuyến đi | Kiểm tra cột; nếu không có cột, bỏ mục Không tính tương ứng |
