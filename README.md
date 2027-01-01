---
id: CTX-TPL-README-001
title: "Template_Project_Kn45nb"
version: "1.4.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T21:42:07+07:00"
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
| Core | [0.2.0](.core/CHANGELOG.md) | Sáu nhóm quy tắc và hướng dẫn. Nâng cấp thủ công theo từng dự án |
| Platform | [Pico (W)](.platform/raspberry-pi-pico/PLATFORM.yaml) | Kiểm kê SDK, công cụ, giấy phép và phần chưa kiểm chứng |
| Project | [Context](.context/INDEX.md) | Mục tiêu, quyền, tùy chỉnh, quyết định và bàn giao riêng |

## Kiểm tra Rule Policy

Từ gốc repo, dùng Python 3.13 (đã thử 3.13.1). [Công cụ](.core/scripts/rules.py) chỉ đọc, chạy offline với thư viện chuẩn. Dùng YAML 1.2 theo cú pháp JSON như [nhóm workflow](.core/rules/workflow/RULES.yaml). Dùng dấu nháy kép cho khóa và chuỗi, không dùng chú thích hoặc YAML dạng thụt dòng. Bộ kiểm tra chỉ hỗ trợ các từ khóa trong [schema đi kèm](.core/schemas/RULES.schema.json).

```powershell
python -B .core/scripts/rules.py --platform raspberry-pi-pico
python -B .core/scripts/tests/test_rules.py -v
```

Công cụ nạp sáu nhóm Core, tiếp đến các Platform chỉ định bằng cách lặp `--platform`, cuối cùng là Project. Bỏ tùy chọn để chạy Core và Project. Không tự chọn Platform. Mỗi nhóm có một RULES.yaml ở các vị trí sau.

- Core dùng `.core/rules/<group>/RULES.yaml`.
- Platform dùng `.platform/<name>/rules/<group>/RULES.yaml`.
- Project dùng `.context/overrides/<group>/RULES.yaml`.

Quy tắc mới cần Code duy nhất và GUIDE.md cùng thư mục. Khi thay đổi giá trị kế thừa chỉ ghi target và value. Ví dụ cho Project muốn rà Context sau mỗi 5 câu, trong `.context/overrides/workflow/RULES.yaml` sau khi được duyệt.

```json
{
  "schema_version": "0.2.0",
  "rules": [
    {"target": "workflow.qa_interval", "value": 5}
  ]
}
```

| Policy | Giá trị và cách hợp nhất |
| --- | --- |
| LOCKED | Giữ nguyên boolean |
| RESTRICT_ONLY | Gửi tập con đầy đủ. Lấy giao giữa các Platform |
| EXTEND_ONLY | Gửi tập mở rộng đầy đủ. Lấy hợp các mã chuỗi duy nhất |
| OVERRIDABLE | Thay chuỗi khác rỗng. Các Platform phải thống nhất |
| CONFIGURABLE | Số nguyên dương. Các Platform phải thống nhất |

Đọc `effective` và `sources` để biết giá trị cùng chuỗi nguồn. Mã thoát 0 khi hợp lệ, 1 khi có xung đột hoặc vi phạm Policy, 2 khi đầu vào không hợp lệ. Với mã 1, xem `errors`, dừng phần phụ thuộc và chỉ dùng kết quả độc lập còn lại. Với mã 2, dừng áp dụng toàn bộ lần nạp. Luôn đối chiếu GUIDE.md và các giới hạn riêng của Project. Công cụ không cấp quyền hay tự sửa tệp.

Core 0.2.0 dùng Code tạm trong target. Chờ P5 kiểm chứng UUIDv7 trước khi tạo liên kết chính thức theo UID. Không đổi Code đang được tham chiếu trong thời gian này.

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
