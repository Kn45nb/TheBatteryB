---
id: CTX-TBB-ARCH-SYSTEM-001
title: "Luồng dữ liệu pin dự kiến"
version: "1.1.0"
status: Archived
owner: Kn45nb
language: vi
updated_at: "2027-01-01T21:02:27+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Luồng dữ liệu pin dự kiến

> **Lưu trữ · TheBatteryB.** Mục tiêu phát triển pin đã dừng. Giữ tài liệu để truy vết, không áp dụng cho Template hoặc dự án con. Xem [mục tiêu hiện hành](../PROJECT.md).

[Lộ trình](../PROJECT.md) đã chốt thứ tự nguồn dữ liệu. Sơ đồ dưới đây là đề xuất phân chia trách nhiệm để thay nguồn mà vẫn dùng lại phần xử lý và giao tiếp.

```text
A · BMS có sẵn ─────────────┐
                             ├─► Mẫu pin ─► Battery Logic ─┬─► SMBus ─► Mainboard
B · Đo trực tiếp và tính SOC ┘                             └─► USB HID ─► Desktop
```

## Từ nguồn tới host

1. Chọn nguồn theo giai đoạn. Giao thức đọc BMS cần xác nhận riêng, chưa chọn bus hoặc GPIO. Hai nhánh ra mô tả đích hỗ trợ, chưa yêu cầu chạy đồng thời.
2. Chuẩn hóa từng mẫu. Ghi nguồn, thời điểm, đơn vị, dấu dòng điện, trạng thái hợp lệ của từng trường và lỗi giao tiếp. Phân biệt dung lượng còn lại, dung lượng sạc đầy và SOC (%).
3. Kiểm tra dữ liệu trước khi công bố. Đề xuất mỗi lần gửi dùng cùng một phiên bản mẫu để tránh ghép dữ liệu của hai lần đọc.
4. Mỗi giao tiếp chuyển đổi trường và đơn vị theo định dạng host đã xác minh. Đối chiếu phản hồi thật của hệ điều hành sau khi xác minh nội dung truyền.

## Khi mất dữ liệu

Đề xuất phân biệt chưa có mẫu, mẫu hợp lệ, quá hạn và lỗi. Giữ thời điểm mẫu hợp lệ cuối để chẩn đoán. Tránh báo 0% khi mất kết nối. Cần chốt thời hạn, cách báo lỗi cho từng host và điều kiện nhận lại mẫu. Xem [ca thử](../verification/BATTERY.md).

Chưa chọn API, lịch chạy, phân công core, sơ đồ điện hay cách xử lý lệnh ghi. Xem [trách nhiệm dự kiến](../modules/INDEX.md).
