---
id: CTX-TBB-MEMORY-001
title: "Kinh nghiệm làm việc với Template_Project_Kn45nb"
version: "1.3.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T22:22:38+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Kinh nghiệm làm việc với Template_Project_Kn45nb

## Cách trao đổi

Dùng tiếng Việt, giữ thuật ngữ kỹ thuật và tên tệp bằng tiếng Anh. Ưu tiên đường dẫn tương đối, sơ đồ luồng và bảng khi so sánh. Thảo luận từng phần. Dùng lại câu trả lời đã có và chỉ hỏi khi lựa chọn ảnh hưởng đến kết quả. Khi Kn45nb nói “ngoài lề” hoặc “thảo luận trước”, giữ ở mức thiết kế.

## Đọc bằng chứng

Đối chiếu [tiến độ](../management/PROGRESS.md) với checkout và Device thực tế. Ghi rõ kết quả nào thuộc máy nguồn, bản clone hay phần cứng đã thử. Không chuyển số đo, câu hỏi hoặc quyền giữa các dự án.

## Môi trường Core trên RC14

[Core 0.3.0](../../.core/CHANGELOG.md) dùng Python 3.14.11 Embeddable Windows x64 qua `.\core.cmd`. [Manifest runtime](../../.core/runtime/RUNTIME.yaml) là nguồn kiểm tra phiên bản và SHA-256. Python hệ thống 3.13.1 trên RC14 thiếu uuid7. Nếu doctor lỗi, xem [quy trình khôi phục](../../.core/runtime/README.md) và giữ bản nháp. Không suy ra trạng thái toolchain Pico từ kết quả kiểm tra Core.

## Lịch sử kỹ thuật TheBatteryB

Các mục còn lại chỉ phục vụ tra cứu khi chọn Platform Pico (W). Tách kết quả cũ khỏi kiểm chứng của dự án mới.

- Chỉ đọc [tệp chứa main](../../TheBatteryB.c) trong project cũ. Phân biệt các giá trị khởi tạo và report tham khảo với số đo pin thật.
- Ghi riêng lịch dự kiến, kết quả build, thử trên máy, đo trên bo và quan sát phía host. Hiện chưa có bài học từ thử nghiệm phần cứng của dự án mới.
- Dùng [PROGRESS](../management/PROGRESS.md) để đối chiếu bằng chứng. Khi chuyển máy, kiểm tra [Device](../devices/INDEX.md) và nhánh trước khi tiếp tục.

## Firmware tham khảo và USB HID

Nguồn lịch sử là bản bàn giao ở commit `4714082`, đối chiếu firmware cũ tại `59f5e20` ngày 31/12/2026. Các thông số này thuộc mô phỏng trên Pico W dùng Extension RBP, Pico SDK 2.3.0 và Arm GNU 15.2 Rel1. Chưa kiểm chứng bằng gói USB hoặc số đo. Trong mã firmware cũ chỉ đọc [TheBatteryB.c](../../TheBatteryB.c).

- Giá trị ban đầu là SOC 30%, đang xả, 0 chu kỳ, điện áp 19.000 mV, dung lượng thiết kế và đầy 100.000 mWh. Ngưỡng cảnh báo 10%, ngưỡng thấp 5%.
- Lịch cập nhật mô phỏng là 100 ms. Các bản chụp `_BIX` và `_BST` dùng để debug. Firmware thử gửi HID mỗi 250 ms khi sẵn sàng. Endpoint IN `0x81` khai báo chu kỳ thăm dò 10 ms. Chưa có xác nhận Windows nhận pin.
- Feature report ID 2 gồm `CMD` và `TARGET_SOC` (8 byte chưa tính ID). Lệnh 1 và 2 giữ dung lượng khi mô phỏng sạc và xả. Lệnh 3 đặt lại SOC mỗi lượt, giới hạn 100%, từ 50% hiển thị sạc. Giá trị khác chạy chu kỳ tự động, tăng số chu kỳ khi chuyển sang sạc. Không chuyển lệnh mô phỏng thành lệnh ghi BMS.

### Sai khác ở Input report ID 1

Descriptor kiểu UPS và dữ liệu gửi hoặc trả qua GET_REPORT khác nhau theo bản đối chiếu cũ. Độ dài dưới đây chưa tính byte ID.

| Nguồn | Trường theo thứ tự | Độ dài |
| --- | --- | --- |
| Descriptor | CMD, PresentStatus (1 byte), Current, RemainingCapacity, Voltage, FullChargeCapacity, DesignCapacity, CycleCount | 29 byte |
| Payload | BATTERY_STATE, BATTERY_PRESENT_RATE, BATTEY_REMAINING_CAPACITY, BATTERY_VOLTAGE, CYCLE_COUNT | 20 byte |

Các trường còn lại rộng 4 byte. Host có thể đọc nhầm trạng thái thành CMD. Bit 0–3 trong logic là sạc, xả, có AC và yêu cầu tắt. Trong descriptor là có AC, dưới ngưỡng, sạc và xả. Khi sạc, logic ghi `-1200` vào trường unsigned trong khi Current khai báo giá trị nhỏ nhất bằng 0. Xem [việc cần kiểm chứng](../management/BACKLOG.md#kiểm-tra-trước-khi-tái-sử-dụng).

## Môi trường build trên B550

Theo đối chứng SETUP-003-F2 ngày 01/01/2027 trên KN45N-B550-ARP, Smart App Control đã chặn bản phát hành `pioasm.exe` và `picotool.exe` 2.3.1 khi kiểm tra phiên bản. Lần kiểm kê đó chưa tìm thấy MSVC. SETUP-003-G1 còn tạm hoãn. Chưa chọn compiler Windows cho công cụ chạy trên máy và chưa build firmware mới.

| Mốc tham khảo trong RBP_PicoW | Giá trị đối chiếu |
| --- | --- |
| `0ef91c4` | Visual Studio 2022 Professional, MSVC 14.44.35207, CMake và Ninja từng tạo picotool 2.3.1 x64 với `PICOTOOL_NO_LIBUSB=1`. Arm GNU 15.3.Rel2 biên dịch firmware thử chỉ liên kết pico_stdlib. Chưa xác định máy tạo UF2. |
| `539ae8c` | Cấu hình CYW43 tìm pioasm trong .tool/. Quy trình offline đặt `PICO_NO_PICOTOOL=ON`. Chế độ check chỉ tạo ELF. Chế độ đầy đủ gọi picotool riêng để tạo UF2. |

Hai bản picotool cùng phiên bản có tiền tố SHA-256 khác nhau (`d066831890d414b9` cho bản MSVC và `7c1bf5b49b3b1c3b` cho bản phát hành), đều thiếu chữ ký nhúng. Chưa có bản pioasm lịch sử để so sánh. Chưa xác minh công cụ tự biên dịch chạy được dưới SAC trên B550. Khi kiểm chứng, ghi sản phẩm và log của chính lượt build, tránh dùng nhầm UF2 còn lại từ lần trước.
