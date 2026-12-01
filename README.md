<p align="center">
  <img src="docs/assets/hero.svg" alt="Metadata, catalog và glossary · Track 5 · Ngày 3" width="100%">
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/python-3.10%2B-2e548a?style=flat-square">
  <img alt="Buổi" src="https://img.shields.io/badge/bu%E1%BB%95i-4%20gi%E1%BB%9D-1a3355?style=flat-square">
  <img alt="Dữ liệu" src="https://img.shields.io/badge/data-CaseCo%20gi%E1%BA%A3%20l%E1%BA%ADp-2f8f5b?style=flat-square">
  <img alt="Track" src="https://img.shields.io/badge/AI20K-Track%205%20%C2%B7%20Day%203-667085?style=flat-square">
</p>

<h3 align="center">3.000 bảng mà không ai ghi bảng nào đúng<br>thì <em>người mới mất hai tuần, agent trả lời sai ngay lập tức</em>.</h3>

---

> **Ví dụ hư cấu.** CaseCo (công ty vận hành app đặt xe, có mảng cho vay tài xế) và mọi số liệu trong [`data/`](data/) là giả lập. Hai ca trong [`docs/ho-so-ca/`](docs/ho-so-ca/) là sự kiện có thật, có ghi nguồn.

Ngày 2 gán **người ký** cho từng quyết định. Ngày 3 ghi người đó vào **từng bảng và từng thuật ngữ**. Câu hỏi dẫn dắt: *CaseCo có 3.000 bảng. Nhà phân tích mới mất 2 tuần để tìm đúng bảng doanh thu. Vì sao?* Buổi 4 giờ: 2 giờ học (ba loại metadata, glossary, catalog, KPI độ phủ, MDM và data contract, AI viết mô tả), 2 giờ lab nhóm catalog hóa 20 bảng CaseCo và viết glossary 15 thuật ngữ.

**Hình thức:** lab làm theo nhóm, chia cặp bên trong nhóm. Phiếu ra lớp và reflection làm cá nhân.

**Dành cho ai:** không cần biết Python. Phần lớn bài làm trên [trang lab](docs/lab/lab-ngay-3.html) mở bằng trình duyệt; trang đọc sẵn số liệu CaseCo, tự tính điểm và độ phủ. Nhóm vẫn viết vài câu `SELECT` đơn giản: hai câu độ phủ trong `ngay-03/do-phu.sql` (có khung sẵn) và ba câu kiểm định nghĩa ở peer review. [`starter.ipynb`](starter.ipynb) có câu mẫu để chép và sửa. [Xem các chặng và điểm tự kiểm](CHECKPOINTS.md).

**Sau buổi học bạn làm được:**
- xếp một trường metadata vào đúng loại kỹ thuật / nghiệp vụ / vận hành, và biết loại nào máy không tự lấy được;
- chọn bảng trọng yếu bằng điểm ưu tiên truy được về số liệu, thay vì catalog hóa hết;
- viết mục catalog có **owner là một chức danh nghiệp vụ**, nhãn phân loại và trạng thái tin cậy;
- viết mục glossary đủ rõ để **người khác viết được SQL** từ nó, và giải quyết hai định nghĩa mâu thuẫn;
- đo KPI độ phủ metadata theo từng trường và gộp, ghi baseline có ngày vào charter.

## Luồng của buổi học

```mermaid
flowchart LR
    O["0:00 Mở đầu<br/>14 bảng doanh thu"] --> M["Ba loại<br/>metadata"]
    M --> G["Glossary<br/>sửa 5 mục lỗi"]
    G --> C["Catalog<br/>tìm, hiểu, tin"]
    C --> K["KPI độ phủ<br/>MDM, contract"]
    K --> A["Tranh luận<br/>AI viết mô tả"]
    A --> L["2:00 Lab<br/>chấm điểm 20 bảng"]
    L --> E["Catalog<br/>+ glossary"]
    E --> P["Độ phủ<br/>+ peer review"]
```

| Giờ | Phần | Tài liệu |
|---|---|---|
| 0:00–0:10 | Mở đầu: 14 bảng "doanh thu", bỏ phiếu "Có data catalog rồi thì không cần glossary" | [Hồ sơ CaseCo Ngày 3](docs/handouts/01-ho-so-caseco-ngay-3.md) |
| 0:10–0:30 | Ba loại metadata: phân loại 15 trường của `trips_daily` | [handout 02](docs/handouts/02-cac-loai-metadata.md) |
| 0:30–0:50 | Business glossary: một thuật ngữ, một định nghĩa, một owner | [handout 03 mục 1–3](docs/handouts/03-dinh-dang-glossary.md) |
| 0:50–1:05 | Bài tập nhanh: viết lại 5 mục glossary lỗi; ca Mars Climate Orbiter | [handout 03 mục 4](docs/handouts/03-dinh-dang-glossary.md#4-bài-tập-nhanh-năm-mục-lỗi), [hồ sơ ca](docs/ho-so-ca/mars-climate-orbiter.md) |
| 1:05–1:10 | Nghỉ | |
| 1:10–1:30 | Data catalog: chọn bảng chuẩn giữa các bảng "doanh thu"; ca Equifax | [handout 04 mục 1](docs/handouts/04-catalog-entry-va-diem-uu-tien.md), [hồ sơ ca](docs/ho-so-ca/equifax-danh-muc-tai-san.md) |
| 1:30–1:50 | KPI độ phủ và điểm ưu tiên; MDM và data contract | [handout 05](docs/handouts/05-kpi-do-phu-va-goodhart.md), [handout 06](docs/handouts/06-mdm-va-data-contract.md) |
| 1:50–2:00 | Tranh luận: LLM có nên tự viết mô tả? Chốt lý thuyết, phiếu ra lớp | [handout 07](docs/handouts/07-quy-tac-mo-ta-ai.md), [`RUBRIC.md`](RUBRIC.md#phiếu-ra-lớp-cá-nhân--5-phút--trên-lms) |
| 2:00–2:20 | Lab · Chấm điểm ưu tiên, chọn 20 bảng | [trang lab](docs/lab/lab-ngay-3.html), [handout 04 mục 3](docs/handouts/04-catalog-entry-va-diem-uu-tien.md#3-điểm-ưu-tiên) |
| 2:20–3:00 | Lab · Viết 20 mục catalog | [`ngay-03/catalog.yaml`](ngay-03/catalog.yaml) |
| 3:00–3:30 | Lab · Glossary 15 thuật ngữ, liên kết với cột | [`ngay-03/glossary.csv`](ngay-03/glossary.csv) |
| 3:30–3:45 | Lab · KPI độ phủ bằng SQL, ghi baseline vào charter v0 | [`ngay-03/do-phu.sql`](ngay-03/do-phu.sql), [charter](capstone/van-hanh/charter-v0.md) |
| 3:45–4:00 | Lab · Peer review: cặp kia viết SQL từ 3 định nghĩa của bạn | [`ngay-03/lab-catalog.md`](ngay-03/lab-catalog.md) |

## Luật chơi

Xem thêm [quy định khi làm bài](RULES.md).

> [!IMPORTANT]
> - **Owner là một chức danh nghiệp vụ.** Data Engineering là custodian, BI là người dùng, steward lo việc hằng ngày; không ai trong ba nhóm này là owner.
> - **Bảng có tên, số giấy tờ, điện thoại, email, địa chỉ, GPS hoặc khuôn mặt (dữ liệu cá nhân mức 2–3) luôn vào catalog**, dù điểm thấp, và không được gắn nhãn `public` hay `internal`. Bảng chỉ có mã định danh nội bộ (mức 1) thì nhóm tự chọn nhãn và ghi lý do.
> - **Một thuật ngữ, một định nghĩa.** Hai phòng dùng một từ với hai nghĩa thì tách thành hai thuật ngữ hoặc chốt một nghĩa và cho nghĩa kia hết hiệu lực; không để hai dòng cùng tên.
> - **Mô tả do AI viết** mở đầu bằng `[AI, chưa duyệt]` và không tính vào KPI cho tới khi steward duyệt.
> - **Định nghĩa đủ rõ là định nghĩa viết được thành SQL.** Chữ như "hợp lệ", "phù hợp", "v.v." không đạt.
> - Được dùng agent để hỏi và hiểu. Agent không chọn bảng, không chọn owner, không viết glossary thay nhóm.

## Chấm điểm

- **Lab theo nhóm, 100 điểm:** điểm ưu tiên truy được 15 · catalog (owner, nhãn, trạng thái) 25 · glossary (xung đột, kiểm được) 25 · KPI độ phủ và baseline trong charter 15 · peer review 10 · ba bảng cần bàn 10.
- **Reflection cá nhân, 100 điểm:** nộp LMS trước 23:59.
- **Phiếu ra lớp:** 2 câu, mỗi câu 0/1/2.

Chi tiết: **[`RUBRIC.md`](RUBRIC.md)**. Phần tự soát trên trang lab chỉ là bản nháp.

## Nộp bài

- **Nhóm:** trước **23:59 cùng ngày (giờ Việt Nam)**, nhóm đẩy bài lên nhánh `main` của fork chung (tên theo mẫu `K5-L3-Track5-DAY03-TenNhom-MetadataCatalog`) và mỗi thành viên nộp link fork trên LMS. Không mở PR vào repo đề bài. Xem [bảy tệp cần nộp và cách tự kiểm](SUBMISSION.md).
- **Cá nhân:** phiếu ra lớp và reflection trên LMS, đề ở [handout 08](docs/handouts/08-exit-ticket-va-reflection.md).

**Bài về nhà trước Ngày 4 (Lineage và chất lượng dữ liệu):** [handout 09](docs/handouts/09-bai-ve-nha-truoc-ngay-4.md).

## Cài đặt (chỉ khi dùng notebook hoặc tự kiểm)

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python check_setup.py
```

Trên Windows dùng `.venv\Scripts\activate`. Trang lab không cần cài gì.

## Bản đồ repo

```text
README.md            trang này                     RUBRIC.md          cách chấm điểm
AGENTS.md            dành cho agent đang giúp bạn
TEAM.md              mẫu phân công và tự ghi đóng góp
SUBMISSION.md        cách nộp và tự kiểm
CHECKPOINTS.md       đầu ra từng chặng
RULES.md             quy định khi làm bài
starter.ipynb        notebook DuckDB (không bắt buộc)
data/                30 bảng CaseCo + query log 4 tuần + báo cáo, mô hình, RACI Ngày 2 (giả lập)
docs/handouts/       9 handout của buổi            docs/ho-so-ca/     2 ca thật có nguồn
docs/lab/            trang lab (mở bằng trình duyệt, tự lưu nháp)
ngay-03/             bảng điểm, catalog.yaml, glossary.csv, do-phu.sql, báo cáo lab
capstone/van-hanh/   charter v0 (mục Glossary & catalog), mức trưởng thành
labkit/              connect, columns, check_submission
scripts/             sinh lại dữ liệu (giảng viên)
```

<details>
<summary><b>Lỗi thường gặp</b></summary>

| Triệu chứng | Nguyên nhân | Cách gỡ |
|---|---|---|
| `ModuleNotFoundError: duckdb` | chưa cài thư viện hoặc chưa bật venv | chạy lại phần Cài đặt |
| `còn mục mẫu TEN_BANG` | chưa xóa mục TODO trong catalog.yaml | thay bằng bảng thật hoặc xóa mục |
| `owner '...' là custodian` | ghi DE-LEAD, BI-01 hay một đội kỹ thuật làm owner | ghi chức danh nghiệp vụ ở cột `accountable` của `data/raci_mau_n2.csv` |
| `owner '...' là steward` | nhầm steward với owner | steward vào ô `steward`, owner là người chịu trách nhiệm |
| `chứa dữ liệu cá nhân nhưng nhãn là public` | gắn nhãn quá thấp | dùng `confidential` hoặc `restricted` |
| `thuật ngữ '...' xuất hiện 2 lần` | còn xung đột định nghĩa | tách tên, hoặc chuyển một dòng sang `retired` |
| `cột liên kết '...' không có` | gõ sai tên bảng hoặc cột | dùng dạng `bang.cot`, tra tên trên trang lab hoặc `labkit.columns()` |
| `do-phu.sql: lỗi khi chạy` | SQL sai cú pháp hoặc chạy sai thư mục | chạy từ gốc repo; đường dẫn CSV viết `ngay-03/...` |
| Trang lab mất nháp | đổi trình duyệt hoặc máy | nháp lưu trong trình duyệt; tải tệp ra repo trước khi đổi máy |

</details>

## Ghi công

Hai ca có thật: Mars Climate Orbiter (NASA, 1999) và Equifax (2017); nguồn ghi trong [`docs/ho-so-ca/nguon.md`](docs/ho-so-ca/nguon.md). Định nghĩa ba loại metadata, glossary và scorecard độ phủ theo DAMA-DMBOK2 (bản Revised), diễn giải ngắn, không chép nguyên văn. Cấu trúc data contract tham khảo Open Data Contract Standard (Bitol). VinUniversity · AI20K · Track 5.

## Góp ý bài lab (30 giây)

Chia sẻ phần hướng dẫn còn khó hiểu và đề xuất cải thiện qua [form góp ý K5](https://docs.google.com/forms/d/e/1FAIpQLSd8Mh7YkGEn-hnaePgbli4KqJ8-rkzCrFOIjr3YyCcrDs1UHA/viewform?usp=publish-editor) và chọn **L3 · Day03**. Form dùng chung cho nhiều lớp, nên bạn có thể ghi **Track 5 · Metadata Catalog** trong góp ý. Form không yêu cầu email, họ tên hoặc MSSV.
