# Rubric · Track 5 · Ngày 3

Ba phần được chấm: **lab catalog và glossary theo nhóm (100 điểm)**, **reflection cá nhân (100 điểm)** và **phiếu ra lớp cá nhân (0/1/2 mỗi câu)**. Phần tự soát trên [trang lab](docs/lab/lab-ngay-3.html) chỉ để nhóm tự kiểm; điểm chính thức theo trang này.

## Lab · Catalog hóa 20 bảng và glossary (theo nhóm · 100 điểm)

6 tiêu chí, mỗi tiêu chí 3 mức: **Đạt** (đủ điểm), **Một phần** (khoảng nửa số điểm), **Chưa có** (0). Chấm trên các tệp trong `ngay-03/` và mục "Glossary & catalog" của charter trên nhánh `main` của fork nhóm, tại commit cuối cùng trước hạn.

| Tiêu chí | Điểm | Đạt | Một phần | Chưa có |
|---|---|---|---|---|
| Điểm ưu tiên truy được | 15 | 20 bảng có đủ 4 điểm thành phần, mỗi điểm truy được về query log, báo cáo, cột dữ liệu cá nhân, mô hình; ngưỡng ghi rõ; mọi bảng có dữ liệu cá nhân mức 3 nằm trong 20 bảng; bảng mức 2 ngoài 20 bảng vẫn có mục trong catalog (15) | Có bảng điểm nhưng một vài điểm không truy được, hoặc thiếu ngưỡng (8) | Chọn 20 bảng theo cảm giác, không có điểm (0) |
| Catalog | 25 | 20 mục; owner là chức danh nghiệp vụ đúng miền (không DE, không BI, không steward); nhãn đúng mức với bảng chứa dữ liệu cá nhân; trust_status dùng có lý do (bảng chuẩn `certified`, bảng bị thay `deprecated`); mô tả nói bảng dùng để làm gì, một dòng ứng với gì (25) | Đủ 20 mục nhưng 3–5 mục sai owner hoặc nhãn, hoặc mô tả chỉ nhắc lại tên bảng (13) | Dưới 15 mục, hoặc owner phần lớn là DE/BI/steward (0) |
| Glossary | 25 | ≥15 thuật ngữ; ba cặp xung đột (doanh thu, khách hàng active, chuyến hoàn thành) đã giải quyết bằng tách tên hoặc chốt một nghĩa và cho nghĩa kia `retired`; mỗi thuật ngữ có công thức, owner nghiệp vụ, steward, cột liên kết có thật và ít nhất một ca biên (25) | Đủ số thuật ngữ nhưng còn một cặp xung đột, hoặc nhiều định nghĩa vẫn mơ hồ (13) | Còn hai cặp xung đột trở lên, hoặc định nghĩa phần lớn vòng tròn (0) |
| KPI độ phủ và baseline | 15 | SQL chạy được, tính riêng owner / mô tả / nhãn và gộp "đủ cả ba", trên 30 bảng và trên top 20; baseline có ngày được ghi vào charter cùng mục tiêu 90 ngày và một chỉ số chất lượng đi kèm (15) | Tính đúng nhưng chỉ có số gộp, hoặc chưa ghi vào charter (8) | Không có SQL, hoặc con số không tái tạo được (0) |
| Peer review | 10 | 3 định nghĩa có SQL do cặp kia viết, kết quả hai bên được so, định nghĩa không khớp đã được sửa và ghi sửa gì (10) | Có SQL nhưng không so kết quả hoặc không sửa (5) | Không làm (0) |
| Ba bảng cần bàn | 10 | Quyết định cho `rev_final_v2`, `dim_date`, `revenue_new_DO_NOT_USE` dựa trên số liệu (truy vấn, báo cáo, nội dung nghiệp vụ) và nhất quán với catalog (10) | Có quyết định nhưng thiếu số liệu, hoặc mâu thuẫn với catalog (5) | Bỏ trống (0) |
| **Tổng** | **100** | | | |

Mức tham khảo: **85–100** vững · **70–84** đạt · **50–69** cần củng cố · **dưới 50** chưa đạt.

> [!NOTE]
> Kiểm tra tự động (`L.check_submission('.')`) chỉ soát hình thức: tệp có đủ, tên bảng và cột có thật, owner không phải custodian, nhãn bảng cá nhân không quá thấp, SQL chạy được. Qua kiểm tra không có nghĩa là owner đúng miền hay định nghĩa đủ rõ; ngược lại, bài chưa qua kiểm tra thì chưa được chấm.

### Ví dụ tính điểm

Một nhóm có bảng điểm đủ 4 thành phần nhưng không ghi ngưỡng (8); catalog 20 mục, owner đều đúng, nhãn đúng, nhưng `rev_final_v2` để `certified` trong khi bảng chuẩn là `fct_revenue_daily` (vẫn Đạt vì có lý do ghi rõ ở mục 2: 25); glossary còn để hai dòng "Khách hàng active" (13); KPI đúng nhưng chưa ghi mục tiêu 90 ngày vào charter (8); peer review đủ và có sửa (10); ba bảng cần bàn có số liệu (10): **74/100**, mức đạt.

## Reflection cá nhân (100 điểm)

Làm một mình, tối đa 300 chữ, nộp trên LMS mục "Reflection Ngày 3" trước 23:59 cùng ngày. Đề đầy đủ: [handout 08](docs/handouts/08-exit-ticket-va-reflection.md#reflection-cá-nhân).

| Phần | Điểm | Đạt | Một phần | Chưa có |
|---|---|---|---|---|
| (1) Diễn biến | 20 | Nêu một quyết định nhóm tranh luận (owner, nhãn, bảng chuẩn hay định nghĩa) và lập luận thắng, có chi tiết cụ thể (20) | Kể chung chung (10) | Bỏ trống (0) |
| (2) Peer review | 25 | Dẫn một định nghĩa cặp kia viết SQL ra kết quả khác, chỉ đúng chữ nào gây hiểu khác và đã sửa thành gì (25) | Nêu là có lệch nhưng không chỉ ra chữ gây lệch (13) | Không nhắc (0) |
| (3a) Một thuật ngữ thật | 25 | Một thuật ngữ ở nơi bạn làm (hoặc CaseCo) đang được hiểu hai cách; viết định nghĩa một câu, công thức, owner là một chức danh, một ca biên (25) | Thiếu công thức hoặc ca biên (13) | Thuật ngữ mơ hồ, không có owner (0) |
| (3b) Một chỉ số chất lượng metadata | 20 | Một chỉ số đi kèm "% có mô tả" để chống Goodhart: đo gì, ai đo, bao lâu một lần (20) | Có ý nhưng không đo được (10) | Không có (0) |
| (4) Bỏ phiếu lại | 10 | Giữ hoặc đổi phiếu "Có data catalog rồi thì không cần glossary", dẫn một chi tiết từ lab hoặc ca Mars Climate Orbiter / Equifax (10) | Nêu lựa chọn, không dẫn chi tiết (5) | Bỏ trống (0) |
| **Tổng** | **100** | | | |

## Phiếu ra lớp (cá nhân · 5 phút · trên LMS)

Hai câu, mỗi câu chấm 0/1/2.

> 1. Golden record là gì? Cho một ví dụ ở CaseCo.
> 2. Một data contract tối thiểu gồm những phần nào?

| Điểm | Câu 1 | Câu 2 |
|---|---|---|
| 2 | Bản ghi chủ hợp nhất cho một thực thể (ví dụ một khách hàng) sau khi khớp và chọn giá trị từ nhiều nguồn; ví dụ đúng (app, CRM, tín dụng) | Nêu đủ 5: schema, ngữ nghĩa gắn glossary, SLA chất lượng hoặc độ tươi, owner hai phía, quy tắc đổi phiên bản |
| 1 | Đúng ý "bản chuẩn" nhưng không nói khớp/hợp nhất, hoặc thiếu ví dụ | Nêu 3–4 phần |
| 0 | Nhầm với bản sao lưu hay bảng mới nhất, hoặc bỏ trống | Dưới 3 phần |
