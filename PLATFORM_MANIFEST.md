---
id: CTX-TPL-MANIFEST-001
title: "Nhận diện Platform khi clone Template_Project_Kn45nb"
version: "1.1.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T21:02:27+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Nhận diện Platform khi clone

**Raspberry Pi Pico (W) · RP2040 · tùy chọn.** Kiểm kê theo bản Template `9e50319` dùng cho nhánh `main`. Đường dẫn tính từ gốc repo. Các hành động dưới đây là khuyến nghị cho User và AI khi tạo dự án mới, không cấp quyền ghi hoặc xóa.

Nếu tiếp tục phát triển Template gốc, dùng [bàn giao](.context/HANDOFF.md). Với dự án con đã có dữ liệu, đối chiếu [mục đích phiên](.context/conventions/WORKFLOW.md#mục-đích-phiên) trước khi đề xuất đặt lại bất kỳ tệp nào.

1. Xác định tên dự án mới, Platform, bo đích nếu có và tính năng cần dùng. Đối chiếu cây Git hiện tại với bảng dưới.
2. Chọn cột tương ứng, kiểm tra phụ thuộc và trình danh sách thay đổi theo [AGENTS](AGENTS.md). Nếu chưa rõ mục đích của tệp, chọn `REVIEW`.
3. Sau khi được duyệt và thực hiện, rà liên kết, tên dự án, tài liệu bàn giao và cấu hình build. Kiểm chứng trên checkout sạch trước khi công bố khả năng build offline.

## Chọn tài nguyên

`KEEP` giữ lại, `RESET` khởi tạo lại dữ liệu, `REPLACE` thay theo đích, `REVIEW` xem từng phần, `REMOVE` đề xuất loại khỏi bản mới sau khi duyệt. Phân loại theo chức năng, kể cả khi chưa có thư mục Core riêng.

| Tài nguyên | Loại | Pico (W) mới | Đích khác | Lưu ý |
| --- | --- | --- | --- | --- |
| Quy tắc chung, mẫu quy trình và phê duyệt | CORE | KEEP | KEEP | Tách ví dụ đặc thù trước khi dùng |
| [pico-sdk-master/](pico-sdk-master/) | PLATFORM | REVIEW | REMOVE | SDK 2.3.1 theo [khai báo phiên bản](pico-sdk-master/pico_sdk_version.cmake) |
| [tinyusb](pico-sdk-master/lib/tinyusb/) | PLATFORM | REVIEW | REMOVE | Thành phần USB trong SDK |
| [cyw43-driver](pico-sdk-master/lib/cyw43-driver/) | PLATFORM | REVIEW | REMOVE | Xem nhu cầu CYW43 trên Pico W |
| [TheBatteryB.c](TheBatteryB.c), `LIB/` | LEGACY | REVIEW | REMOVE | Mã pin cũ ở gốc repo. Chỉ đọc tệp chứa main theo chính sách truy cập |
| `CMakeLists.txt`, `pico_sdk_import.cmake`, `blink.pio`, `.vscode/`, `.map` | MIXED | REVIEW | REVIEW | Rà cấu hình build và IDE trước khi dùng cho dự án mới |
| Tên, mục tiêu, Q&A, phân công, kết quả và quyền đã cấp | PROJECT | RESET | RESET | Không kế thừa phê duyệt hoặc số đo cũ |
| [.gitignore](.gitignore), tài liệu dùng chung có ví dụ riêng | MIXED | REVIEW | REVIEW | Tách theo bảng bên dưới |
| `.tool/`, `.dl/` | LOCAL | REVIEW | REPLACE | Git bỏ qua, chưa xác nhận có trên máy |
| `build-offline/` | GENERATED | REMOVE | REMOVE | Git bỏ qua, không dùng sản phẩm cũ làm bằng chứng |

## Phụ thuộc và giới hạn

- Git theo dõi mã TinyUSB và CYW43. [Danh sách thư viện SDK](pico-sdk-master/.gitmodules) còn nhắc tới lwIP, Mbed TLS và BTstack. Ba cây này chưa có trong Git ở mốc kiểm kê. Đối chiếu tính năng mạng, TLS và Bluetooth trước khi chọn.
- Chưa có bộ công cụ build độc lập đóng gói ở gốc repo. Kiểm tra Arm GNU Toolchain, CMake, Ninja, pioasm và picotool theo cấu hình đích. Chưa chốt nhu cầu và phiên bản Python. Ghi phiên bản thực tế, nguồn, giấy phép, cách cài và lệnh kiểm tra từng phụ thuộc ngoài.
- [Ghi chú B550](.context/knowledge/MEMORY.md#môi-trường-build-trên-b550) ghi nhận Smart App Control từng chặn công cụ. Cần thử trên máy đích, kiểm tra riêng ELF, UF2 và thử bo. Chưa xác nhận clone xong có thể build.

## Tài liệu cần rà khi tạo dự án con

Các đường dẫn dưới đây tính từ `.context/` trừ nhóm ở gốc. Giữ chính sách chung khi thay phần riêng.

| Nhóm | Tệp | Cách xử lý |
| --- | --- | --- |
| Gốc | [README](README.md), [AGENTS](AGENTS.md), [Manifest](PLATFORM_MANIFEST.md) | Đổi tên, mục tiêu, đường dẫn và danh sách Platform. Rà [LICENSE](LICENSE) và giấy phép thành phần |
| Điều hướng | [INDEX](.context/INDEX.md), [PROJECT](.context/PROJECT.md), [HANDOFF](.context/HANDOFF.md) | Đặt điểm bắt đầu của dự án con |
| Quy trình | [WORKFLOW](.context/conventions/WORKFLOW.md), [CODING](.context/conventions/CODING.md), [DOCUMENTATION](.context/conventions/DOCUMENTATION.md) | Giữ quy tắc dùng chung, thay ví dụ Pico SDK, HID, chuỗi STD và pin |
| Quản trị | [ACCESS_POLICY](.context/governance/ACCESS_POLICY.md), [PERMISSIONS](.context/governance/PERMISSIONS.md), [SECURITY](.context/governance/SECURITY.md) | Rà phạm vi firmware ở gốc repo, USB, BMS, định danh và quyền theo dự án |
| Kiến trúc pin | [SYSTEM](.context/architecture/SYSTEM.md), [modules](.context/modules/INDEX.md), [BATTERY](.context/verification/BATTERY.md) | Archived. Chỉ tham khảo nếu dự án đích cần pin, SMBus hoặc HID |
| Quyết định | [Chỉ mục](.context/decisions/INDEX.md), [ADR-0011](.context/decisions/ADR-0011.md) | Tách lịch sử BMS khỏi thiết kế mẫu |
| Công việc | [PROGRESS](.context/management/PROGRESS.md), [BACKLOG](.context/management/BACKLOG.md) | Khởi tạo tiến độ và việc cần làm mới |
| Máy và kinh nghiệm | [Device](.context/devices/INDEX.md), [B550](.context/devices/KN45N-B550-ARP.md), [RC14](.context/devices/KN45N-RC14-UD.md), [MEMORY](.context/knowledge/MEMORY.md) | Xác minh máy hiện tại, tách cách trao đổi khỏi lịch sử HID và build |

## Kiểm tra sau khi khởi tạo

- README, PROJECT và HANDOFF cùng mô tả dự án đích. Phiên đầu tiên dẫn tới công việc của dự án con.
- Kiểm tra liên kết sau khi thay SDK hoặc firmware. Các mục `Archived` không xuất hiện trong danh sách việc phải làm.
- Ghi phiên bản Core khi có bản phát hành, các phụ thuộc ngoài và kết quả thực tế. Chưa có lệnh tự động dọn dự án hoặc đóng gói môi trường.
