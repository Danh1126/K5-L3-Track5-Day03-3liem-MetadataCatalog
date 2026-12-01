# Ca 1 · Public Health England: một con số, hai định nghĩa

> Ca thật, dựng lại từ nguồn công khai (link ngay trong bài). Một số nguồn kể kết cục: đọc phần **Bối cảnh** trước buổi học, đọc nguồn sau. Câu hỏi thảo luận dùng trong ca; câu hỏi suy nghĩ để bạn tự nghĩ, không nộp. Kiểm nhanh sau ca: `ngay-03/ca-1-thuat-ngu.md`.

**Mục tiêu học tập.** Sau ca này, học viên:

- chỉ ra được ba thành phần của một định nghĩa dùng được: sự kiện, khoảng thời gian, hệ thống nguồn;
- phân biệt được metadata nghiệp vụ (con số nghĩa là gì) với metadata kỹ thuật (con số được tính thế nào);
- xử lý được việc đổi định nghĩa: ai duyệt, ghi phiên bản thế nào, làm gì với số liệu đã công bố.

### Tình huống mở đầu

Giữa tháng 7/2020. Nước Anh đang ở giữa đại dịch COVID-19, và con số tử vong công bố mỗi ngày là con số được chú ý nhất cả nước. Một nhóm nhà nghiên cứu ở Oxford vừa chỉ ra một điều kỳ lạ: theo cách Public Health England (PHE) đang đếm, không ai ở Anh có thể “khỏi” COVID-19 trong số liệu ([HuffPost](https://au.news.yahoo.com/5-000-deaths-wiped-off-173712334.html)). Bộ trưởng Y tế yêu cầu rà soát khẩn, và việc công bố số tử vong hằng ngày bị tạm dừng ([Full Fact](https://fullfact.org/health/coronavirus-death-count-data/)).

Giả sử bạn ở trong nhóm rà soát. Không ai nghi ngờ dữ liệu bị nhập sai. Câu hỏi là con số đang đo cái gì, và nó nên đo cái gì.

### Bối cảnh: con số được đếm thế nào

Nhiều tháng liền, dashboard COVID-19 của PHE báo cáo, cho nước Anh, mọi ca tử vong ở người từng có kết quả xét nghiệm dương tính ([PHE, blog 12/8/2020](https://ukhsa.blog.gov.uk/2020/08/12/behind-the-headlines-counting-covid-19-deaths/)). Cách đếm này có điểm mạnh: nó chỉ dùng hai sự kiện có thật trong hệ thống (một kết quả xét nghiệm và một ca tử vong), không cần bác sĩ đánh giá từng ca, nên chạy được mỗi ngày.

Điểm yếu nằm ở chỗ cách đếm không có khoảng thời gian: một người dương tính tháng 3, khỏi bệnh, rồi mất vì tai nạn giao thông tháng 7, vẫn được tính. PHE cũng thừa nhận đây chỉ là con số xấp xỉ, vì nó gộp cả những nguyên nhân tử vong khác, và bỏ sót những người mất vì COVID-19 mà chưa từng được xét nghiệm ([PHE](https://ukhsa.blog.gov.uk/2020/08/12/behind-the-headlines-counting-covid-19-deaths/)).

Các vùng khác của Vương quốc Anh không đếm giống nhau. Scotland chỉ tính ca tử vong trong vòng 28 ngày kể từ khi xét nghiệm dương tính ([PHE](https://ukhsa.blog.gov.uk/2020/08/12/behind-the-headlines-counting-covid-19-deaths/)). Vì vậy số tử vong hằng ngày của Anh trông cao hơn hẳn Scotland, một phần chỉ do khác định nghĩa ([Inquirer, theo AFP](https://newsinfo.inquirer.net/1320975/uk-slashes-official-virus-death-toll-by-more-than-5000)).

### Diễn biến

**Phát hiện.** Các nhà nghiên cứu Oxford gọi hiện tượng này là một “bất thường thống kê” trong bài viết có tựa “Vì sao không ai ở Anh có thể khỏi COVID-19” ([HuffPost](https://au.news.yahoo.com/5-000-deaths-wiped-off-173712334.html)).

**Rà soát.** Ngày 17/7/2020, Bộ trưởng Y tế Matt Hancock yêu cầu PHE rà soát khẩn cách tính ([Pulse](https://pulsetoday.co.uk/?p=68163)). Số liệu vẫn được đăng trên mạng, nhưng việc công bố số tử vong hằng ngày tạm dừng trong lúc rà soát ([Full Fact](https://fullfact.org/health/coronavirus-death-count-data/)).

**Số liệu đầu tiên.** Theo phân tích công bố trong lúc rà soát, khoảng 90% trong 40.528 ca tử vong báo cáo đến ngày 15/7/2020 xảy ra trong vòng 28 ngày sau xét nghiệm dương tính. Trong số mất sau 28 ngày, 47% có COVID-19 là nguyên nhân chính trên giấy chứng tử ([Full Fact](https://fullfact.org/health/coronavirus-death-count-data/)).

### Điểm quyết định

Nhóm rà soát có ba phương án để trình:

- **Phương án A · Giữ định nghĩa cũ.** Mọi ca tử vong ở người từng dương tính. Đơn giản, chuỗi số liệu không bị gãy, nhưng con số càng ngày càng lệch khỏi điều người đọc nghĩ nó đo.
- **Phương án B · Mốc 28 ngày.** Chỉ tính ca tử vong trong vòng 28 ngày sau xét nghiệm dương tính. Thống nhất với Scotland, tính được hằng ngày, nhưng bỏ sót người mất muộn vì COVID-19.
- **Phương án C · Mốc 60 ngày, hoặc lâu hơn nếu giấy chứng tử ghi COVID-19.** Gần với “chết vì COVID-19” hơn, nhưng phụ thuộc vào giấy chứng tử, nên chậm và khó công bố hằng ngày.

Đi kèm lựa chọn là ba câu hỏi khó hơn:

1. Đổi định nghĩa thì làm gì với số liệu đã công bố: sửa lại cả chuỗi, hay để hai chuỗi song song?
2. Ai ký định nghĩa mới, và ai phải được báo trước khi nó có hiệu lực?
3. Người đọc dashboard sẽ biết định nghĩa đã đổi bằng cách nào?

### Phụ lục 1 · Dòng thời gian

| Thời điểm | Sự kiện |
| --- | --- |
| Từ mùa xuân 2020 | Dashboard của PHE đếm mọi ca tử vong ở người từng dương tính; Scotland đếm trong 28 ngày |
| Giữa tháng 7/2020 | Nhóm nghiên cứu Oxford công bố “bất thường thống kê” |
| 17/7/2020 | Bộ trưởng Y tế yêu cầu rà soát khẩn; tạm dừng công bố số tử vong hằng ngày |
| 27/7/2020 | Phân tích: khoảng 90% ca tử vong đến 15/7 xảy ra trong 28 ngày sau xét nghiệm |

### Phụ lục 2 · Cùng một sự kiện, ba cách đếm

|  | Định nghĩa A | Định nghĩa B | Định nghĩa C |
| --- | --- | --- | --- |
| Sự kiện | Tử vong ở người từng dương tính | Tử vong ở người từng dương tính | Tử vong ở người từng dương tính |
| Khoảng thời gian | Không giới hạn | Trong 28 ngày sau mẫu dương tính đầu tiên | Trong 60 ngày, hoặc lâu hơn nếu giấy chứng tử ghi COVID-19 |
| Hệ thống nguồn | Kết quả xét nghiệm + hồ sơ tử vong | Kết quả xét nghiệm + hồ sơ tử vong | Kết quả xét nghiệm + hồ sơ tử vong + giấy chứng tử |
| Tính hằng ngày được không? | Được | Được | Khó |

Để ý dòng “sự kiện” giống hệt nhau. Con số khác nhau hoàn toàn do hai dòng còn lại.

### Phụ lục 3 · Ở CaseCo: ba định nghĩa “chuyến hoàn thành”

Ví dụ hư cấu. Trên cùng 4 tuần dữ liệu mẫu (2/11 đến 29/11/2026, dùng lại ở Lab 3), ba khối báo ba con số:

| Khối | Định nghĩa đang dùng | Nguồn | Số chuyến |
| --- | --- | --- | --- |
| Vận hành | Tài xế bấm “kết thúc chuyến” | Bảng dữ liệu chuyến đi | 5.083 |
| Tài chính | Thanh toán thành công, trừ chuyến hoàn tiền trong 7 ngày | Hệ thống thanh toán | 4.894 |
| Marketing | Chuyến không bị hủy trong 2 phút đầu | Nhật ký sự kiện ứng dụng | 5.247 |

### Câu hỏi chuẩn bị (cá nhân, trước giờ học)

1. Viết lại định nghĩa A, B, C của Phụ lục 2 thành một câu mỗi định nghĩa. Mỗi câu phải nêu đủ sự kiện, khoảng thời gian, hệ thống nguồn.
2. Nếu bạn là người đọc dashboard của PHE tháng 6/2020, bạn tưởng con số đó đo cái gì? Khoảng cách giữa điều bạn tưởng và điều nó thật sự đo là lỗi của ai?
3. Với ba định nghĩa “chuyến hoàn thành” ở Phụ lục 3: định nghĩa nào sai? Hay không định nghĩa nào sai?

### Câu hỏi thảo luận trên lớp (theo thứ tự)

1. **Bỏ phiếu.** A, B hay C? Mỗi bên một người bảo vệ trong một phút.
2. **Dữ liệu sai hay định nghĩa sai?** Không một dòng dữ liệu nào bị nhập sai. Vậy đây có phải vấn đề chất lượng dữ liệu không?
3. **Metadata.** Viết ra mọi thứ người đọc dashboard cần biết để hiểu đúng con số. Phân loại từng thứ: nghiệp vụ, kỹ thuật hay vận hành?
4. **Đổi định nghĩa.** Định nghĩa mới làm số tử vong giảm. Bạn công bố thay đổi này thế nào để không ai nghĩ con số bị “làm đẹp”?
5. **Ai ký?** Theo bốn tầng của Ngày 2, định nghĩa một con số dùng chung cho cả nước thuộc tầng nào? Ở CaseCo, định nghĩa “chuyến hoàn thành” thuộc tầng nào, ai ký?
6. **CaseCo.** Viết một định nghĩa “chuyến hoàn thành” cả ba khối chấp nhận được, hoặc lập luận vì sao CaseCo nên giữ hai thuật ngữ khác tên.

### Câu hỏi suy nghĩ (cá nhân, sau giờ học)

- Ở nơi bạn làm, có con số nào mọi người cùng gọi một tên nhưng mỗi phòng tính một kiểu? Bạn phát hiện ra bằng cách nào?
- Lần gần nhất một định nghĩa thay đổi, ai được báo, ai không được báo?
- Một định nghĩa “đúng” có tồn tại không, hay chỉ có định nghĩa phù hợp với một quyết định cụ thể?

---

Nguồn đầy đủ: [nguon.md](nguon.md). So sánh ba ca: [xuyen-ba-ca.md](xuyen-ba-ca.md).
