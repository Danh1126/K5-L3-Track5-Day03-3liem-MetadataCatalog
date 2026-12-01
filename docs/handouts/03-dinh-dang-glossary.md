# Handout 03 · Viết một mục thuật ngữ dùng được

> Dùng ở phần Thuật ngữ của Lab 3 (phút 5–15). File của nhóm: `capstone/thuat-ngu.md`.

## 1. Ba thành phần bắt buộc

Một định nghĩa dùng được nói rõ:

1. **Sự kiện**: điều gì xảy ra thì được đếm. Phải là thứ có thật trong một hệ thống, không phải một cảm nhận.
2. **Khoảng thời gian**: đếm theo mốc nào, cửa sổ bao lâu. Ví dụ "theo thời điểm kết thúc chuyến, giờ Việt Nam, từ 00:00 thứ Hai đến 23:59 Chủ nhật".
3. **Hệ thống nguồn**: lấy từ bảng hoặc hệ thống nào.

Và thêm một cột **Không tính**: những trường hợp dễ bị đếm nhầm (chuyến hủy, chuyến hoàn tiền, chuyến thử nghiệm …).

## 2. Các cột trong `capstone/thuat-ngu.md`

| Cột | Ghi gì |
| --- | --- |
| Thuật ngữ | Tên dùng chung. Nếu một từ đang mang hai nghĩa, tách thành hai thuật ngữ |
| Định nghĩa | Một câu đọc được, gói ba thành phần |
| Sự kiện, Khoảng thời gian, Hệ thống nguồn | Tách riêng để kiểm tra tự động đọc được |
| Không tính | Ngoại lệ |
| Steward | Chức danh người giữ định nghĩa |
| Người duyệt | Chức danh người ký. Thuật ngữ dùng chung cho nhiều khối do hội đồng dữ liệu duyệt: ghi chức danh người ký thay mặt hội đồng, không ghi "hội đồng" |
| Phiên bản, Ngày hiệu lực | Định nghĩa đổi thì tăng phiên bản. Số liệu đã công bố theo phiên bản cũ phải ghi chú |

## 3. Người duyệt đúng tầng

Nhớ bốn tầng của Ngày 2. Thuật ngữ chỉ một khối dùng: trưởng khối duyệt. Thuật ngữ nhiều khối dùng, hoặc vào báo cáo cho cơ quan quản lý: hội đồng dữ liệu duyệt. Ở Ca 1, định nghĩa tử vong mới được công bố như một phương pháp chung đã thống nhất cho cả bốn vùng của Vương quốc Anh (xem nguồn của ca): đổi một con số công bố là quyết định ở tầng cao nhất, không phải việc của người viết truy vấn.

## 4. Sáu định nghĩa hỏng

| # | Định nghĩa | Thiếu gì |
| --- | --- | --- |
| 1 | **Chuyến hoàn thành**: chuyến khách hài lòng. | Sự kiện không đo được |
| 2 | **Chuyến hoàn thành**: chuyến có trạng thái `hoan_thanh`. | Không có khoảng thời gian; không nói theo mốc đặt hay mốc kết thúc |
| 3 | **Doanh thu**: xem dashboard doanh thu. | Định nghĩa bằng nơi hiển thị, không phải ý nghĩa |
| 4 | **Doanh thu tuần**: tổng tiền khách trả trong tuần. | Không nói nguồn, không nói đơn vị, không nói hoàn tiền có trừ không |
| 5 | **Giá cước**: giá trị cột `gia_cuoc_vnd`. | Lặp lại tên cột; thiếu đơn vị đã gồm gì, chưa gồm gì (xem [Mars Climate Orbiter](../ho-so-ca/mars-climate-orbiter.md)) |
| 6 | **Chuyến hoàn thành**: theo định nghĩa của Vận hành. | Đẩy câu hỏi sang chỗ khác; người duyệt là ai? |

## 5. Bài tập trong lab

Ba con số 5.083, 4.894, 5.247 đến từ ba truy vấn trong `du-lieu/sql/phan-tich/`. Đọc chú thích đầu mỗi file. Viết định nghĩa cho hai thuật ngữ; thêm thuật ngữ thứ ba nếu nhóm thấy "chuyến hoàn thành" đang mang nhiều nghĩa và cần tách.
