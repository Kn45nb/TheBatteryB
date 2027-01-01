---
id: CTX-TBB-PROGRESS-001
title: "Tiến độ và bằng chứng"
version: "1.7.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T21:42:07+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Tiến độ và bằng chứng

## P4.0 và P4.1 · Rule Policy

Kn45nb duyệt 126–144. Bắt đầu từ `main` sạch tại `941f0e3` trên [RC14](../devices/KN45N-RC14-UD.md). [Core 0.2.0](../../.core/CHANGELOG.md) gồm 21 quy tắc trong sáu nhóm và công cụ kiểm tra năm Policy. Python 3.13.1 không có PyYAML hoặc jsonschema. Dùng cú pháp JSON của YAML 1.2 và thư viện chuẩn. Giữ Code tạm trong khi đợi P5.

- Chạy [12 kiểm thử](../../.core/scripts/tests/test_rules.py) thành công. V02 chặn sửa LOCKED và mở rộng RESTRICT_ONLY, kể cả mở lại quyền đã thu hẹp. V03 phát hiện hai giá trị thay thế xung đột ở cả hai thứ tự, báo nguồn và giữ kết quả độc lập.
- Dữ liệu Platform và Project trong V02–V03 được mô phỏng trong bộ nhớ. Khi chạy [CLI](../../README.md#kiểm-tra-rule-policy) với raspberry-pi-pico trên checkout thực tế, nhận 21 quy tắc, không có lỗi. Chưa có tùy chỉnh YAML riêng trên checkout này.
- Không cài thêm thư viện, không cấp UID, không thử build hoặc kết nối bo trong P4.

## P3.2 · SDK và môi trường build

Đợt 097–117 trên [RC14](../devices/KN45N-RC14-UD.md) bắt đầu từ `main` tại `ae240c0`. Đã chuyển 3.610 tệp (53.052.723 byte) sang `.platform/raspberry-pi-pico/sdk/pico-sdk-master/`. Đường dẫn tương đối và SHA-256 của từng tệp khớp trước khi bỏ bản cũ. CMake và VS Code dùng SDK trong repo. Giữ target, firmware, LIB và PIO. Xem [Manifest](../../PLATFORM_MANIFEST.md).

Kiểm kê 116 thấy Python 3.13.1. Chưa tìm thấy CMake, Ninja, arm-none-eabi-gcc, pioasm và picotool trong phạm vi đã kiểm tra. Không chạy 117 vì thiếu công cụ. Chưa có kết quả build hoặc thử bo. Theo dõi V10 ở P7.

## P3.3 · V01

118–125 đã đạt. Hai bản sao độc lập A và B khớp nguồn theo SHA-256 trên 3.665 tệp mỗi bản, trừ `.git`. Chỉ nâng Core A từ 0.1.0 lên 0.1.1-test bằng gói thử. Chỉ VERSION và CHANGELOG.md trong Core A thay đổi. Project và Platform của A, toàn bộ B và repo nguồn giữ nguyên trong phép thử. Kiểm tra 302 liên kết trong 35 tài liệu trên mỗi bản trước và sau nâng cấp. Đã dọn thư mục thử. Core gốc tại thời điểm V01 vẫn là 0.1.0.

## P3.0 · Rà phụ thuộc

Trên [RC14](../devices/KN45N-RC14-UD.md), nhánh `main` tại `76745f4`, working tree sạch lúc bắt đầu. 071–073 cho phép rà tĩnh 15 tệp cũ theo ba nhóm. Không chạy script, build hoặc kết nối thiết bị.

- **071 · Build và PIO.** CMake khai báo target TheBatteryB cho pico_w, dùng TheBatteryB.c và thư mục LIB, sinh header từ blink.pio, liên kết TinyUSB và CYW43. Hai khối cấu hình Extension cùng nạp pico-vscode.cmake nếu có. Bản import ở gốc khớp bản external của SDK sau chuẩn hóa xuống dòng. Import có thể đọc PICO_SDK_PATH từ môi trường và hỗ trợ tải khi bật PICO_SDK_FETCH_FROM_GIT. Không thấy tham chiếu cố định tới pico-sdk-master trong cấu hình gốc. Tệp .map là bản liệt kê cây thư mục cũ.
- **072 · IDE.** VS Code đặt PICO_SDK_PATH đến SDK trong thư mục người dùng. Phiên bản cấu hình khác SDK có trong repo. Cấu hình gồm Extension Pico, Ninja, compile_commands, tác vụ picotool và gỡ lỗi OpenOCD. Chưa xác minh phiên bản được chọn khi build. Xem [kiểm kê Platform](../../.platform/raspberry-pi-pico/PLATFORM.yaml).
- **073 · Firmware.** TheBatteryB.c dùng battery_logic.h, battery_acpi.h, battery_hid.h và usb_descriptors.h. battery_hid.h phụ thuộc battery_acpi.h, tệp này phụ thuộc battery_logic.h. tusb_config.h cấu hình TinyUSB cho RP2040. Giữ nguyên nhóm LIB và include path khi chưa thử build.

## P3.1 · Tách hướng dẫn và khai báo Platform

074–096 gồm 9 tệp mới và 14 tệp cập nhật. [Core 0.1.0](../../.core/CHANGELOG.md) chứa sáu hướng dẫn. Project giữ tài liệu đầu vào, điều kiện riêng và bảy quy tắc C. Platform lưu kiểm kê theo đường dẫn hiện tại. Giữ nguyên SDK, firmware, IDE và cấu hình build.

Kiểm chứng tĩnh gồm metadata, liên kết, ID, cặp hướng dẫn, tệp kiểm kê và phạm vi thay đổi. Kết quả các đợt sau được tổng hợp ở [P3](BACKLOG.md#p3--tách-core-platform-và-project). Kn45nb tự commit và push.

## P2 · Hoàn thành thiết kế

Kn45nb duyệt toàn bộ P2 và 064–070. Ghi Context trên [RC14](../devices/KN45N-RC14-UD.md), nhánh `main` tại `54ec797` (P1), working tree sạch trước khi ghi. Đã chốt và lưu đến STD-Q20. Câu tiếp theo nếu tiếp tục chuỗi STD là STD-Q21, mốc mặc định kế tiếp là STD-Q30.

| Mục | Kết quả |
| --- | --- |
| 064 | [ADR-0014](../decisions/ADR-0014.md) · STD-Q11–Q14, định danh và phạm vi cấp số |
| 065 | [ADR-0015](../decisions/ADR-0015.md) · STD-Q15–Q17, lưu trữ, vòng đời và kế thừa |
| 066 | [ADR-0016](../decisions/ADR-0016.md) · STD-Q18–Q20, phân công và phối hợp Device |
| 067–070 | [Chỉ mục ADR](../decisions/INDEX.md), tiến độ, [kế hoạch](BACKLOG.md) và [bàn giao](../HANDOFF.md) sang P3 |

Phạm vi kiểm chứng P2 gồm đối chiếu bản thiết kế đã duyệt, metadata, ID, liên kết, tiêu đề và đủ 12 ca trong kế hoạch. Chưa chạy ca nghiệm thu P3–P9, build, thử bo hoặc tạo Claim. Kn45nb tự commit và push.

## P1 · Chuẩn hóa Context

Kn45nb chọn phương án C theo [lộ trình P1–P9](../PROJECT.md#lộ-trình), duyệt 043–063 cho 20 tệp cập nhật và một hồ sơ Device mới. Thực hiện trên [RC14](../devices/KN45N-RC14-UD.md), nhánh `main` tại `c5170fa`, khi working tree đã có thay đổi local. Kn45nb tự commit và push.

- Đã phân biệt phát triển Template và khởi tạo dự án con trong hướng dẫn và Manifest. Ba chính sách áp dụng cho Template, giữ giới hạn truy cập firmware.
- Đã đánh dấu [bốn tài liệu lịch sử](../INDEX.md#lịch-sử-thebatteryb) là `Archived` tại chỗ, giữ ID và đường dẫn. Đã đối chiếu hai hồ sơ Device theo mốc quan sát.
- Kiểm tra tĩnh trên bộ tài liệu P1 gồm metadata, ID duy nhất, liên kết, heading và đường dẫn cho hai mục đích mở phiên. Chưa thử khởi tạo dự án con, build hoặc chạy trên bo.

P1 đã bàn giao sang P2 tại STD-Q11. Việc duyệt P1 không tăng bộ đếm STD.

## Chuyển bản Template sang main

Kn45nb duyệt 1A, 2A, 3B và 4A. Dùng nội dung `9e50319` để thay working tree của `main` tại `c5170fa` trong `Template_Project_Kn45nb`. Firmware tham khảo nằm ở gốc repo. Kn45nb tự commit và push. Những mốc nhánh và đường dẫn cũ dưới đây ghi lại lịch sử.

## Template_Project_Kn45nb · STD-Q01–Q10

Kn45nb duyệt 031–042 để ghi tài liệu local trên `New-Build`, máy `KN45N-RC14-UD`. Trước khi ghi, working tree sạch. HEAD và GitHub cùng ở `4e81e33`. Thư mục local khi đó là TheBatteryB.

| Phạm vi | Kết quả |
| --- | --- |
| STD-Q01–Q05 | [Core, Platform và quy tắc](../decisions/ADR-0012.md) |
| STD-Q06–Q10 | [Công việc, Device và bộ đếm](../decisions/ADR-0013.md) |
| Kiểm kê | [Manifest](../../PLATFORM_MANIFEST.md) đối chiếu cây Git, phiên bản SDK, thư viện và các đường dẫn bị bỏ qua |

Đợt này đã ghi đến STD-Q10 và bàn giao cho chuỗi STD-Q11–Q20. Chưa triển khai Core, Claim/Release hay bộ công cụ offline. Đợt này không build, thử bo hoặc thay đổi mã nguồn. Các mục dưới đây là lịch sử TheBatteryB.

## Rà soát 021–029 trên New-Build

Commit local `4714082` ghi đủ 20 tệp của đợt 001–020. Khi bắt đầu đợt dọn tài liệu trên KN45N-B550-ARP, working tree sạch. Chưa xác minh trực tiếp trạng thái GitHub.

Kn45nb chọn phương án A, giữ nguyên cây `TheBatteryB/`. Đã chuyển thông tin kỹ thuật từ bản bàn giao tại `4714082` sang [ghi chú](../knowledge/MEMORY.md) và [backlog](BACKLOG.md#kiểm-tra-trước-khi-tái-sử-dụng). Các nhận xét về HID và công cụ build là bằng chứng lịch sử. Đợt này chỉ cập nhật tài liệu local, chưa thử lại trên máy hoặc bo.

## Khởi tạo trên New-Build

Tại HEAD local `5fcdb14` trên [KN45N-B550-ARP](../devices/KN45N-B550-ARP.md), Kn45nb duyệt 001–020 và xác nhận tích hợp 5 tệp có sẵn, tạo 15 tệp còn thiếu trên New-Build. Nhánh này có bộ quản trị TheBatteryB riêng. Đợt này giữ nguyên bản bàn giao cũ và cây firmware tham khảo.

| Q&A | Kết quả đã xác nhận |
| --- | --- |
| Q1 | Pin vật lý, ưu tiên SMBus, hướng phụ cho desktop thiếu SMBus |
| Q2 | Kế thừa quy trình, khởi tạo lại kiến thức kỹ thuật và quyền theo dự án |
| Q3 | Đã có logic gốc, chưa build |
| Q4–Q5 | Chỉ tham khảo tệp chứa main trong cây cũ. Phạm vi sửa gồm AGENTS.md và .context/ |
| Q6 | [BMS trước, đo trực tiếp sau](../decisions/ADR-0011.md) |

## Bằng chứng và giới hạn

Trong [TheBatteryB.c](../../TheBatteryB.c), vòng lặp gọi `tud_task()`, cập nhật logic bằng `battery_logic_tick()` và gọi `battery_send_report()` theo lịch HID 250 ms. Các tên _BIX và _BST xuất hiện trong mã. Chưa có bằng chứng Windows nhận pin qua ACPI, SMBus hoặc HID.

Chưa build firmware mới, chưa xác minh giao tiếp với BMS, chưa nạp bo hoặc đo trên thiết bị. Các mục [V01–V08](../verification/BATTERY.md) đều chờ thực hiện. Xem [bàn giao](../HANDOFF.md).
