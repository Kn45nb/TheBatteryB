---
id: CTX-PROJECT-001
title: "RBP_PicoW — Project Overview"
version: "2.3.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2026-12-29T05:42:56+07:00"
updated_by: Codex
device: "KN45N-B550-ARP"
---

# RBP_PicoW · Tổng quan dự án

`Kn45nb/RBP_PicoW` là dự án firmware C của @Kn45nb cho Raspberry Pi Pico W (RP2040). Mục tiêu là dùng Core 0 để người dùng duyệt menu và điều khiển tác vụ trên Core 1. Mỗi lần Core 1 chỉ chạy một task. Đợt triển khai menu đầu tiên dự kiến dùng [Task0 và TaskTemplate](modules/INDEX.md#tasktemplate), sau đó mới mở rộng danh mục.

Đây là bước 3 của [Extended Core](INDEX.md#extended-core). Sau khi đọc tổng quan, tiếp tục với [WORKFLOW](conventions/WORKFLOW.md), [PROGRESS](management/PROGRESS.md) và [HANDOFF](HANDOFF.md).

## Firmware tại mốc đối chiếu

Mã nguồn được đối chiếu tại commit local `9591329` trên nhánh `Menu-task-🤯`. PR #3 từ `2OLED` đã hợp nhất tại `44abe6e`, tài liệu bàn giao cũ được thêm tại `5b8092b`. Mốc này mô tả mã trong checkout. Phiên bản đang chạy trên bo chưa được xác minh.

[Luồng hiện tại](architecture/SYSTEM.md) · [Giao diện module](modules/INDEX.md)

**Luồng hiện tại.** Core 0 đọc nút và gửi yêu cầu. Khi bộ điều phối nhận lệnh chạy, Core 0 đánh thức Core 1 qua semaphore. Core 1 thực hiện từng bước cho đến khi task tự kết thúc hoặc nhận yêu cầu dừng, thu hồi tài nguyên rồi trở về trạng thái chờ.

| Thành phần | Trách nhiệm và giới hạn |
| --- | --- |
| [main.c](../main.c) | Core 0 quét GPIO theo lịch 1 ms và điều khiển LED CYW43. Core 1 chờ semaphore khi rảnh, nghỉ 50 µs giữa các bước còn việc. |
| [task.h](../.mod/Task/task.h) và [task.c](../.mod/Task/task.c) | Mỗi `task_t` ghép bảng hàm `task_ops_t` với trạng thái riêng. Critical section bảo vệ trạng thái dùng chung. `task_try_commit()` chỉ cho phép bàn giao ngắn khi đang chạy. |
| [Task1](../.mod/Task1/task1.c) | Dựng hình vuông quay thuận chiều kim đồng hồ 5 giây/vòng trên OLED 1 và bộ đếm giây trên OLED 2. Truyền song song bằng hai kênh DMA, luân phiên hai cặp đệm A/B theo lịch 30 Hz. Lỗi mở hoặc truyền ở một màn có thể kết thúc cả task. |
| [Task2](../.mod/Task2/task2.c) | Thử thời gian một lượt tối đa 1.000 ms, có thể dừng sớm. Task3 chưa có trong cây mã ứng dụng. |
| [ssd1308.h](../.lib/SSD1308/ssd1308.h) và [ssd1308.c](../.lib/SSD1308/ssd1308.c) | Driver cung cấp đường truyền chờ và bất đồng bộ. Task1 mở bus bằng `ssd1308_open()`, lặp chuẩn bị, gửi và kiểm tra truyền, rồi gọi `ssd1308_close()` khi dừng. Font hiện có các chữ số. |

### Phần cứng và tín hiệu

| Thiết bị | Kết nối | Hành vi hiện tại |
| --- | --- | --- |
| A và B | GP10 và GP11, kéo lên, nhấn mức thấp | Gọi trực tiếp Task1 và Task2, khóa riêng 500 ms. |
| ButtonC | GP12, kéo lên, nhấn mức thấp | Yêu cầu dừng sau 5 ms nhấn ổn định. Cần nhả ổn định 5 ms để nhận lần tiếp theo. |
| LED onboard | CYW43 | Nhịp thường 1 Hz. A+B cùng lượt quét báo 3 nháy nhanh, chọn task khác khi bận báo 2 nháy. Mỗi nháy sáng 100 ms, nghỉ 100 ms giữa hai nháy. |
| OLED 1 | I²C0, SDA GP4, SCL GP5 | SSD1308 128 × 64, địa chỉ 7 bit `0x3C`, 400 kHz. |
| OLED 2 | I²C1, SDA GP6, SCL GP7 | Cùng loại, địa chỉ và tốc độ với OLED 1 trên bus độc lập. |

Mỗi ảnh đơn sắc gồm 8 trang, tổng cộng 1.024 byte dữ liệu pixel. Chỉ ghi lại đệm truyền sau khi DMA ngừng đọc. Khi dừng nhanh, Task1 hủy truyền và trả kênh, OLED có thể giữ một phần khung cuối. Bộ điều phối chỉ về `IDLE` sau `TASK_STOP_DONE`. Trạng thái `STOP_FAULT` chặn lượt mới khi chưa xác nhận dọn xong.

## Đích phát triển

### Quyết định đã chốt

| Phạm vi | Hành vi mục tiêu |
| --- | --- |
| Core 0 | Khởi động vào menu, sở hữu OLED riêng và tiếp tục nhận nút khi Core 1 bận. PIO + DMA lấy mẫu A/B/C. Dựng và truyền Full Frame liên tục ở mục tiêu 30 FPS. |
| Điều hướng | A/C đi trái/phải theo vòng tròn, giữ để cuộn 300 ms/mục. B chọn hoặc yêu cầu dừng. A+C cùng giữ đủ 100 ms chọn Sleeping. Xem [điều kiện và ngưỡng chính xác](decisions/ADR-0002.md#input-và-điều-hướng). |
| Giao diện | [Split Layout](decisions/ADR-0004.md) dùng text tĩnh. [Chuyển mục](decisions/ADR-0006.md) 200 ms chỉ di chuyển icon. [Press Animation](decisions/ADR-0007.md) 167 ms thay đảo màu. H1 báo trạng thái, Busy và lỗi tổng quát. [Footer](decisions/ADR-0009.md#h1-và-footer) chia cố định 12 ký tự dữ liệu và 8 ký tự lỗi. |
| Giao tiếp | [Hai vùng nhớ](architecture/SYSTEM.md#hai-vùng-giao-tiếp) tách quyền ghi. Core 0 kiểm tra mỗi 1 ms. Core 1 công bố ACK trước khi chạy. [Hai Heartbeat](decisions/ADR-0010.md) chỉ cảnh báo khi quá hạn. |
| Force Stop | [Core 1 phục hồi](decisions/ADR-0008.md) trên Stack riêng. Sau khi thành công và chờ an toàn, Core 0 reset Core 1 lần hai để trở về Normal Stack. |
| Core 1 | Viết mới nội dung task và cách gọi. Chỉ nhận task tiếp theo khi lượt trước đã kết thúc và trả tài nguyên an toàn. Mỗi task chịu trách nhiệm về quy trình dừng của mình. |

Quyền sở hữu OLED riêng của Core 0 thay thế ý tưởng bàn giao màn menu cho Task1 trong [tài liệu lịch sử](../PROJECT_CONTEXT.md). Task1 dùng một màn khác là ví dụ. Xem [quyết định thiết kế](decisions/INDEX.md#đã-xác-nhận).

### Giới hạn và vấn đề đang thảo luận

- **Giao tiếp liên core.** API hiện tại chưa cung cấp đầy đủ trạng thái cho menu hoặc lệnh ép dừng riêng. Cần phân biệt gửi yêu cầu dừng với xác nhận đã dừng, tránh hủy nhầm lượt chạy.
- **Input và hiển thị.** Lịch 30 FPS tương ứng khoảng 33,33 ms/khung. Cần đo trên Pico khi triển khai. Tần số PIO, kích thước vòng đệm, cách xử lý tràn, phân bổ bus và kênh DMA cho menu vẫn là [đề xuất](decisions/INDEX.md#còn-ở-mức-đề-xuất).
- **UX/UI và task.** [Runtime Data và ép hủy](decisions/ADR-0005.md) đã chốt yêu cầu, gồm rủi ro hỏng dữ liệu khi ép hủy. Còn mở các trường hợp H1 đổi trạng thái, cách dùng F1/F2 cho bộ đếm Task0, API, xử lý khi phục hồi thất bại, Sleeping và nội dung Task1–3. Xem [Backlog](management/BACKLOG.md).
- **Mở rộng.** Khi thêm module, xác định giao diện, chủ sở hữu tài nguyên, điểm dừng và cách kiểm thử. Đối chiếu [quy ước lập trình](conventions/CODING.md#module-api-và-dependency) và cập nhật nguồn, đường dẫn header, thư viện liên kết trong [CMakeLists.txt](../CMakeLists.txt) theo phạm vi đã duyệt.

## Công cụ và kiểm chứng

Target `main` dùng board `pico_w` và [Pico SDK 2.3.1](../pico-sdk-master/pico_sdk_version.cmake) trong repo. Bộ công cụ build offline Windows x64 theo dự án gồm Arm GNU Toolchain 15.3.rel2, CMake 4.5.1, Ninja 1.13.2, Python 3, pioasm và picotool 2.3.1. Thư mục `.tool/` và cache build được chuẩn bị riêng trên từng máy. Xem [môi trường build](devices/KN45N-RC14-UD.md#môi-trường-build).

Từ gốc checkout, [build-offline.cmd](../build-offline.cmd) hỗ trợ hai chế độ.

| Lệnh PowerShell | Kết quả cần kiểm tra |
| --- | --- |
| `.\build-offline.cmd check` | Biên dịch và liên kết thành `build-offline/main.elf`. UF2 có sẵn có thể thuộc lần build trước. |
| `.\build-offline.cmd` | Sau khi build và chuyển đổi thành công, xuất `build-offline/main.uf2`. |

Xem [README](../README.md) về đấu nối, build và nạp. Đối chiếu [kinh nghiệm và sự cố](knowledge/MEMORY.md#sự-cố-và-bằng-chứng) khi kiểm tra lỗi. Mã của Kn45nb theo [RBP_PicoW Noncommercial License 1.0](../LICENSE). SDK và các thành phần bên thứ ba áp dụng giấy phép riêng.
