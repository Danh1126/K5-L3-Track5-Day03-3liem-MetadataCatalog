# Handout 02 · Ba loại metadata và năm tài liệu của Lab 3

> Diễn giải theo DAMA-DMBOK2, chương Metadata Management. Không chép nguyên văn.

## Ba loại metadata

| Loại | Trả lời câu hỏi | Ví dụ ở CaseCo |
| --- | --- | --- |
| Nghiệp vụ | Con số **nghĩa là gì**, ai chịu trách nhiệm | "Chuyến hoàn thành" đếm sự kiện nào, trong khoảng thời gian nào |
| Kỹ thuật | Con số **được tính thế nào**, nằm ở đâu | `03_doanh_thu_theo_kenh.sql` cộng cột nào, từ bảng nào |
| Vận hành | Dữ liệu **chạy ra sao** | Bước 2 chạy mỗi đêm; lần chạy gần nhất; số dòng bị loại |

Ca PHE (Ca 1) là chuyện metadata nghiệp vụ: không dòng dữ liệu nào sai, nhưng con số không nói rõ nó đo gì. Ca Citigroup (Ca 2) là chuyện metadata kỹ thuật: không ai thấy đường đi của dữ liệu tới báo cáo. Ca Target Canada (Ca 3) là chuyện cam kết: dữ liệu chủ nhập một lần, dùng khắp nơi, không ai giữ.

## Năm tài liệu, mỗi cái trả lời một câu hỏi

| Tài liệu | Câu hỏi | File trong repo | Handout |
| --- | --- | --- | --- |
| Thuật ngữ (glossary) | Từ này nghĩa là gì? | `capstone/thuat-ngu.md` | [03](03-dinh-dang-glossary.md) |
| Catalog | Có dữ liệu gì, ở đâu, của ai? | `capstone/catalog/README.md` | [04](04-catalog-va-lineage.md) |
| Lineage | Dữ liệu đi qua những bước nào? | `capstone/catalog/lineage-*.md` | [04](04-catalog-va-lineage.md) |
| Golden record | Bản nào của một thực thể là bản đúng? | `capstone/catalog/golden-record-tai-xe.md` | [05](05-golden-record-tai-xe.md) |
| Data contract | Bên tạo cam kết gì với bên dùng? | `capstone/catalog/hop-dong-chuyen-di.md` | [06](06-data-contract.md) |

## Phân biệt ba vai trò hay bị nhầm

- **Owner**: một chức danh nghiệp vụ, chịu trách nhiệm về ý nghĩa và việc dùng dữ liệu. Ví dụ: Giám đốc Tài chính, Trưởng phòng Vận hành.
- **Steward**: người giữ định nghĩa và catalog hằng ngày, theo dõi chất lượng, báo owner khi có vấn đề.
- **Custodian**: người vận hành hệ thống chứa dữ liệu. Ở CaseCo đó là Data Engineering và IT. Custodian **không** làm owner.

> Ba lỗi bị trừ điểm ở mọi bài nộp: owner là Data Engineering, một phòng ban hoặc "IT"; định nghĩa không có khoảng thời gian; ngưỡng trong hợp đồng không phải là một con số.
