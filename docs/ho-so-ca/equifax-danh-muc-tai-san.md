# Ca · Equifax 2017: không biết mình có gì thì không vá được

> Dùng ở phần 1:10–1:30. Ngày 2 đã đọc ca này dưới góc bốn tầng quy tắc ([repo Ngày 2](https://github.com/VinUni-AI20k/K5-L3-Track5-Day02-GovernanceCouncil)). Hôm nay chỉ đọc một sợi: **danh mục tài sản**.

## Ba sự kiện, một gốc

- Ngày 9/3/2017, một email yêu cầu vá Apache Struts được gửi tới hơn 400 người. Hệ thống ACIS vẫn không được vá. Báo cáo Hạ viện Mỹ ghi nhận công ty **không xác định được hệ thống nào cần vá**.
- Trong 76 ngày (13/5 đến 30/7/2017), kẻ tấn công truy cập **48 cơ sở dữ liệu**, gửi khoảng **9.000 truy vấn**. Công ty không biết cơ sở dữ liệu nào chứa thông tin cá nhân chưa mã hóa.
- Hơn **300 chứng chỉ** hết hạn mà không ai theo dõi, trong đó chứng chỉ của thiết bị giám sát ACIS đã hết hạn 19 tháng.

**Nguồn.** Ủy ban Giám sát và Cải cách Chính phủ, Hạ viện Mỹ, *The Equifax Data Breach*, 12/2018 (https://oversight.house.gov/wp-content/uploads/2018/12/Equifax-Report.pdf); tóm tắt (https://oversight.house.gov/report/committee-releases-report-revealing-new-information-on-equifax-data-breach).

## Đọc dưới góc catalog

Một catalog tối thiểu trả lời ba câu cho mỗi tài sản: **có gì** (tên, hệ thống, chạy trên nền nào), **của ai** (owner, steward), **nhạy cảm đến đâu** (nhãn phân loại, có dữ liệu cá nhân không). Thiếu câu thứ nhất thì lệnh vá không biết gửi đến đâu. Thiếu câu thứ hai thì email gửi 400 người mà không ai chịu trách nhiệm xác nhận. Thiếu câu thứ ba thì không biết 48 cơ sở dữ liệu kia cái nào cần bảo vệ trước.

## Câu hỏi trên lớp

1. Nếu Equifax có catalog với ba trường "nền tảng chạy", "owner", "nhãn", email ngày 9/3 sẽ khác thế nào? Gửi cho ai?
2. Vì sao lab hôm nay bắt **mọi bảng có dữ liệu cá nhân phải vào top 20**, dù có bảng ít truy vấn?
3. Một catalog chỉ có tên bảng (metadata kỹ thuật) mà không có owner và nhãn thì giúp được gì trong ca này, và không giúp được gì?
