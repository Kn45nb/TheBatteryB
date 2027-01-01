---
id: CTX-TBB-PROJECT-001
title: "TheBatteryB · Pin vật lý cho máy tính"
version: "1.1.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T07:58:04+07:00"
updated_by: Codex
device: "KN45N-B550-ARP"
---

# TheBatteryB · Pin vật lý cho máy tính

Mục tiêu của Kn45nb là dùng pin vật lý với máy tính và theo dõi trạng thái pin như trên laptop. Raspberry Pi Pico W (RP2040) là nền tảng dự kiến. Cần kiểm chứng riêng khả năng truyền dữ liệu, khả năng hệ điều hành nhận pin và chức năng cấp nguồn thực tế.

## Hai hướng kết nối với máy tính

| Ưu tiên | Mục tiêu | Điều cần xác minh |
| --- | --- | --- |
| Chính | Truyền thông tin pin qua SMBus tới mainboard có hỗ trợ | Model mainboard, giao diện firmware, cách host yêu cầu dữ liệu và cách Windows hiển thị pin |
| Phụ | Phục vụ desktop thiếu SMBus bằng USB HID | Khả năng Windows nhận đúng loại thiết bị, hiển thị và cập nhật trạng thái trên từng cấu hình |

Hướng tới mọi desktop là mục tiêu bao phủ. Chỉ công bố tương thích cho cấu hình đã thử. Chưa chốt thiết kế cấp nguồn, chuyển nguồn hoặc sạc.

## Lộ trình nguồn dữ liệu

1. **Giai đoạn A** dùng Pico W đọc BMS có sẵn của pin thật. Model và giao thức phía BMS còn mở.
2. **Giai đoạn B** triển khai đo trực tiếp điện áp, dòng điện, nhiệt độ và tính trạng thái pin. Phần đo và thuật toán cần thiết kế riêng.

Xem [ADR-0011](decisions/ADR-0011.md) và [kiến trúc đề xuất](architecture/SYSTEM.md). Lựa chọn nguồn dữ liệu độc lập với thứ tự ưu tiên giao tiếp tới máy tính.

## Mốc ban đầu

[TheBatteryB.c](../TheBatteryB/TheBatteryB.c) là nguồn tham khảo duy nhất trong cây cũ được phép đọc. Dự án mới dự kiến dùng Pico SDK cục bộ, CMake và quy trình build offline độc lập với Extension RBP. Các script `build-offline.cmd` và `build-uf2.cmd` của RBP_PicoW chỉ là mẫu tham khảo. Chưa chốt bộ công cụ. Xem [ghi chú HID và build](knowledge/MEMORY.md). Đã có logic gốc, chưa build theo xác nhận Q3. Xem [bằng chứng](management/PROGRESS.md) và [việc cần làm](management/BACKLOG.md).
