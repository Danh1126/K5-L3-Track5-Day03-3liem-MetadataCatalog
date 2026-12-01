# Handout 01 · Hồ sơ CaseCo, Ngày 3

> Ví dụ hư cấu ở CaseCo. Mọi tên người, mã tài xế, số điện thoại và tài khoản trong `du-lieu/` là dữ liệu giả lập.

## Chuyện gì đang xảy ra

Thứ Hai đầu tháng 12/2026. Dashboard doanh thu theo kênh báo **kênh đối tác giảm gần 19%** trong tuần bắt đầu 23/11. Marketing chia ngân sách tuần tới theo tỷ trọng doanh thu từng kênh (`phan_bo_ngan_sach`), nên nếu không ai lên tiếng, kênh đối tác sẽ bị cắt ngân sách vào thứ Tư.

Cùng lúc, ba khối báo ba con số "chuyến hoàn thành" cho cùng bốn tuần: Vận hành **5.083**, Tài chính **4.894**, Marketing **5.247**. Ai cũng nói số của mình đúng.

Ngày 1 bạn đã vẽ vai trò, Ngày 2 đã dựng hội đồng dữ liệu và bốn tầng ra quyết định. Ngày 3 hỏi: **con số này nghĩa là gì, nó đi qua đâu, và ai cam kết với ai về nó?**

## Dữ liệu trong repo

| Nhóm | File | Ghi chú |
| --- | --- | --- |
| Nguồn: ứng dụng đặt xe | `du-lieu/raw/chuyen_di.csv`, `su_kien_ung_dung.csv` | Chuyến đi và nhật ký sự kiện (đặt, hủy, kết thúc) |
| Nguồn: hệ thống thanh toán | `du-lieu/raw/thanh_toan.csv` | Có cột `don_vi`: hãy để ý |
| Nguồn: tài xế | `du-lieu/raw/tai_xe_ung_dung.csv`, `tai_xe_ho_so.csv`, `tai_xe_thanh_toan.csv` | Ba hệ thống, ba phiên bản của cùng một người |
| Pipeline | `du-lieu/sql/01_*.sql` … `05_*.sql` | Staging → doanh thu theo kênh → dashboard → phân bổ ngân sách |
| Ba định nghĩa | `du-lieu/sql/phan-tich/dinh-nghia-{a,b,c}.sql` | Ba cách đếm "chuyến hoàn thành" |

Chạy (chỉ cần Python 3.9 trở lên, không cài gì thêm):

```bash
python3 scripts/tao_du_lieu.py
python3 scripts/chay_pipeline.py
python3 scripts/lineage.py --tac-dong thanh_toan
```

## Ba kênh

- `ung_dung`: khách đặt thẳng trên ứng dụng CaseCo.
- `doi_tac`: khách đặt qua ứng dụng của đối tác (mã `HK01`, `HK02` …); đối tác gửi dữ liệu thanh toán theo định dạng của họ.
- `doanh_nghiep`: khách hàng doanh nghiệp trả theo hợp đồng.

## Câu hỏi để mở đầu

1. Một con số giảm 19%: bạn cần biết những gì trước khi tin nó?
2. Nếu ba khối cùng đúng theo cách đếm của mình, thì cái gì đang sai?
3. Ai trong CaseCo có quyền nói "khoan chia ngân sách"?
