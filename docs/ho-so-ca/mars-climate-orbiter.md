# Ca · Mars Climate Orbiter (NASA, 1999): một con số không có đơn vị

> Dùng ở phần 0:50–1:05. Ngày 1 đã gặp ca này dưới góc "ai thấy mà không ai báo". Hôm nay đọc lại dưới góc **metadata nghiệp vụ**: một trường dữ liệu đi qua ranh giới hai đội mà định nghĩa (đơn vị) không đi cùng.

## Sự kiện

- Phần mềm mặt đất của nhà thầu (tệp `SM_FORCES`) xuất dữ liệu xung lực do động cơ nhỏ tạo ra theo **pound-lực·giây (lbf·s)**. Đặc tả giao tiếp phần mềm (Software Interface Specification) yêu cầu **newton·giây (N·s)**. Chênh lệch là hệ số **4,45**.
- Đội dẫn đường dùng con số đó như thể đúng đơn vị. Sai số nhỏ cộng dồn qua nhiều tháng bay.
- Lần hiệu chỉnh quỹ đạo TCM-5, được cân nhắc để sửa sai lệch, **không được thực hiện**.
- Ngày **23/9/1999**, tàu tiến vào quỹ đạo sao Hỏa và mất liên lạc. Điểm cận dự kiến khoảng **226 km**; ban điều tra ước tính thực tế khoảng **57 km**, dưới mức tối thiểu tàu có thể chịu được (khoảng 80 km).

**Nguồn.** NASA, *Mars Climate Orbiter Mishap Investigation Board Phase I Report*, 10/11/1999 (https://llis.nasa.gov/llis_lib/pdf/1009464main1_0641-mr.pdf); NASA Safety Message 2009-08-01 (https://sma.nasa.gov/docs/default-source/safety-messages/safetymessage-2009-08-01-themarsclimateorbitermishap.pdf?sfvrsn=eaa1ef8_4).

## Đọc dưới góc metadata

| Câu hỏi | Ở Mars Climate Orbiter | Ở CaseCo |
|---|---|---|
| Định nghĩa nằm ở đâu? | Trong một tài liệu đặc tả, không đi kèm tệp dữ liệu | Ở ba phòng: Vận hành, Tài chính, Marketing, mỗi phòng một con số "chuyến hoàn thành" |
| Đơn vị / phạm vi có ghi cạnh con số không? | Không | `gia_cuoc_vnd` có đơn vị trong tên cột, nhưng hợp đồng `chuyen_di` chưa ghi giá cước đã gồm gì, chưa gồm gì |
| Ai là owner của định nghĩa? | Không rõ giữa hai đội | Chưa có (`capstone/thuat-ngu.md` để trống cột người duyệt) |
| Có ai kiểm tra khớp định nghĩa ở ranh giới không? | Không có bước kiểm | Hợp đồng dữ liệu (handout 06) là bước kiểm đó |

## Câu hỏi trên lớp

1. Nếu tệp `SM_FORCES` có một dòng metadata "đơn vị: lbf·s, owner: …", sự cố có tránh được không? Đủ chưa, hay còn cần gì nữa?
2. Viết lại mục glossary cho trường "xung lực" theo định dạng [handout 03](../handouts/03-dinh-dang-glossary.md). Trường nào trong định dạng chặn đúng lỗi này?
3. Ở CaseCo, ba phòng cùng gọi một con số là "chuyến hoàn thành". Điều đó giống Mars Climate Orbiter ở điểm nào, khác ở điểm nào?
