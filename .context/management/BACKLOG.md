---
id: CTX-TBB-BACKLOG-001
title: "Việc còn mở"
version: "2.1.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T21:02:27+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Việc còn mở

## Theo dõi lộ trình

Đối chiếu [mục tiêu từng giai đoạn](../PROJECT.md#lộ-trình) và [kết quả P1](PROGRESS.md#p1--chuẩn-hóa-context). P1 đã hoàn thành ở local. P2 là bước thảo luận tiếp theo. P3–P9 chưa triển khai.

| Giai đoạn | Việc cần làm trước khi kết thúc |
| --- | --- |
| P2 | Chốt định danh, cấu trúc dữ liệu, quyền kế thừa và quy trình phối hợp |
| P3–P4 | Tách phần dùng chung, xác minh nâng cấp và giới hạn ghi đè |
| P5–P6 | Kiểm tra chuyển máy, trạng thái công việc và xung đột khi đồng bộ |
| P7 | Kiểm kê công cụ, kiểm tra phụ thuộc ngoài và build offline |
| P8–P9 | Tạo dự án con thử nghiệm, kiểm tra Context độc lập và chạy lại từ bản clone sạch |

## Template · STD-Q11

Đề xuất bắt đầu bằng cách cấp ID cho Branch, Task, Subtask, Session, câu hỏi và quyết định. Cần xử lý trường hợp hai Device cùng tạo ID khi chưa đồng bộ. Chưa chốt định dạng hoặc thuật toán.

## Các việc tiếp theo của Template

- Chốt cấu trúc Core, Platform, Project và nguồn chính của từng loại dữ liệu. Xác định cách nâng cấp Core, bảo vệ Policy và giải quyết ghi đè.
- Xác định phụ thuộc công việc, điều kiện chuyển trạng thái, bàn giao và nạp Context khi đổi máy.
- Thiết kế Claim/Release khi trùng phạm vi, mất mạng, hết hạn hoặc thay đổi chưa push. Xử lý Context khi tạo, đổi tên và merge Branch.
- Dùng [Manifest](../../PLATFORM_MANIFEST.md) để xác định cách tạo bản mẫu sạch, kiểm tra giấy phép, dung lượng, phiên bản phụ thuộc và thử build offline trên máy mới.

## Lịch sử TheBatteryB · Q7

Phần còn lại chỉ dùng để tra cứu. Q7 chưa được trả lời và đã dừng theo mục tiêu mới.

Xác định model BMS hoặc bộ pin có sẵn cho thử nghiệm A và tài liệu giao tiếp được phép sử dụng. Nếu chưa chọn, thống nhất tiêu chí lựa chọn. Chưa mặc định BMS dùng cùng giao thức với mainboard.

### Thứ tự đề xuất

| Việc | Kết quả cần chốt |
| --- | --- |
| 1. Nguồn dữ liệu | Danh sách trường BMS đọc được, đơn vị, dấu dòng, cách nhận biết dữ liệu thiếu và giới hạn đọc |
| 2. Host chính | Model mainboard thử đầu tiên, hỗ trợ báo pin qua SMBus, firmware và OS mục tiêu |
| 3. Host phụ | Cấu hình desktop thiếu SMBus, định dạng USB HID và tiêu chí Windows nhận pin |
| 4. Xử lý chung | Mẫu dữ liệu, độ trễ, thời hạn mẫu, hành vi lỗi và phục hồi |
| 5. Dự án mới | Thống nhất cấu trúc mã, SDK, toolchain và cách build trước khi trình thực thi |
| 6. Kiểm chứng A | Chốt [ca kiểm chứng](../verification/BATTERY.md) và điều kiện chuyển sang B |
| 7. Giai đoạn B | Chọn phương pháp đo, hiệu chuẩn và đánh giá sai số SOC |

Phạm vi cấp điện, chuyển nguồn và sạc cần thảo luận riêng. Chưa có đề xuất triển khai phần đó trong đợt Context này.

### Kiểm tra trước khi tái sử dụng

- **USB HID · V06–V07.** Đối chiếu [sai khác ID 1](../knowledge/MEMORY.md#sai-khác-ở-input-report-id-1) trước khi dùng lại logic cũ. Kiểm tra độ dài, thứ tự trường, bit trạng thái và dấu. Khi được phép thử, so sánh gói IN và GET_REPORT với cùng mẫu nguồn rồi kiểm tra hiển thị trên Windows.
- **Build · V01.** SETUP-003-G1 tạm hoãn. Chọn compiler cho công cụ Windows, xác minh pioasm và picotool chạy được dưới chính sách hiện tại của máy, rồi kiểm chứng riêng ELF và UF2. Xem [đối chứng B550](../knowledge/MEMORY.md#môi-trường-build-trên-b550).

Hai việc trên có thể xử lý độc lập với thảo luận Q7. Cần duyệt riêng trước khi thay đổi môi trường, build hoặc truy cập thiết bị.
