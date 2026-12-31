# TheBatteryB · Bàn giao cho chat mới

## Phân biệt dự án cũ và dự án mới

**Dự án cũ dùng Extension RBP (Raspberry Pi Pico cho VS Code).** Mã trong [TheBatteryB/](TheBatteryB/) tại `D:\GIT\TheBatteryB\TheBatteryB` chỉ dùng để tham khảo logic mô phỏng pin, cấu trúc dữ liệu ACPI và giao tiếp USB HID. Cấu hình cũ dùng công cụ trong `%USERPROFILE%\.pico-sdk` và các lệnh của Extension RBP.

**Dự án mới sẽ tự thiết lập theo mẫu `RBP_PicoW`** tại `D:\GIT\RBP_PicoW`. Khi thiết lập, tham khảo cách dự án này dùng Pico SDK cục bộ trong `pico-sdk-master/`, cấu hình CMake và các script `build-offline.cmd`, `build-uf2.cmd`. Dự án mới sẽ không phụ thuộc vào Extension RBP.

## SETUP-003-F2 · Đối chứng môi trường build ngày 01/01/2027

**SETUP-003-G1 tiếp tục tạm hoãn.** Chưa chọn compiler Windows cho TheBatteryB. Dự án mới chưa được build. Trên máy `KN45N-B550-ARP`, Smart App Control (SAC) đã chặn hai công cụ phát hành sẵn `pioasm.exe` và `picotool.exe` 2.3.1 khi kiểm tra phiên bản.

### Hai quy trình của RBP_PicoW

| Quy trình | Cách tạo firmware | Bằng chứng và giới hạn |
| --- | --- | --- |
| `build-manual/` tại [0ef91c4](https://github.com/Kn45nb/RBP_PicoW/commit/0ef91c417a203b0d1faba2b84af441a78b9bafca), 27/11/2026 | CMake và Ninja dùng **Visual Studio 2022 Professional, MSVC 14.44.35207** để biên dịch `picotool` 2.3.1 cho Windows x64 với `PICOTOOL_NO_LIBUSB=1`. Arm GNU 15.3.Rel2 biên dịch firmware cho RP2040. Sau đó `picotool` chuyển ELF sang UF2. | [CMakeCache của picotool](https://github.com/Kn45nb/RBP_PicoW/blob/0ef91c4/build-manual/_deps/picotool-build/CMakeCache.txt) và [nhật ký Ninja](https://github.com/Kn45nb/RBP_PicoW/blob/0ef91c4/build-manual/.ninja_log) xác nhận cấu hình và đầu ra. Firmware thử nghiệm chỉ liên kết `pico_stdlib`. |
| `build-offline/` tại [539ae8c](https://github.com/Kn45nb/RBP_PicoW/tree/539ae8c) | [CMake](https://github.com/Kn45nb/RBP_PicoW/blob/539ae8c/CMakeLists.txt) tìm `pioasm` trong `.tool/` cho cấu hình có CYW43. [build-offline.cmd](https://github.com/Kn45nb/RBP_PicoW/blob/539ae8c/build-offline.cmd) đặt `PICO_NO_PICOTOOL=ON`. Chế độ `check` dừng sau khi tạo ELF. Chế độ đầy đủ gọi riêng `.tool/picotool/picotool.exe` để xuất UF2. | Chưa xác nhận quy trình này từng chạy thành công trên B550. Một tệp UF2 còn lại từ lần trước không chứng minh lần chạy `check` đã xuất UF2. |

### Ý nghĩa đối với TheBatteryB

- Hai bản `picotool` cùng phiên bản nhưng khác nội dung. SHA-256 của bản MSVC trong lịch sử RBP_PicoW bắt đầu bằng `d066831890d414b9`, bản phát hành trong TheBatteryB bắt đầu bằng `7c1bf5b49b3b1c3b`. Cả hai đều không có chữ ký nhúng. Chưa tìm thấy `pioasm.exe` lịch sử để so sánh.
- Commit chứa ELF và UF2 có trước thời điểm clone checkout RBP_PicoW hiện tại. [Hồ sơ RC14](https://github.com/Kn45nb/RBP_PicoW/blob/539ae8c/.context/devices/KN45N-RC14-UD.md) ghi nhận có sản phẩm build. Chưa xác định máy thực hiện lần build đó hay trạng thái SAC trên RC14. Windows từ chối truy vấn nhật ký khởi chạy tiến trình trên B550.
- Chưa tìm thấy MSVC trên B550 khi kiểm kê. Kết quả cũ cho thấy MSVC từng tạo được `picotool` dùng để xuất UF2. Vẫn cần kiểm chứng riêng khả năng chạy công cụ tự biên dịch dưới SAC trên máy hiện tại.

## Mốc mã nguồn tham khảo

Ngày đối chiếu 31/12/2026. [GitHub](https://github.com/Kn45nb/TheBatteryB) và bản local tại `D:\GIT\TheBatteryB` cùng ở nhánh `main`, commit [59f5e20](https://github.com/Kn45nb/TheBatteryB/commit/59f5e20dcb456bb2018336a22f617924cb6cc584), sau khi merge PR #2 về kết nối BMS với máy tính qua HID.

Firmware Raspberry Pi Pico W (RP2040) đang **mô phỏng pin và trao đổi dữ liệu qua USB HID**. Điểm cần kiểm tra trước khi đánh giá kết quả trên máy tính là sự khác biệt giữa HID descriptor và dữ liệu thực gửi của Report ID 1.

## Khi tiếp tục công việc

- Trao đổi bằng tiếng Việt. Kiểm tra `git status --short --branch` và `git log -1 --oneline` để biết mã hiện tại còn khớp với mốc trên hay không.
- Các mô tả firmware, đường dẫn mã nguồn và lệnh build bên dưới đều thuộc dự án cũ. Các bước kiểm tra HID là đề xuất để đánh giá mã trước khi tái sử dụng.

## Firmware của dự án cũ làm gì?

| Tệp | Vai trò |
| --- | --- |
| [TheBatteryB.c](TheBatteryB/TheBatteryB.c) | Định nghĩa biến toàn cục, khởi tạo bo và TinyUSB, chạy vòng lặp, điều khiển LED, khai báo descriptor và xử lý callback USB. |
| [battery_logic.h](TheBatteryB/LIB/battery_logic.h) | Khởi tạo pin, tính phần trăm dung lượng (SOC), mô phỏng sạc/xả và xử lý lệnh. |
| [battery_acpi.h](TheBatteryB/LIB/battery_acpi.h) | Tạo bản chụp thông tin pin kiểu `_BIX` và trạng thái kiểu `_BST` để debug. Đường truyền tới máy tính dùng HID. |
| [battery_hid.h](TheBatteryB/LIB/battery_hid.h) | Định nghĩa hai cấu trúc dữ liệu đóng gói, tạo Input report và áp dụng Feature report. |
| [usb_descriptors.h](TheBatteryB/LIB/usb_descriptors.h) và [tusb_config.h](TheBatteryB/LIB/tusb_config.h) | Chứa hằng số USB, ID, độ dài report và cấu hình TinyUSB. Mảng `desc_hid_report[]` nằm trong `TheBatteryB.c`. |

### Từ lúc khởi động đến khi gửi dữ liệu

1. `battery_logic_init_defaults()` khởi tạo pin ở 30%, đang xả, 0 chu kỳ. Dung lượng thiết kế và dung lượng đầy ban đầu đều là 100.000 mWh, điện áp 19.000 mV. Ngưỡng cảnh báo là 10%, ngưỡng thấp là 5%.
2. `battery_refresh_debug_snapshots()` tạo `g_bix`, `g_bst` và `g_input_report` lần đầu. Trong vòng lặp, `tud_task()` xử lý USB và `led_task()` cập nhật LED theo trạng thái kết nối.
3. Mỗi **100 ms** theo lịch trong mã, `battery_logic_tick()` cập nhật mô phỏng rồi firmware tạo lại ba bản chụp. Điện áp giữ ở mức thiết kế. Phần khởi tạo I2C, SPI và UART trong `main()` đang được chú thích, chưa có luồng đọc cảm biến pin thật.
4. Mỗi **250 ms**, `battery_send_report()` thử gửi bản chụp mới nhất nếu USB đã kết nối và HID sẵn sàng. Đây là lịch gửi của firmware. Endpoint HID IN `0x81` khai báo khoảng thăm dò 10 ms.

### Điều khiển mô phỏng từ máy tính

Feature report **ID 2** gồm `CMD` và `TARGET_SOC`, mỗi trường là `uint32_t`, tổng 8 byte chưa tính ID. Callback SET_REPORT lưu lệnh. Logic áp dụng lệnh ở lần cập nhật tiếp theo và giữ chế độ đó đến khi có lệnh mới.

| CMD | Hành vi thực tế trong `battery_logic_tick()` |
| --- | --- |
| 0 hoặc giá trị khác 1–3 | Tự động xả đến ngưỡng thấp, tăng `CYCLE_COUNT` khi chuyển sang sạc, rồi chuyển sang xả khi đầy. |
| 1 | Đặt trạng thái sạc và có nguồn AC. Dung lượng giữ nguyên. |
| 2 | Đặt trạng thái xả. Dung lượng giữ nguyên. |
| 3 | Đặt lại SOC theo mục tiêu mỗi lần cập nhật, tối đa 100%. Từ 50% trở lên hiển thị sạc, dưới 50% hiển thị xả. |

## Điểm cần đối chiếu ở HID Report ID 1

Descriptor khai báo thiết bị kiểu UPS. Hai cách mô tả Input report trong cùng commit đang khác nhau. Các độ dài dưới đây đều **chưa tính byte Report ID**.

| Nguồn | Thứ tự trường | Tổng |
| --- | --- | --- |
| `desc_hid_report[]` trong `TheBatteryB.c` | CMD (4 byte), PresentStatus (1 byte), Current, RemainingCapacity, Voltage, FullChargeCapacity, DesignCapacity, CycleCount (mỗi trường sau 4 byte) | 29 byte |
| `battery_hid_input_report_t` dùng khi gửi và trả lời GET_REPORT | `BATTERY_STATE`, `BATTERY_PRESENT_RATE`, `BATTEY_REMAINING_CAPACITY`, `BATTERY_VOLTAGE`, `CYCLE_COUNT` (mỗi trường 4 byte) | 20 byte |

Máy tính đọc theo descriptor có thể hiểu trường trạng thái đầu tiên thành CMD và đọc sai các trường tiếp theo. Khi đối chiếu, cần kiểm tra cả thứ tự bit và dấu của giá trị.

- Trong logic, bit 0–3 lần lượt là sạc, xả, có AC và yêu cầu tắt. Trong descriptor, bốn bit đầu là có AC, dưới ngưỡng dung lượng, sạc và xả.
- Khi sạc, logic gán `-1200` cho `BATTERY_PRESENT_RATE`. Trường lưu trữ là `uint32_t` và descriptor khai báo Current có giá trị nhỏ nhất bằng 0.

## Cấu hình build và kiểm chứng dự án cũ

[CMakeLists.txt](TheBatteryB/CMakeLists.txt) chọn `pico_w`, C11, Pico SDK 2.3.0, toolchain `15_2_Rel1` và picotool 2.3.0. Target là `TheBatteryB`. Cả stdio USB và UART đều tắt. Khi môi trường Pico SDK đã sẵn sàng, có thể build từ gốc Git bằng PowerShell.

```powershell
cmake -S TheBatteryB -B TheBatteryB/build -G Ninja
cmake --build TheBatteryB/build --target TheBatteryB
```

Lượt lập tài liệu chỉ đối chiếu Git và đọc mã nguồn. Chưa build, nạp Pico W, thu gói USB hay xác nhận hệ điều hành nhận diện pin. Khi kiểm thử, ưu tiên so sánh dữ liệu ID 1 trên máy tính với `g_input_report` tại cùng thời điểm, sau đó thử từng lệnh ID 2 và trả `CMD` về 0 để tiếp tục mô phỏng tự động.
