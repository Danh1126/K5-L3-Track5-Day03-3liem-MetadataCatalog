# Lineage · Doanh thu theo kênh

> Ví dụ hư cấu ở CaseCo. Owner của lineage này là owner của bảng doanh thu theo kênh (ghi trong `README.md`). Vẽ tay ở Lab 3, rồi so với `lineage-tu-dong.md` do `scripts/lineage.py --ghi` sinh ra.

Mọi tên trong sơ đồ phải có một dòng trong catalog (`README.md`).

```mermaid
flowchart LR
    su_kien_ung_dung --> chuyen_di
    chuyen_di --> stg_chuyen_di
    thanh_toan --> stg_thanh_toan
    stg_chuyen_di --> doanh_thu_theo_kenh
    stg_thanh_toan --> doanh_thu_theo_kenh
    doanh_thu_theo_kenh --> dashboard_doanh_thu
    dashboard_doanh_thu --> phan_bo_ngan_sach
```

| Bước | Bộ dữ liệu | Phép biến đổi | Có thể làm đổi con số? | Đổi thì ai phải được báo |
| --- | --- | --- | --- | --- |
| 1 | su_kien_ung_dung | Chuyển tiếp, không làm đổi con số | Không | Không áp dụng |
| 2 | chuyen_di | Chuyển tiếp, không làm đổi con số | Không | Không áp dụng |
| 3 | thanh_toan | Chuyển tiếp, không làm đổi con số | Không | Không áp dụng |
| 4 | stg_chuyen_di | Lọc giữ lại các chuyến có trạng thái hoàn thành | Có | Trưởng khối Tài chính, Trưởng Marketing, Trưởng nhóm Phân tích kinh doanh, Steward dữ liệu doanh thu |
| 5 | stg_thanh_toan | Lọc giao dịch thanh toán thành công | Có | Trưởng khối Tài chính, Trưởng Marketing, Trưởng nhóm Phân tích kinh doanh, Steward dữ liệu doanh thu |
| 6 | doanh_thu_theo_kenh | Ghép chuyến hoàn thành với thanh toán và cộng tổng doanh thu theo kênh | Có | Trưởng khối Tài chính, Trưởng Marketing, Trưởng nhóm Phân tích kinh doanh, Steward dữ liệu doanh thu |
| 7 | dashboard_doanh_thu | Gom nhóm doanh thu theo tuần và tính phần trăm biến động | Có | Trưởng khối Tài chính, Trưởng Marketing, Trưởng nhóm Phân tích kinh doanh, Steward dữ liệu doanh thu |
| 8 | phan_bo_ngan_sach | Tính tỷ trọng doanh thu từng kênh để phân bổ ngân sách Marketing | Có | Trưởng khối Tài chính, Trưởng Marketing, Trưởng nhóm Phân tích kinh doanh, Steward dữ liệu doanh thu |

## Phân tích tác động

Nếu `thanh_toan` đổi, theo lineage của nhóm, các bộ dữ liệu bị ảnh hưởng: `stg_thanh_toan`, `doanh_thu_theo_kenh`, `dashboard_doanh_thu`, `phan_bo_ngan_sach`.

Người phải được báo trước: Trưởng khối Tài chính, Trưởng Marketing, Trưởng nhóm Phân tích kinh doanh, Steward dữ liệu doanh thu.

## Kết quả của mảng kỹ thuật

- Kênh doanh_nghiep (-18,4%) là dao động thật do số chuyến giảm tương ứng (205 xuống 172). Kênh doi_tac (-18,9%) là lỗi dữ liệu vì số chuyến tăng (280 lên 294) nhưng cột don_vi_tien trong bảng thanh_toan bị ghi sai đơn vị (nghìn đồng thay vì đồng) khiến pipeline 02/03 cộng thiếu 1000 lần.

## So với lineage tự động

> Sau khi chạy `python3 scripts/lineage.py --ghi`, ghi ít nhất một điểm khác giữa sơ đồ vẽ tay ở trên
> và `lineage-tu-dong.md`, và vì sao công cụ không thấy (hoặc vì sao nhóm vẽ sai).

- Sơ đồ vẽ tay có cạnh su_kien_ung_dung -> chuyen_di, còn lineage-tu-dong.md không có do scripts/lineage.py chỉ đọc các file SQL từ chuyen_di và thanh_toan trở đi, không đọc code backend của ứng dụng.
