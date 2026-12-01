# Ca 2 · Citigroup: hàng nghìn báo cáo, không ai thấy đường đi của dữ liệu

> Ca thật, dựng lại từ nguồn công khai (link ngay trong bài). Một số nguồn kể kết cục: đọc phần **Bối cảnh** trước buổi học, đọc nguồn sau. Câu hỏi thảo luận dùng trong ca; câu hỏi suy nghĩ để bạn tự nghĩ, không nộp. Kiểm nhanh sau ca: `ngay-03/ca-2-lineage.md`.

**Mục tiêu học tập.** Sau ca này, học viên:

- phân biệt được catalog (dữ liệu nào, ở đâu, của ai) với lineage (dữ liệu đi qua những bước nào);
- dùng lineage để phân tích tác động: một lỗi ở nguồn chạm tới những báo cáo nào;
- chọn được điểm bắt đầu cho một chương trình catalog và lineage khi không thể làm hết một lúc.

### Tình huống mở đầu

Ngày 10/7/2024. Hai cơ quan quản lý ngân hàng Mỹ cùng phạt Citigroup tổng cộng khoảng 135,6 triệu USD, vì ngân hàng chưa khắc phục đủ các vấn đề về quản lý chất lượng dữ liệu đã bị chỉ ra từ năm 2020 ([Cục Dự trữ Liên bang Mỹ](https://www.federalreserve.gov/newsevents/pressreleases/enforcement20240710a.htm)). Đây là lần phạt thứ hai: năm 2020, ngân hàng đã nộp 400 triệu USD ([PBS, theo AP](https://www.pbs.org/newshour/economy/federal-regulators-fine-citigroup-136-million-for-taking-too-long-to-fix-internal-control-issues)).

Giả sử bạn vừa được giao điều hành chương trình dữ liệu của ngân hàng. Bạn có 30 ngày để nộp cho cơ quan quản lý một kế hoạch nguồn lực, và vài năm để chứng minh kế hoạch đó chạy được.

### Bối cảnh: một ngân hàng ghép từ nhiều ngân hàng

Giám đốc tài chính của Citi giải thích rằng ngân hàng được xây qua rất nhiều thương vụ mua lại, và chưa bao giờ tích hợp hết hệ thống, vận hành và công nghệ của các đơn vị đó ([CFO Dive](https://www.cfodive.com/news/citi-cfo-mason-data-regulatory-reporting-transformation/735153)). Tổng giám đốc gọi đó là hàng chục năm đầu tư thiếu, với các nền tảng công nghệ phân mảnh ([Banking Dive](https://www.bankingdive.com/news/citi-data-modernization-federal-reserve-occ-fraser-mason/721333/)).

Một ngân hàng cỡ này phải nộp hàng nghìn báo cáo bắt buộc cho cơ quan quản lý, và theo giám đốc tài chính, phần việc chính là làm các báo cáo đó đúng và đúng hạn hơn ([CFO Dive](https://www.cfodive.com/news/citi-cfo-mason-data-regulatory-reporting-transformation/735153)). Ông nói rõ vấn đề nằm ở dữ liệu cho báo cáo quản lý, tách biệt với dữ liệu khách hàng và dữ liệu báo cáo tài chính ([CFO Dive](https://gcp.cfodive.com/news/citi-cfo-mason-data-regulatory-reporting-transformation/735153)).

### Diễn biến

**Năm 2020.** Ngày 7/10/2020, Văn phòng Quản lý Tiền tệ (OCC) ban hành lệnh buộc Citibank khắc phục thiếu sót trong quản trị rủi ro, kiểm soát nội bộ và quản trị dữ liệu, kèm khoản phạt 400 triệu USD ([Citigroup, hồ sơ 8-K](https://www.sec.gov/Archives/edgar/data/831001/000110465924079001/c-20240710xex99d2.htm)). Lệnh song song của Cục Dự trữ Liên bang yêu cầu Citigroup nộp kế hoạch nâng cấp chương trình quản lý chất lượng dữ liệu, kể cả quản trị dữ liệu, và duy trì các kiểm soát bù trừ cho tới khi hệ thống đích chạy đúng ([Cục Dự trữ Liên bang Mỹ](https://federalreserve.gov/newsevents/pressreleases/files/enf20240710a1.pdf)).

**Năm 2023.** Một đợt kiểm tra của Ngân hàng Dự trữ Liên bang New York thấy Citigroup vẫn còn thiếu sót trong quản lý chất lượng dữ liệu, và các kiểm soát bù trừ không hiệu quả ([Cục Dự trữ Liên bang Mỹ](https://federalreserve.gov/newsevents/pressreleases/files/enf20240710a1.pdf)).

**Tháng 7/2024.** OCC phạt thêm 75 triệu USD, nêu hai lý do: vi phạm lệnh năm 2020, và việc ngân hàng không có quy trình theo dõi tác động của các vấn đề chất lượng dữ liệu lên báo cáo cho cơ quan quản lý ([OCC](https://occ.treas.gov/news-issuances/news-releases/2024/nr-occ-2024-76.html)). Lệnh sửa đổi yêu cầu ngân hàng nộp một kế hoạch rà soát nguồn lực trong 30 ngày ([Citigroup, 8-K](https://citigroup.com/rcs/citigpa/storage/public/Citigroup-Inc-8-k-07102024.pdf)), và rà soát hằng quý để bảo đảm đủ nguồn lực cho các mốc khắc phục ([PYMNTS](https://www.pymnts.com/?p=3324894)).

**Tiền không phải là vấn đề.** Năm 2023, Citi chi khoảng 12 tỷ USD cho công nghệ, và khoảng 2,9 tỷ USD riêng cho chương trình chuyển đổi, gồm hạ tầng, nền tảng, ứng dụng và dữ liệu ([CIO Dive](https://www.ciodive.com/news/citi-bank-modernization-generative-ai-coding-assistant/737624/)).

### Điểm quyết định

Câu cơ quan quản lý hỏi rất cụ thể: khi một dữ liệu có vấn đề, ngân hàng có biết báo cáo bắt buộc nào bị ảnh hưởng không? Bạn có ba hướng cho kế hoạch 30 ngày:

- **Hướng A · Từ dưới lên.** Lập catalog cho toàn bộ hệ thống và bộ dữ liệu, rồi vẽ lineage cho tất cả. Đầy đủ, nhưng nhiều năm mới thấy kết quả ở báo cáo.
- **Hướng B · Từ trên xuống.** Bắt đầu từ các báo cáo bắt buộc quan trọng nhất, chọn ra các phần tử dữ liệu trọng yếu (CDE) của chúng, truy lineage ngược về nguồn, đặt kiểm soát ở từng bước chuyển đổi.
- **Hướng C · Bù trừ trước.** Tăng người đối soát thủ công cho các báo cáo trong lúc chờ thay hệ thống. Nhanh, nhưng chính kiểm soát bù trừ đã bị chê là không hiệu quả.

### Phụ lục 1 · Dòng thời gian

| Thời điểm | Sự kiện |
| --- | --- |
| 7/10/2020 | OCC và Cục Dự trữ Liên bang ban hành lệnh; Citibank nộp phạt 400 triệu USD |
| 2023 | Kiểm tra của Ngân hàng Dự trữ Liên bang New York: thiếu sót vẫn còn, kiểm soát bù trừ không hiệu quả |
| 10/7/2024 | Phạt thêm 60,6 triệu USD (Cục Dự trữ Liên bang) và 75 triệu USD (OCC); kế hoạch nguồn lực trong 30 ngày |

### Phụ lục 2 · Catalog và lineage trả lời hai câu hỏi khác nhau

|  | Catalog | Lineage |
| --- | --- | --- |
| Trả lời câu | Có dữ liệu gì, ở đâu, của ai, nghĩa là gì | Dữ liệu đi qua những bước nào, bị đổi ở đâu |
| Đơn vị | Bộ dữ liệu, bảng, cột, thuật ngữ | Cạnh nối giữa hai bộ dữ liệu, kèm phép biến đổi |
| Câu hỏi của OCC cần | Bảng nào chứa dữ liệu bị lỗi, ai là owner | Báo cáo nào nằm phía sau bảng đó |
| Mức chi tiết | Bảng, cột | Mức bảng trước; mức cột cho CDE |

### Phụ lục 3 · Ở CaseCo: doanh thu một kênh “giảm” 18%

Ví dụ hư cấu, đã gặp ở Ngày 1. Con số doanh thu theo kênh đi qua năm bước:

| Bước | Bộ dữ liệu | Ai chạy | Phép biến đổi |
| --- | --- | --- | --- |
| 1 | Nhật ký sự kiện ứng dụng | Đội ứng dụng đặt xe | Ghi sự kiện đặt, nhận, kết thúc chuyến |
| 2 | Bảng dữ liệu chuyến đi | Data Engineering | Gộp sự kiện thành một dòng mỗi chuyến, gắn giá cước |
| 3 | Bảng thanh toán | Hệ thống thanh toán | Số tiền thu thật, hoàn tiền, kênh bán |
| 4 | Bảng doanh thu theo kênh | Data Engineering chạy, nhóm Phân tích kinh doanh viết cách tổng hợp | Ghép chuyến với thanh toán, đổi đơn vị tiền, cộng theo kênh và ngày |
| 5 | Dashboard doanh thu | Nhóm Phân tích kinh doanh | Ban điều hành và Marketing đọc |

Lỗi đơn vị tiền xảy ra ở bước 4. Ba nhóm được hỏi đều trả lời “không phải việc của tôi”.

### Câu hỏi chuẩn bị (cá nhân, trước giờ học)

1. Đọc lại lý do phạt của OCC năm 2024. Để có “quy trình theo dõi tác động của vấn đề chất lượng dữ liệu lên báo cáo”, ngân hàng cần những tài liệu nào?
2. Vì sao một ngân hàng chi hàng tỷ USD mỗi năm cho công nghệ vẫn không trả lời được câu hỏi đó?
3. Với Phụ lục 3: nếu CaseCo có lineage của bảng doanh thu theo kênh, lỗi 18% sẽ được tìm ra nhanh hơn ở bước nào, và bởi ai?

### Câu hỏi thảo luận trên lớp (theo thứ tự)

1. **Bỏ phiếu.** Hướng A, B hay C cho kế hoạch 30 ngày?
2. **Catalog hay lineage?** Câu hỏi của OCC cần cái nào trước? Dùng Phụ lục 2.
3. **Phạm vi.** Nếu chọn hướng B, bạn chọn những báo cáo nào trước, và tiêu chí nào để gọi một phần tử dữ liệu là “trọng yếu”?
4. **Owner của lineage.** Lineage của một báo cáo nằm qua năm hệ thống do năm nhóm chạy. Ai là owner của lineage đó? Nối với bốn tầng của Ngày 2.
5. **Bằng chứng.** Sáu tháng sau, bạn đưa cho cơ quan quản lý bằng chứng gì để chứng minh lineage đúng và còn đúng?
6. **CaseCo.** Vẽ lineage của bảng doanh thu theo kênh từ Phụ lục 3. Đánh dấu bước có thể làm con số thay đổi, và ghi tên người phải được báo khi bước đó đổi.

### Câu hỏi suy nghĩ (cá nhân, sau giờ học)

- Nếu sếp bạn hỏi “con số này từ đâu ra?” về một dashboard bạn đang dùng, bạn mất bao lâu để trả lời?
- Ở nơi bạn làm, có báo cáo nào đi qua tay nhiều nhóm mà không nhóm nào thấy hết đường đi không?
- Kiểm soát bù trừ bằng tay có lúc là lựa chọn đúng không? Khi nào nó trở thành cái bẫy?

---

Nguồn đầy đủ: [nguon.md](nguon.md). So sánh ba ca: [xuyen-ba-ca.md](xuyen-ba-ca.md).
