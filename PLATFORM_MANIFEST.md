---
id: CTX-TPL-MANIFEST-001
title: "Nhận diện Platform khi clone Template_Project_Kn45nb"
version: "1.3.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T21:34:09+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Nhận diện Platform khi clone

**Raspberry Pi Pico (W) · RP2040 · tùy chọn.** Tra [PLATFORM.yaml](.platform/raspberry-pi-pico/PLATFORM.yaml) để biết phiên bản, thư viện, giấy phép và phạm vi kiểm chứng. Đường dẫn tính từ gốc repo. Các hành động dưới đây là khuyến nghị cho User và AI khi tạo dự án mới, không cấp quyền ghi hoặc xóa.

Nếu tiếp tục phát triển Template gốc, dùng [bàn giao](.context/HANDOFF.md). Với dự án con đã có dữ liệu, đối chiếu [mục đích phiên](.context/conventions/WORKFLOW.md#mục-đích-phiên) trước khi đề xuất đặt lại bất kỳ tệp nào.

1. Xác định tên dự án mới, Platform, bo đích nếu có và tính năng cần dùng. Đối chiếu cây Git hiện tại với bảng dưới.
2. Chọn cột tương ứng, kiểm tra phụ thuộc và trình danh sách thay đổi theo [AGENTS](AGENTS.md). Nếu chưa rõ mục đích của tệp, chọn `REVIEW`.
3. Sau khi được duyệt và thực hiện, rà liên kết, tên dự án, tài liệu bàn giao và cấu hình build. Kiểm chứng trên checkout sạch trước khi công bố khả năng build offline.

## Chọn tài nguyên

`KEEP` giữ lại, `RESET` khởi tạo lại dữ liệu, `REPLACE` thay theo đích, `REVIEW` xem từng phần, `REMOVE` đề xuất loại khỏi bản mới sau khi duyệt. Phân loại theo thành phần sở hữu và nhu cầu của dự án đích.

| Tài nguyên | Loại | Pico (W) mới | Đích khác | Lưu ý |
| --- | --- | --- | --- | --- |
| [Hướng dẫn Core](.core/CHANGELOG.md) | CORE | KEEP | KEEP | Giữ hướng dẫn. Không kế thừa phê duyệt cụ thể |
| [Hồ sơ Pico (W)](.platform/raspberry-pi-pico/PLATFORM.yaml) | PLATFORM | REVIEW | REPLACE | Đối chiếu đường dẫn và chọn Platform đích |
| [SDK trong Platform](.platform/raspberry-pi-pico/sdk/pico-sdk-master/) | PLATFORM | REVIEW | REMOVE | Giữ toàn bộ thông báo giấy phép, kiểm tra phụ thuộc trước khi thay |
| [TheBatteryB.c](TheBatteryB.c), `LIB/` | LEGACY | REVIEW | REMOVE | Mã pin cũ ở gốc repo. Chỉ đọc tệp chứa main theo chính sách truy cập |
| `CMakeLists.txt`, `pico_sdk_import.cmake`, `blink.pio`, `.vscode/`, `.map` | MIXED | REVIEW | REVIEW | Rà cấu hình build và IDE trước khi dùng cho dự án mới |
| Tên, mục tiêu, Q&A, phân công, kết quả và quyền đã cấp | PROJECT | RESET | RESET | Không kế thừa phê duyệt hoặc số đo cũ |
| [.gitignore](.gitignore), tài liệu dùng chung có ví dụ riêng | MIXED | REVIEW | REVIEW | Tách theo bảng bên dưới |
| `.tool/`, `.dl/` | LOCAL | REVIEW | REPLACE | Git bỏ qua, chưa xác nhận có trên máy |
| `build-offline/`, `build-pico/`, `build/` | GENERATED | REMOVE | REMOVE | Git bỏ qua, không dùng sản phẩm cũ làm bằng chứng |

## Phụ thuộc và giới hạn

[PLATFORM.yaml](.platform/raspberry-pi-pico/PLATFORM.yaml) là nguồn kiểm kê chính. CMake nạp SDK theo đường dẫn tương đối. Sau khi chuyển Platform, kiểm tra SDK trong cache mới, cấu hình IDE và các tệp import. Không sao chép đường dẫn máy nguồn. Với công cụ ngoài, ghi phiên bản đã thử, nguồn, quyền phân phối, cách cài và lệnh kiểm tra sau khi xác minh.

Xem [hướng dẫn build](README.md#build-firmware-tham-khảo), [mốc P3.0 trước khi chuyển SDK](.context/management/PROGRESS.md#p30--rà-phụ-thuộc) và [ghi chú B550](.context/knowledge/MEMORY.md#môi-trường-build-trên-b550). Kiểm tra riêng build offline, ELF, UF2 và thử bo khi được duyệt.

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
