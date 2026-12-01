# Ca 3 · Target Canada: 75.000 sản phẩm và một lịch mở cửa

> Ca thật, dựng lại từ nguồn công khai (link ngay trong bài). Một số nguồn kể kết cục: đọc phần **Bối cảnh** trước buổi học, đọc nguồn sau. Câu hỏi thảo luận dùng trong ca; câu hỏi suy nghĩ để bạn tự nghĩ, không nộp. Kiểm nhanh sau ca: `ngay-03/ca-3-du-lieu-chu.md`.

**Mục tiêu học tập.** Sau ca này, học viên:

- giải thích được dữ liệu chủ là gì, và vì sao một trường sai ở dữ liệu chủ làm hỏng nhiều quy trình cùng lúc;
- đặt được quy tắc chọn nguồn (survivorship) cho một golden record;
- viết được một data contract giữa bên tạo dữ liệu và bên dùng dữ liệu: schema, ý nghĩa, chất lượng, cách báo thay đổi.

### Tình huống mở đầu

Mùa thu năm 2012. Target, một trong những chuỗi bán lẻ lớn nhất nước Mỹ, chuẩn bị mở hàng loạt cửa hàng ở Canada từ tháng 3/2013. Hệ thống chuỗi cung ứng mới cần dữ liệu cho khoảng 75.000 sản phẩm, và dữ liệu phải được nhập theo một lịch rất chặt ([Canadian Business](https://www.gwern.net/docs/www/archive.canadianbusiness.com/edd0ae069905e7df1b073ae02516993a2bf4a1b9.html)).

Giả sử bạn phụ trách dữ liệu sản phẩm của Target Canada. Kho hàng sắp nhận hàng, cửa hàng sắp mở, và bạn bắt đầu nghi ngờ phần lớn dữ liệu trong hệ thống không đúng.

### Bối cảnh: dữ liệu chủ của một nhà bán lẻ

Target Canada chọn SAP, sau khi cân nhắc phương án mở rộng hệ thống đang dùng ở Mỹ ([Canadian Business](https://www.gwern.net/docs/www/archive.canadianbusiness.com/edd0ae069905e7df1b073ae02516993a2bf4a1b9.html)). Mỗi sản phẩm có hàng chục trường: nhà sản xuất, mẫu mã, mã vạch UPC, kích thước, khối lượng, số đơn vị mỗi thùng ([Canadian Business](https://www.gwern.net/docs/www/archive.canadianbusiness.com/edd0ae069905e7df1b073ae02516993a2bf4a1b9.html)).

Những trường này là dữ liệu chủ: được nhập một lần, rồi được mọi quy trình dùng lại. Kích thước quyết định xếp hàng lên kệ và vào xe tải. Số đơn vị mỗi thùng quyết định đặt hàng bao nhiêu. Giá vốn và đơn vị tiền quyết định giá bán.

Phần lớn việc thu thập thông tin từ nhà cung cấp và nhập vào hệ thống do các trợ lý mua hàng trẻ đảm nhiệm; nhiều người chưa đủ kinh nghiệm để chất vấn số liệu nhà cung cấp đưa ([Canadian Business](https://www.gwern.net/docs/www/archive.canadianbusiness.com/edd0ae069905e7df1b073ae02516993a2bf4a1b9.html)). Một phần việc nhập liệu được chuyển cho nhà thầu ở một văn phòng của Target tại Ấn Độ ([Canadian Business](https://www.gwern.net/docs/www/archive.canadianbusiness.com/edd0ae069905e7df1b073ae02516993a2bf4a1b9.html)).

### Diễn biến

**Lỗi ở khắp nơi.** Kích thước nhập theo inch thay vì centimet, hoặc sai thứ tự (rộng, cao, dài thay vì dài, rộng, cao). Có mặt hàng ghi sai đơn vị tiền, mô tả mơ hồ, thiếu thông tin, lỗi đánh máy, và cả dữ liệu giả còn sót lại từ lúc cài đặt hệ thống ([Canadian Business](https://www.gwern.net/docs/www/archive.canadianbusiness.com/edd0ae069905e7df1b073ae02516993a2bf4a1b9.html)).

**Hệ thống không báo lỗi.** Lúc đầu SAP không có cơ chế cảnh báo người nhập khi họ nhập sai ([Canadian Business](https://www.gwern.net/docs/www/archive.canadianbusiness.com/edd0ae069905e7df1b073ae02516993a2bf4a1b9.html)). Lỗi vì vậy không bị phát hiện ở nguồn, mà đi tiếp xuống chuỗi cung ứng ([Bluelink ERP](https://www.bluelinkerp.com/?p=10772)).

**“Tuần dữ liệu”.** Mùa thu năm 2012, khối mua hàng gần như ngừng mọi việc khác để từng người đối chiếu lại từng trường dữ liệu với nhà cung cấp. Một nhân viên mua hàng có thể phụ trách 1.500 sản phẩm, mỗi sản phẩm 50 đến 80 trường. Người có kinh nghiệm dựa vào các bản ghi đã kiểm chứng, gọi là “nguồn sự thật”. Một tuần kéo thành hai tuần ([Canadian Business](https://www.gwern.net/docs/www/archive.canadianbusiness.com/edd0ae069905e7df1b073ae02516993a2bf4a1b9.html)).

### Điểm quyết định

Cuối năm 2012, sau đợt đối chiếu, bạn có ba lựa chọn để trình ban điều hành:

- **Lựa chọn A · Giữ lịch.** Mở cửa hàng theo kế hoạch tháng 3/2013, tiếp tục sửa dữ liệu song song.
- **Lựa chọn B · Lùi lịch.** Chỉ mở khi đo được độ chính xác của dữ liệu sản phẩm và nó đạt một ngưỡng đã thống nhất.
- **Lựa chọn C · Mở có điều kiện.** Mở theo lịch, nhưng chỉ đặt hàng những sản phẩm có bản ghi đã kiểm chứng; đồng thời đặt chuẩn bắt buộc cho dữ liệu nhà cung cấp gửi và kiểm tra tự động ngay khi nhập.

Dù chọn hướng nào, bạn cũng phải trả lời: ai là owner của dữ liệu sản phẩm? Nhà cung cấp, khối mua hàng, chuỗi cung ứng hay IT?

### Phụ lục 1 · Dòng thời gian

| Thời điểm | Sự kiện |
| --- | --- |
| Trước 2012 | Target chọn SAP cho Canada thay vì mở rộng hệ thống ở Mỹ |
| Mùa thu 2012 | “Tuần dữ liệu” của khối mua hàng, kéo thành hai tuần; các đợt rà dữ liệu tiếp tục sang năm sau |
| 5/3/2013 | Cửa hàng ở Guelph, Ontario mở cửa trong đợt mở thử ba cửa hàng |
| Cuối 2013 | Kế hoạch: 124 cửa hàng |

### Phụ lục 2 · Một trường dữ liệu chủ, nhiều người dùng

| Trường | Ai dùng | Sai thì chuyện gì xảy ra |
| --- | --- | --- |
| Kích thước (dài, rộng, cao) | Kho, vận tải, sắp xếp kệ | Hàng không vừa kệ, xe chở sai tải |
| Số đơn vị mỗi thùng | Đặt hàng, bổ sung hàng tự động | Đặt thừa hoặc thiếu hàng |
| Giá vốn, đơn vị tiền | Định giá, tài chính | Giá bán và lợi nhuận sai |
| Mã vạch UPC | Nhận hàng, thu ngân | Không nhận được hàng, không bán được |

### Phụ lục 3 · Ở CaseCo: một tài xế, ba hồ sơ

Ví dụ hư cấu. Cùng một tài xế xuất hiện ở ba hệ thống:

| Trường | Ứng dụng tài xế (lúc đăng ký) | Nhóm Quản lý tài xế (hồ sơ giấy tờ) | Hệ thống thanh toán |
| --- | --- | --- | --- |
| Họ tên | Nguyen Van An | Nguyễn Văn An | NGUYEN VAN AN |
| Số điện thoại | 0901 xxx 218 | 0901 xxx 218 | 0938 xxx 507 |
| Biển số xe | 59A-xxx.12 | 59A-xxx.12 (cập nhật 9/2026) | (không có) |
| Ngày cập nhật gần nhất | 3/2025 | 9/2026 | 11/2026 |

Và một hợp đồng chưa từng được viết: **bảng dữ liệu chuyến đi** do Data Engineering tạo, được Tài chính, Vận hành và Marketing dùng. Khi khâu xử lý đổi đơn vị tiền, không bên dùng nào được báo trước.

### Câu hỏi chuẩn bị (cá nhân, trước giờ học)

1. Với mỗi lỗi trong mục Diễn biến, chỉ ra lỗi đó lẽ ra phải bị chặn ở đâu: lúc nhà cung cấp gửi, lúc nhập, hay lúc dùng?
2. “Nguồn sự thật” mà nhân viên kinh nghiệm dùng là gì, nếu gọi bằng thuật ngữ của bài hôm nay?
3. Với Phụ lục 3: mỗi trường của hồ sơ tài xế nên lấy từ hệ thống nào? Viết quy tắc chọn nguồn cho từng trường.

### Câu hỏi thảo luận trên lớp (theo thứ tự)

1. **Bỏ phiếu.** A, B hay C?
2. **Owner.** Ai là owner của dữ liệu sản phẩm chủ? Vì sao không thể là IT, và vì sao không thể là nhà cung cấp?
3. **Golden record.** Lập quy tắc chọn nguồn cho bốn trường ở Phụ lục 2. Khi hai nguồn mâu thuẫn, trường nào lấy từ đâu?
4. **Data contract.** Viết năm điều nhà cung cấp phải cam kết khi gửi dữ liệu sản phẩm. Điều nào kiểm tra tự động được ngay lúc nhập?
5. **Đo trước khi mở.** Trước khi quyết A, B hay C, ban điều hành cần một con số về độ chính xác của dữ liệu sản phẩm. Bạn đo con số đó thế nào trong hai tuần, và ngưỡng nào thì đủ để mở cửa?
6. **CaseCo.** Viết data contract cho bảng dữ liệu chuyến đi: schema, ý nghĩa của trường giá, ngưỡng chất lượng, và cách báo trước khi có thay đổi.

### Câu hỏi suy nghĩ (cá nhân, sau giờ học)

- Ở nơi bạn làm, dữ liệu nào được nhập một lần và được nhiều nhóm dùng lại? Ai đang giữ nó?
- Bạn đã bao giờ nhận dữ liệu từ một nhóm khác mà không biết họ cam kết gì về nó chưa?
- Áp lực tiến độ đã bao giờ khiến bạn cho dữ liệu chưa kiểm chứng đi tiếp chưa? Lúc đó ai là người có quyền nói dừng?

---

Nguồn đầy đủ: [nguon.md](nguon.md). So sánh ba ca: [xuyen-ba-ca.md](xuyen-ba-ca.md).
