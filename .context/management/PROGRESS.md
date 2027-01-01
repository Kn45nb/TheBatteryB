---
id: CTX-TBB-PROGRESS-001
title: "Tiến độ và bằng chứng"
version: "1.1.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T07:58:50+07:00"
updated_by: Codex
device: "KN45N-B550-ARP"
---

# Tiến độ và bằng chứng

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

Trong [TheBatteryB.c](../../TheBatteryB/TheBatteryB.c), vòng lặp gọi `tud_task()`, cập nhật logic bằng `battery_logic_tick()` và gọi `battery_send_report()` theo lịch HID 250 ms. Các tên _BIX và _BST xuất hiện trong mã. Chưa có bằng chứng Windows nhận pin qua ACPI, SMBus hoặc HID.

Chưa build firmware mới, chưa xác minh giao tiếp với BMS, chưa nạp bo hoặc đo trên thiết bị. Các mục [V01–V08](../verification/BATTERY.md) đều chờ thực hiện. Xem [bàn giao](../HANDOFF.md).
