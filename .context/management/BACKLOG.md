---
id: CTX-TBB-BACKLOG-001
title: "Việc còn mở"
version: "2.2.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T21:14:07+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Việc còn mở

## Theo dõi lộ trình

[P1 và P2 đã hoàn thành](PROGRESS.md). Theo [lộ trình P1–P9](../PROJECT.md#lộ-trình), bước tiếp theo là chuẩn bị P3. Các giai đoạn P3–P9 chưa triển khai.

## P3 · Tách Core, Platform và Project

1. Đối chiếu [cây đích trong ADR-0015](../decisions/ADR-0015.md) với checkout và [Manifest](../../PLATFORM_MANIFEST.md). Lập bảng nguồn → đích, thành phần sở hữu, hành động, phụ thuộc và cách khôi phục. Tách riêng tệp chứa cả quy tắc chung và ví dụ Platform.
2. Kiểm tra liên kết đến và đi, đường dẫn build, giấy phép và giới hạn truy cập. Giữ sáu bước Extended Core, Document ID và lịch sử ADR. Với tài nguyên chưa được phép đọc, ghi rõ phần cần duyệt.
3. Trình từng tệp quản trị và từng nhóm mã trước khi ghi. Không tự di chuyển SDK, firmware hoặc tài liệu lưu trữ. Thử nâng cấp Core trên bản sao đã được duyệt theo V01.

## Phụ thuộc P4–P9

- **P4** — Áp dụng schema YAML và kiểm tra quy tắc hiệu lực theo [ADR-0015](../decisions/ADR-0015.md).
- **P5** — Kiểm chứng bộ sinh UUIDv7 trước khi ghi UID chính thức. Áp dụng [ADR-0014](../decisions/ADR-0014.md) cho quan hệ, chuyển phạm vi và Q&A.
- **P6** — Kiểm tra BASIC trước khi triển khai COORDINATED theo [ADR-0016](../decisions/ADR-0016.md). Cần quyền Git riêng.
- **P7** — Kiểm kê công cụ, dung lượng, phiên bản, giấy phép và phụ thuộc ngoài. Xác minh build offline trên máy mới.
- **P8–P9** — Khởi tạo dự án độc lập rồi thử tiếp tục cùng dự án trên máy thứ hai.

## Kiểm chứng Template

Các mã V01–V12 dưới đây thuộc Template. Bộ V01–V08 trong [kế hoạch pin đã lưu trữ](../verification/BATTERY.md) có phạm vi riêng.

Các ca sau là tiêu chí nghiệm thu dự kiến. P2 chưa triển khai hoặc chạy các ca này.

| Mã | Giai đoạn | Tình huống | Kết quả phải thấy |
| --- | --- | --- | --- |
| V01 | P3 | Nâng cấp Core trên một bản sao | Cấu hình Project giữ nguyên. Bản sao khác vẫn dùng phiên bản cũ |
| V02 | P4 | Project cố đổi LOCKED hoặc làm yếu RESTRICT_ONLY | Báo quy tắc nguồn và dừng phần phụ thuộc |
| V03 | P4 | Hai Platform ghi đè trái nhau | Báo xung đột, không phụ thuộc thứ tự đọc thư mục |
| V04 | P5 | Hai máy tạo cùng Code khi offline | Hai UID và hai hồ sơ còn đủ. Đổi Code có lịch sử, không làm mất liên kết |
| V05 | P5 | Đổi tên Branch, chuyển Task, tạo vòng phụ thuộc | UID giữ nguyên, đường dẫn hiển thị được tính lại, vòng bị chặn |
| V06 | P5 | Tạo Subtask cấp hai hoặc dùng phê duyệt đã hết hạn | Chặn thao tác và nêu nguyên nhân |
| V07 | P5 | Tổng Q&A từ 9 lên 11 sau đồng bộ | Trình mốc 10, không đếm lại câu đã sửa hoặc đổi Code |
| V08 | P6 | Hai máy cùng đăng ký một tệp | Chỉ một Claim được xác minh có hiệu lực |
| V09 | P6 | Máy giữ Claim mất mạng, chưa push công việc | Không tự giao lại tài nguyên hoặc ghi đè thay đổi |
| V10 | P7 | Máy mới build khi ngắt mạng | Ghi rõ công cụ ngoài, phiên bản, log và sản phẩm của lượt build. Tách thử bo khỏi build |
| V11 | P8 | Khởi tạo dự án con với Platform khác | Project UID mới, không có Claim, quyền, lỗi đường dẫn hay Q&A kế thừa nhầm |
| V12 | P9 | Mở cùng dự án trên máy thứ hai | Đúng Project UID, tiếp tục đúng Task, xác định được phần chưa đồng bộ và giới hạn quyền |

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
