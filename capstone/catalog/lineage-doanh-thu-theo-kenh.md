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


## Phân tích tác động

Nếu `thanh_toan` đổi, theo lineage của nhóm, các bộ dữ liệu bị ảnh hưởng: stg_thanh_toan, doanh_thu_theo_kenh, dashboard_doanh_thu, phan_bo_ngan_sach.

Người phải được báo trước: Trưởng khối Tài chính; Steward dữ liệu doanh thu; Trưởng nhóm Phân tích kinh doanh; Trưởng Marketing.

## Kết quả của mảng kỹ thuật

-

## So với lineage tự động

> Sau khi chạy `python3 scripts/lineage.py --ghi`, ghi ít nhất một điểm khác giữa sơ đồ vẽ tay ở trên
> và `lineage-tu-dong.md`, và vì sao công cụ không thấy (hoặc vì sao nhóm vẽ sai).

- Sơ đồ vẽ tay có cạnh su_kien_ung_dung --> chuyen_di, còn lineage-tu-dong.md không có cạnh này. Lý do: scripts/lineage.py chỉ quét các câu lệnh SELECT/JOIN trong thư mục du-lieu/sql/ (bắt đầu từ chuyen_di và thanh_toan), còn bước chuyển đổi từ nhật ký sự kiện ứng dụng sang bảng chuyen_di được thực hiện bởi dịch vụ backend của ứng dụng đặt xe nên công cụ đọc SQL không nhìn thấy
