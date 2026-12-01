# Handout 04 · Mục catalog và điểm ưu tiên

> Dùng ở phần 1:05–1:30 và trong lab. Khung "tìm thấy, hiểu đúng, tin được" là cách gói gọn của bài này; các trường mục catalog diễn giải theo DAMA-DMBOK2 và đặc tả catalog của NDMO (Ả Rập Xê Út) và QDKC (Qatar).

## 1. Một mục catalog cần trả lời ba câu

| Câu hỏi của người dùng | Trường trong `ngay-03/catalog.yaml` |
|---|---|
| **Tìm thấy**: bảng nào chứa thứ tôi cần? | `name`, `business_description`, `glossary_terms` |
| **Hiểu đúng**: một dòng là gì, tính gì không tính gì? | `business_description`, `glossary_terms`, `source_system` |
| **Tin được**: ai chịu trách nhiệm, có được dùng không, có nhạy cảm không? | `owner`, `steward`, `classification_label`, `trust_status`, `description_source`, `last_updated` |

Mô tả tốt nói **một dòng là gì** và **bẫy hay gặp**. Ví dụ cho `trips`: "Một dòng là một chuyến đặt qua app, kể cả chuyến hủy và no_show. Doanh thu chỉ tính `status='completed'`." Mô tả kém: "Bảng chứa dữ liệu chuyến đi."

## 2. Owner, steward, custodian

| Vai | Là ai | Quyết định gì | Ví dụ ở CaseCo |
|---|---|---|---|
| **Owner** (accountable) | Lãnh đạo nghiệp vụ của miền | Định nghĩa đúng là gì; ai được truy cập; chấp nhận rủi ro | COO cho `trips`, CFO-OFFICE cho `fct_revenue_daily` |
| **Steward** | Người nghiệp vụ giữ dữ liệu hằng ngày | Duyệt mô tả, xử lý câu hỏi, theo dõi chất lượng | FIN-STEWARD |
| **Custodian** | Đội kỹ thuật vận hành | Lưu trữ, sao lưu, phân quyền theo quyết định của owner | DE-LEAD, đội nền tảng |

Lỗi hay gặp: ghi owner là người tạo bảng (DE-LEAD) hay người dùng nhiều nhất (BI-01). Owner phải lấy từ RACI theo miền (`data/raci_mau_n2.csv`).

## 3. Điểm ưu tiên

Không ai catalog hóa 3.000 bảng cùng lúc. Chấm bốn thành phần, mỗi thành phần 0–3, tổng 0–12.

| Thành phần | Nguồn trong `data/` | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|
| **Truy vấn** (mỗi tuần = `queries_4w / 4`) | `query_log` | < 20 | 20–59 | 60–149 | ≥ 150 |
| **Báo cáo** dùng bảng | `bao_cao_dieu_hanh` | 0 | 1 | 2–3 | ≥ 4 |
| **Dữ liệu cá nhân** | cột của bảng | không có ID người | chỉ có mã nội bộ (customer_id, driver_id, vehicle_id) | có dữ liệu cá nhân cơ bản (họ tên, SĐT, email, địa chỉ, ngày sinh) | có dữ liệu cá nhân nhạy cảm hoặc định danh mạnh (số CCCD, ảnh CCCD, vết GPS, điểm tín dụng, mẫu khuôn mặt) |
| **Mô hình / agent** đọc bảng | `mo_hinh_va_agent` | 0 | 1 | 2–3 | ≥ 4 |

Xếp hạng: tổng giảm dần; hòa thì truy vấn giảm dần; vẫn hòa thì tên bảng A→Z.

> **Ngưỡng là lựa chọn của bài học, không phải chuẩn.** Nhóm được đổi ngưỡng nếu ghi lý do trong `lab-catalog.md` mục 1. Điều không được đổi: mỗi điểm phải truy về một con số trong `data/`.

**Điểm cao không có nghĩa là bảng tốt.** Có bảng điểm cao vì nhiều người dùng sai (bảng tự phát trình HĐQT), có bảng điểm cao mà gần như không có nội dung nghiệp vụ (bảng lịch). Phần "Ba bảng cần bàn" trong lab yêu cầu nhóm nói rõ xử lý những bảng như vậy.

## 4. Nhãn phân loại

| Nhãn | Dùng khi | Ví dụ loại dữ liệu |
|---|---|---|
| `public` | Công bố được | Danh mục quận, lịch |
| `internal` | Nội bộ, lộ ra ít hại | Số chuyến tổng theo thành phố |
| `confidential` | Lộ ra hại kinh doanh hoặc có mã định danh người | Doanh thu chi tiết, bảng có customer_id |
| `restricted` | Dữ liệu cá nhân, đặc biệt nhạy cảm | CCCD, GPS, điểm tín dụng |

Quy tắc của lab: bảng có tên, số giấy tờ, điện thoại, email, địa chỉ, GPS hoặc khuôn mặt (mức 2–3) **phải vào catalog** và **không được** `public` hay `internal`. Bảng chỉ có mã định danh nội bộ (mức 1, ví dụ `customer_id`) thì nhóm tự chọn nhãn và ghi lý do vào mô tả. Nhãn ở Ngày 3 là **sơ bộ**; Ngày 6 sẽ đối chiếu với luật bảo vệ dữ liệu cá nhân.

## 5. Trạng thái tin cậy

| `trust_status` | Nghĩa | Khi nào |
|---|---|---|
| `certified` | Owner xác nhận là nguồn chuẩn cho một thuật ngữ | Mỗi thuật ngữ chính chỉ nên có **một** bảng certified |
| `in_review` | Đang được steward duyệt | Đã có owner, mô tả còn chờ |
| `unverified` | Chưa ai xác nhận | Mặc định cho bảng mới quét |
| `deprecated` | Không dùng nữa, ghi thay bằng bảng nào | Bảng trùng, bảng tự phát đã có thay thế |

Một catalog có năm bảng "doanh thu" đều `certified` tệ hơn không có catalog: nó tạo ra niềm tin sai.
