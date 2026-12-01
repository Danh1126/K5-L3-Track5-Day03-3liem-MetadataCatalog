# Handout 06 · Data contract cho bảng chuyến đi

> Dùng ở phần Hợp đồng của Lab 3 (phút 30–42). File của nhóm: `capstone/catalog/hop-dong-chuyen-di.md`. Mẫu diễn giải theo Open Data Contract Standard (ODCS) của Bitol, rút gọn cho lớp học.

## 1. Data contract là gì

Một thỏa thuận viết ra giữa **bên tạo** dữ liệu và **các bên dùng**: dữ liệu có schema gì, mỗi trường nghĩa là gì, chất lượng tối thiểu ra sao, và khi muốn đổi thì báo trước bao lâu, qua đâu, ai duyệt. Mục tiêu ở CaseCo: lần sau ai đó đổi đơn vị tiền, bên dùng được báo trước, chứ không phát hiện qua dashboard.

## 2. Các phần tối thiểu

| Phần | Ghi gì | Kiểm tra được khi |
| --- | --- | --- |
| Bên tạo (owner), custodian | Chức danh | Owner không phải Data Engineering hay IT |
| Phiên bản, ngày hiệu lực | Ví dụ `1.0.0`, `2026-12-07` | Có ngày cụ thể |
| Schema và ý nghĩa | Kiểu, bắt buộc, ý nghĩa từng trường | `gia_cuoc_vnd` nói rõ đơn vị, đã gồm gì, chưa gồm gì |
| Chất lượng | Quy tắc, **ngưỡng là một con số**, đo bằng gì | "≥ 99,5% dòng có `gia_cuoc_vnd` khi `trang_thai = hoan_thanh`" |
| Thay đổi | Số ngày báo trước, kênh báo, người duyệt | Là một con số ngày, một kênh cụ thể, một chức danh |
| Bên dùng | Ai dùng, dùng vào việc gì, ai nhận thông báo | Mỗi bên có một người nhận |

## 3. Ngưỡng tốt và ngưỡng hỏng

| Hỏng | Vì sao | Sửa thành |
| --- | --- | --- |
| Đảm bảo chất lượng dữ liệu | Không đo được | Tỷ lệ dòng thiếu `kenh` = 0% mỗi ngày |
| Giá cước hợp lý | "Hợp lý" là bao nhiêu? | `gia_cuoc_vnd` từ 10.000 đến 5.000.000 cho ≥ 99,9% chuyến hoàn thành |
| Báo trước khi đổi | Bao lâu? | Báo trước 14 ngày qua kênh thông báo dữ liệu, Trưởng phòng Tài chính duyệt |

Các con số trong cột "Sửa thành" là ví dụ; nhóm tự chọn ngưỡng và nói được vì sao.

## 4. Sau giờ học

Bảng chuyến đi chưa phải nơi lỗi tuần cuối tháng 11 bắt đầu. Khi nhóm tìm ra bảng đó, dùng cùng mẫu để viết hợp đồng cho nó: điều khoản nào lẽ ra đã chặn được lỗi?
