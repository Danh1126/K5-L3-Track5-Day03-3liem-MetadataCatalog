# Handout 01 · Hồ sơ CaseCo (Ngày 3)

> **Ví dụ hư cấu.** CaseCo là công ty giả lập; mọi tên, số liệu trong tờ này và trong `data/` là hư cấu.

Ngày 1 bạn đã vẽ bản đồ vai trò cho từng bảng. Ngày 2 bạn đã dựng hội đồng dữ liệu và bảng RACI theo miền (`data/raci_mau_n2.csv`). Ngày 3 hỏi câu tiếp theo:

> **CaseCo có 3.000 bảng. Một nhà phân tích mới mất hai tuần để tìm đúng bảng doanh thu. Vì sao?**

## Tình hình hôm nay

- Kho dữ liệu có khoảng 3.000 bảng. Lab dùng **30 bảng nghiệp vụ** đại diện, đủ các tầng: nguồn (`trips`, `customers`…), staging (`stg_*`), mô hình báo cáo (`dim_*`, `fct_*`), bảng tự phát (`rev_final`, `rev_final_v2`, `revenue_new_DO_NOT_USE`) và danh mục (`ref_*`).
- Có một "catalog" là bảng tính do đội Data Engineering giữ (`data/catalog_hien_trang.csv`): 30 dòng, nhiều ô trống, vài owner là DE-LEAD hay BI-01.
- Có **13 báo cáo điều hành** (`data/bao_cao_dieu_hanh.csv`) và **4 mô hình hoặc agent** (`data/mo_hinh_va_agent.csv`) đang đọc các bảng này.
- Có nhật ký **9.000 truy vấn trong 4 tuần** (`data/query_log.csv`).
- Có 15 dòng glossary nháp (`ngay-03/glossary.csv`) gom từ các báo cáo. Chưa ai làm owner.

## Ba triệu chứng

1. **Mười bốn bảng tên có chữ "doanh thu".** BC01 trình CEO đọc `fct_revenue_daily`. BC02 trình HĐQT đọc `rev_final_v2`. Hai con số lệch nhau mỗi tuần và không ai giải thích được vì sao.
2. **"Khách hàng active" có hai nghĩa.** Marketing (BC07) đếm người đăng nhập trong 90 ngày. Rủi ro (BC08) đếm người có giao dịch trong 30 ngày. Cả hai đều gọi là "khách hàng active" trong slide.
3. **Agent hỏi đáp dữ liệu sắp lên.** Ban điều hành muốn một agent trả lời "doanh thu tuần trước là bao nhiêu?". Agent sẽ chọn bảng theo tên và mô tả. Người mới mất hai tuần; agent sẽ trả lời sai trong hai giây.

## Việc của nhóm chiều nay

Bạn là nhóm khởi động chương trình catalog. Ngân sách chỉ đủ catalog hóa kỹ **20 bảng** trong đợt đầu. Nhóm phải:

1. chấm điểm ưu tiên 30 bảng và chọn 20 bảng có lý do truy được;
2. viết 20 mục catalog có owner nghiệp vụ, nhãn, trạng thái tin cậy;
3. viết glossary ≥15 thuật ngữ, giải quyết các xung đột;
4. đo độ phủ metadata trước và sau, ghi baseline vào charter;
5. cho cặp khác viết SQL từ định nghĩa của mình để kiểm xem định nghĩa có đủ rõ.

Chi tiết từng bước: [trang lab](../lab/lab-ngay-3.html).

## Vai trò dùng hôm nay (từ RACI Ngày 2)

| Miền | Owner (accountable) | Steward |
|---|---|---|
| Vận hành | COO | OPS-STEWARD |
| Khách hàng | CDO | CRM-STEWARD |
| Tài chính | CFO-OFFICE | FIN-STEWARD |
| Tín dụng | CRO | CREDIT-STEWARD |
| Chăm sóc khách hàng | CSKH-LEAD | CSKH-STEWARD |
| An toàn | COO | SAFETY-STEWARD |
| Dùng chung | COO | OPS-STEWARD |
| Pipeline và nền tảng dữ liệu | CDO | DE-STEWARD |

DE-LEAD, BI-01, FPA-LEAD, các analyst là người **dùng hoặc giữ kỹ thuật** (custodian, consumer). Họ có thể là người được hỏi ý kiến, không phải owner.
