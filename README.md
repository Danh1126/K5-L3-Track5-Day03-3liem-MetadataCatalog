<p align="center">
  <img src="docs/assets/hero.svg" alt="Metadata, catalog và glossary · Track 5 · Ngày 3" width="100%">
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/python-3.9%2B-2e548a?style=flat-square">
  <img alt="Buổi" src="https://img.shields.io/badge/bu%E1%BB%95i-3%20gi%E1%BB%9D-1a3355?style=flat-square">
  <img alt="Dữ liệu" src="https://img.shields.io/badge/data-CaseCo%20gi%E1%BA%A3%20l%E1%BA%ADp-2f8f5b?style=flat-square">
  <img alt="Track" src="https://img.shields.io/badge/AI20K-Track%205%20%C2%B7%20Day%203-667085?style=flat-square">
</p>

<h3 align="center">Con số này từ đâu ra? Nó nghĩa là gì, đi qua những bước nào,<br><em>và ai cam kết với ai về nó?</em></h3>

---

> **Ví dụ hư cấu.** CaseCo (công ty vận hành app đặt xe) và mọi số liệu trong [`du-lieu/`](du-lieu/) là giả lập. Ba ca trong [`docs/ho-so-ca/`](docs/ho-so-ca/) (Public Health England, Citigroup, Target Canada) là sự kiện có thật, có ghi nguồn.

Ngày 2 gán **người ký** cho từng quyết định. Ngày 3 ghi người đó vào **từng thuật ngữ, từng bộ dữ liệu và từng bước của đường đi dữ liệu**. Ba ca học thảo luận nhóm chiếm 90 phút, mỗi ca 30 phút. Ở Lab 3 (50 phút), nhóm làm catalog, lineage, golden record và hợp đồng dữ liệu cho pipeline doanh thu của CaseCo, và tìm ra một mức giảm doanh thu là lỗi dữ liệu chứ không phải thị trường.

**Hình thức:** ba ca và lab làm theo nhóm. Lab chia hai mảng: **nghiệp vụ** (thuật ngữ, catalog, golden record, hợp đồng) và **kỹ thuật** (chạy pipeline, lineage tự động, tìm lỗi). Phiếu ra lớp và bài viết cá nhân làm một mình.

**Dành cho ai:** mảng nghiệp vụ không cần lập trình. Sau khi tải repo về máy, mở `docs/lab/lab-ngay-3.html` bằng trình duyệt. Mảng kỹ thuật chạy hai lệnh Python có sẵn và đọc SQL; chỉ cần Python 3.9 trở lên, **không cần cài thư viện**. [Xem các chặng và điểm tự kiểm](CHECKPOINTS.md).

**Sau buổi học bạn làm được:**
- viết một thuật ngữ đủ **sự kiện, khoảng thời gian, hệ thống nguồn** và cái gì không tính, và chọn người duyệt ở đúng tầng;
- viết dòng catalog có **owner là một chức danh nghiệp vụ**, tách owner, steward, custodian;
- vẽ lineage tay, so với lineage do công cụ đọc từ SQL, và chỉ ra **bước nào làm đổi con số**, ai cần được báo;
- phân biệt một mức giảm là **lỗi dữ liệu** hay **dao động thật**, bằng bằng chứng truy được;
- viết quy tắc golden record cho một thực thể ở ba hệ thống, và một hợp đồng dữ liệu **kiểm tra được**.

## Trước buổi học

1. Đọc ba ca trong [`docs/ho-so-ca/`](docs/ho-so-ca/) (khoảng 35 phút) và trả lời câu hỏi chuẩn bị của từng ca, mỗi câu 3–5 dòng. Không chấm điểm. **Đừng tìm đọc kết cục trên mạng**: phần kết công bố trên lớp, sau khi các nhóm tranh luận.
2. Fork repo theo [hướng dẫn nộp bài](SUBMISSION.md), clone fork của nhóm về máy rồi chạy thử một lần:

```bash
python3 check_setup.py
```

Lệnh kiểm Python, sinh dữ liệu giả lập và chạy pipeline. Khi thấy `Sẵn sàng`, bạn có thể bắt đầu.

Trên Windows, chạy các lệnh Python của lab trong cùng một cửa sổ PowerShell. Bật UTF-8 để các script và tiến trình con in được tiếng Việt. Nếu máy dùng lệnh `python`, thay `py` bằng `python` trong các lệnh bên dưới.

```powershell
$env:PYTHONUTF8 = "1"
py check_setup.py
```

## Bảng phân ca

Mỗi học viên đọc đủ ba ca và trả lời câu hỏi chuẩn bị cá nhân. Mỗi nhóm chuẩn bị kỹ ca được phân và tập cả hai vai trình bày, phản biện. Giảng viên bốc thăm vai ngay trên lớp. Riêng Ca 3 có thêm vai đặt câu hỏi.

| Ca | Nhóm tìm hiểu | Vai bốc thăm trên lớp |
|---|---|---|
| Ca 1 · [Public Health England: Một con số, hai định nghĩa](docs/ho-so-ca/phe-dinh-nghia-tu-vong.md) | Nhóm 1, Nhóm 2 | Một nhóm trình bày, nhóm còn lại phản biện. |
| Ca 2 · [Citigroup: Không ai thấy đường đi của dữ liệu](docs/ho-so-ca/citigroup-lineage.md) | Nhóm 3, Nhóm 4 | Một nhóm trình bày, nhóm còn lại phản biện. |
| Ca 3 · [Target Canada: 75.000 sản phẩm và một lịch mở cửa](docs/ho-so-ca/target-canada-du-lieu-chu.md) | Nhóm 5, Nhóm 6, Nhóm 7 | Một nhóm trình bày, một nhóm phản biện, nhóm thứ ba đặt câu hỏi. |

### Trình bày và phản biện từ 10:30 đến 12:00

Ba ca diễn ra liên tiếp, mỗi ca 30 phút.

| Giờ | Ca | Thứ tự trong 30 phút |
|---|---|---|
| 10:30–11:00 | Ca 1 · Public Health England | Trình bày 12 phút → phản biện 8 phút → nhóm trình bày đáp lời 5 phút → cả lớp hỏi và bỏ phiếu 5 phút. |
| 11:00–11:30 | Ca 2 · Citigroup | Trình bày 12 phút → phản biện 8 phút → nhóm trình bày đáp lời 5 phút → cả lớp hỏi và bỏ phiếu 5 phút. |
| 11:30–12:00 | Ca 3 · Target Canada | Trình bày 10 phút → phản biện 8 phút → nhóm thứ ba đặt câu hỏi 3 phút → nhóm trình bày đáp lời 5 phút → cả lớp hỏi và bỏ phiếu 4 phút. |

### Các chặng của buổi học

| Chặng | Nhóm làm ra |
|---|---|
| Mở đầu và bình chọn lần 1 | Tỷ lệ đồng ý |
| Ba ca học | Hoàn thành [ba phiếu kiểm tra nhanh](CHECKPOINTS.md#ba-ca-10301200). |
| Lab 3 · Catalog và lineage cho CaseCo (50 phút) | Sáu tệp Markdown theo [hướng dẫn nộp bài](SUBMISSION.md). |
| Capstone · Danh mục dữ liệu CaseCo | Bắt đầu [danh mục dữ liệu](capstone/catalog/README.md). |
| Chốt bài và bình chọn lần 2 | Phiếu ra lớp trên giấy |

## Lab 3 · hai mảng song song

| Mảng nghiệp vụ (trên trang lab) | Mảng kỹ thuật (trong terminal) |
|---|---|
| Hai thuật ngữ: "Chuyến hoàn thành", "Doanh thu theo kênh" | `python3 scripts/chay_pipeline.py`: dashboard doanh thu theo tuần, phân bổ ngân sách |
| Catalog 11 bộ dữ liệu: owner, steward, custodian, dữ liệu cá nhân, CDE | `python3 scripts/lineage.py --tac-dong thanh_toan`: bảng nào phía sau bị ảnh hưởng |
| Lineage vẽ tay, đánh dấu bước làm đổi số | `python3 scripts/lineage.py --ghi`: sinh `lineage-tu-dong.md` để so với bản vẽ tay |
| Golden record tài xế, hợp đồng dữ liệu `chuyen_di` | Đọc `du-lieu/sql/`, tìm vì sao một kênh giảm khoảng 18% |

Hai mảng gặp nhau ở câu hỏi: *mức giảm nào là lỗi dữ liệu, mức nào là thị trường thật, và ai phải được báo?*

## Luật chơi

Xem thêm [quy định khi làm bài](RULES.md).

> [!IMPORTANT]
> - **Owner là một chức danh nghiệp vụ.** Data Engineering và IT là custodian, steward lo việc hằng ngày; không ai trong ba nhóm này là owner. Ghi một phòng ban hay "IT" làm owner bị trừ điểm ở mọi bài.
> - **Định nghĩa phải có khoảng thời gian.** "Chuyến hoàn thành" mà không nói tính theo mốc nào, trong bao lâu thì chưa phải định nghĩa.
> - **Hợp đồng phải kiểm tra được:** có đơn vị tiền, ngưỡng chất lượng là con số, số ngày báo trước. "Đảm bảo chất lượng" không đạt.
> - **Thuật ngữ dùng chung nhiều khối** do một chức danh ở đúng tầng ký, không ghi "hội đồng".
> - **Mô tả do AI viết** mở đầu bằng `[AI, chưa duyệt]` và chưa tính là có mô tả cho tới khi có người duyệt.
> - Được dùng agent để hỏi và hiểu. Agent không chọn owner, không viết định nghĩa, không chỉ ra lỗi thay nhóm.

## Chấm điểm

- **Lab 3 (nhóm, 100 điểm):** 5 tiêu chí, mỗi tiêu chí 20 điểm (chấm 0, 10 hoặc 20). Dưới 60 điểm thì sửa trên fork trước buổi sau.
- **Phiếu ra lớp (cá nhân, trên giấy):** có chấm.
- **Trước buổi Ngày 4 (nhóm):** catalog đủ 11 dòng, ít nhất 10 thuật ngữ, lineage tự động và một khác biệt so với bản vẽ tay; kiểm tra tự động.
- **Bài viết cá nhân (LMS):** tối đa 500 chữ và một hình lineage; định nghĩa 25% · lineage 30% · owner và cam kết 25% · liên hệ ca học 20%.
- Ba kiểm tra nhanh `ngay-03/ca-*.md`: nộp cùng fork, **không chấm điểm**.

Chi tiết: **[`RUBRIC.md`](RUBRIC.md)**.

## Nộp bài

Nhóm làm trên **một fork chung** (tên theo mẫu `K5-L3-Track5-DAY03-TenNhom-MetadataCatalog`), đẩy lên nhánh `main` của fork, và mỗi thành viên nộp **link fork** trên LMS. Không mở pull request vào repo đề bài: repo đó là của chương trình. Trước khi đẩy, chạy:

```bash
python3 -m labkit            # mốc cuối buổi
python3 -m labkit --ngay-4   # mốc trước buổi Ngày 4
```

Cuối buổi, nhóm kiểm sáu tệp Lab 3 và ba bài kiểm tra nhanh. Trước buổi Ngày 4, nhóm hoàn thiện catalog, glossary và đối chiếu lineage. Đọc kết quả tự kiểm cùng [checklist của từng mốc](SUBMISSION.md#kiểm-tra-trước-khi-nộp).

## Bản đồ repo

```text
README.md            trang này                     RUBRIC.md          cách chấm điểm
AGENTS.md            dành cho agent đang giúp bạn  SUBMISSION.md      cách nộp và tự kiểm
TEAM.md              phân công, vai từng ca        CHECKPOINTS.md     đầu ra từng chặng
RULES.md             quy định khi làm bài          check_setup.py     kiểm tra môi trường
docs/ho-so-ca/       ba ca thật có nguồn           docs/handouts/     handout tham khảo
docs/lab/            trang lab (mở bằng trình duyệt, tự lưu nháp, xuất Markdown)
du-lieu/sql/         pipeline doanh thu 01–05 và ba định nghĩa "chuyến hoàn thành" (phan-tich/)
du-lieu/raw/         dữ liệu giả lập, sinh khi chạy pipeline (không đẩy lên git)
ngay-03/             lab-catalog.md và ba file kiểm tra nhanh
capstone/            thuat-ngu.md, catalog/ (danh mục, lineage, golden record, hợp đồng), van-hanh/
scripts/             chay_pipeline.py, lineage.py, tao_du_lieu.py
labkit/              python3 -m labkit [--ngay-4]: tự kiểm bài trước khi nộp
```

<details>
<summary><b>Lỗi thường gặp</b></summary>

| Triệu chứng | Nguyên nhân | Cách gỡ |
|---|---|---|
| `python3: command not found` | Windows dùng tên `python` hoặc `py` | chạy `py check_setup.py` hoặc `python check_setup.py` |
| `SyntaxError` khi chạy script | Python cũ hơn 3.9 | cài Python 3.9 trở lên |
| `LỖI ở du-lieu/sql/0x_...sql` | nhóm sửa SQL bị sai cú pháp | xem dòng báo lỗi, hoặc `git checkout du-lieu/sql/` để lấy lại bản gốc |
| `lineage-tu-dong.md` không đổi sau khi sửa SQL | chưa chạy lại | `python3 scripts/lineage.py --ghi` (phần nhóm viết ở mục "So với lineage vẽ tay" được giữ) |
| `Cảnh báo: ... chưa có dòng trong catalog` | lineage có bộ dữ liệu mà catalog chưa có | thêm dòng vào `capstone/catalog/README.md` |
| `owner ... là custodian` | ghi Data Engineering, IT hay một đội kỹ thuật làm owner | ghi chức danh nghiệp vụ chịu trách nhiệm |
| `còn N chỗ '…' chưa điền` | còn chỗ trống của mẫu | điền hoặc xóa dòng mẫu |
| Trang lab mất nháp | đổi trình duyệt hoặc máy | nháp lưu trong trình duyệt; xuất file ra repo trước khi đổi máy |

</details>

## Ghi công

Ba ca có thật: Public Health England (2020), Citigroup (2020–2024), Target Canada (2012–2015); nguồn ghi trong [`docs/ho-so-ca/nguon.md`](docs/ho-so-ca/nguon.md). Khung metadata, glossary, dữ liệu chủ theo DAMA-DMBOK2; nguyên tắc lineage cho dữ liệu rủi ro theo BCBS 239; cấu trúc data contract tham khảo Open Data Contract Standard (Bitol). Diễn giải ngắn, không chép nguyên văn. VinUniversity · AI20K · Track 5.

## Góp ý bài lab (30 giây)

Chia sẻ phần hướng dẫn còn khó hiểu và đề xuất cải thiện qua [form góp ý K5](https://docs.google.com/forms/d/e/1FAIpQLSd8Mh7YkGEn-hnaePgbli4KqJ8-rkzCrFOIjr3YyCcrDs1UHA/viewform?usp=publish-editor) và chọn **Track 5**, sau đó chọn **L3 · Day03**. Form không yêu cầu email, họ tên hoặc MSSV.
