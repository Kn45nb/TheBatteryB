---
id: CTX-TPL-README-001
title: "Template_Project_Kn45nb"
version: "1.3.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T21:34:09+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Template_Project_Kn45nb

Mẫu dự án phần mềm của Kn45nb đang được thiết kế trên [nhánh main](https://github.com/Kn45nb/Template_Project_Kn45nb/tree/main). Mục tiêu là dùng chung quy trình làm việc giữa nhiều dự án và nhiều máy. Mỗi dự án giữ phiên bản Core riêng và chủ động chọn Platform.

## Chọn cách sử dụng

| Mục đích | Bắt đầu ở đâu |
| --- | --- |
| Phát triển Template gốc | Đọc [lộ trình P1–P9](.context/PROJECT.md#lộ-trình), [quyết định](.context/decisions/INDEX.md) và [bàn giao](.context/HANDOFF.md). |
| Tạo dự án mới từ bản clone | Đọc [Manifest](PLATFORM_MANIFEST.md) và làm theo các bước dưới đây. |
| Tiếp tục dự án con | Dùng Context và bàn giao của dự án con. |

## Khi clone để tạo dự án mới

1. Đọc [AGENTS](AGENTS.md) và [chỉ mục Context](.context/INDEX.md). Xác định tên, mục tiêu, thư mục và Platform đích.
2. Dùng [bảng tài nguyên](PLATFORM_MANIFEST.md#chọn-tài-nguyên) để chọn phần giữ lại, thay thế hoặc đề xuất loại bỏ. Rà giấy phép và phụ thuộc.
3. Trình duyệt thay đổi theo [quy trình](.context/conventions/WORKFLOW.md#mục-đích-phiên). Khởi tạo tiến độ, quyền và bàn giao riêng. Kiểm tra lại đường dẫn và khả năng build trên máy đích.

## Ba lớp trong checkout

| Lớp | Nguồn | Cách dùng |
| --- | --- | --- |
| Core | [0.1.0](.core/CHANGELOG.md) | Sáu hướng dẫn dùng chung. Nâng cấp thủ công theo từng dự án |
| Platform | [Pico (W)](.platform/raspberry-pi-pico/PLATFORM.yaml) | Kiểm kê SDK, công cụ, giấy phép và phần chưa kiểm chứng |
| Project | [Context](.context/INDEX.md) | Mục tiêu, quyền, tùy chỉnh, quyết định và bàn giao riêng |

## Build firmware tham khảo

Đích mặc định là `TheBatteryB` trên Pico W. CMake nạp [SDK trong Platform](.platform/raspberry-pi-pico/sdk/pico-sdk-master/) từ gốc checkout, không cần Pico Extension. Sau khi đổi checkout hoặc từ bản cũ, dùng thư mục build mới. Không dùng lại cache chứa đường dẫn SDK trước P3.2.

Cần CMake, Ninja và Arm GNU Toolchain trên PATH. Cần pioasm tương thích SDK hoặc trình biên dịch C++ trên máy để dựng pioasm từ mã đi kèm. Xem [kiểm kê và tình trạng xác minh](.platform/raspberry-pi-pico/PLATFORM.yaml) trước khi chạy. Ví dụ từ gốc repo khi đã có các công cụ và quyền build:

```powershell
cmake -S . -B build-pico -G Ninja
cmake --build build-pico
```

- Kiểm tra `PICO_SDK_PATH` trong `build-pico/CMakeCache.txt` và sản phẩm của chính lượt build. ELF dự kiến là `build-pico/TheBatteryB.elf`.
- Khi không tìm thấy picotool local, cấu hình tắt UF2. Muốn tạo UF2, dùng picotool tương thích trên PATH hoặc truyền `-DLOCAL_PICOTOOL=<đường dẫn>` khi cấu hình lại. Có thể chọn pioasm qua `-DLOCAL_PIOASM=<đường dẫn>`. Dùng `-DPICO_NO_PICOTOOL=ON` để chủ động bỏ UF2.
- Trong VS Code, task `Compile Project` gọi cấu hình rồi build. Các extension được gợi ý là tùy chọn cho CLI. Nạp, reset và gỡ lỗi là thao tác riêng, đòi hỏi thiết bị và công cụ tương ứng. Cấu hình debug dùng RP2040, Cortex-Debug, OpenOCD và Arm GDB.

## Giới hạn hiện tại

Template đang phát triển. Chưa đóng gói toolchain hoặc kiểm chứng build offline trên máy mới. Khởi tạo dự án con và điều phối công việc vẫn thủ công. [TheBatteryB.c](TheBatteryB.c) và `LIB/` là firmware tham khảo từ dự án pin cũ.
