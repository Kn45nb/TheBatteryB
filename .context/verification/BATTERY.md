---
id: CTX-TBB-VERIFY-BATTERY-001
title: "Kế hoạch kiểm chứng pin"
version: "1.1.0"
status: Archived
owner: Kn45nb
language: vi
updated_at: "2027-01-01T21:02:27+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Kế hoạch kiểm chứng pin

> **Lưu trữ · TheBatteryB.** Mục tiêu phát triển pin đã dừng. Giữ tài liệu để truy vết, không áp dụng cho Template hoặc dự án con. Xem [mục tiêu hiện hành](../PROJECT.md).

**Chưa thực hiện.** Đây là kế hoạch dự kiến. Chỉ build, test hoặc truy cập thiết bị sau khi có [quyền tương ứng](../governance/PERMISSIONS.md).

| Mã | Đối tượng | Tiêu chí và bằng chứng cần thu |
| --- | --- | --- |
| V01 | Build mới | Ghi phiên bản mã, board, SDK, toolchain, log và sản phẩm sinh từ chính lượt build |
| V02 | BMS · A | Đối chiếu dữ liệu gốc và mẫu chuẩn hóa cùng thời điểm, gồm đơn vị, dấu, SOC và trường thiếu |
| V03 | Logic | Dùng mẫu thử 0%, 100%, ngoài miền và thiếu trường. Phân biệt giá trị hợp lệ với dữ liệu lỗi |
| V04 | Mất BMS | Thử mất phản hồi, quá hạn và phục hồi. Kiểm tra host không nhận dữ liệu cũ như mẫu mới hoặc hiểu nhầm mất kết nối là cạn pin |
| V05 | SMBus | Ghi model mainboard, phiên bản firmware, yêu cầu và phản hồi thực tế. So từng trường với mẫu nguồn |
| V06 | USB HID | Ghi nhận diện USB, descriptor, report host nhận và diễn biến sau khi kết nối lại |
| V07 | Windows | Ghi phiên bản OS và cấu hình cho từng đường truyền. Kiểm tra thiết bị pin, phần trăm, trạng thái sạc/xả và cập nhật theo thay đổi thật |
| V08 | Đo trực tiếp · B | Đối chiếu với thiết bị chuẩn, ghi điều kiện, sai số và tiêu chí chấp nhận đã duyệt |

Chốt ngưỡng quá hạn và dung sai trước phép thử liên quan. Ghi riêng kết quả truyền dữ liệu và hiển thị trên host. Không suy ra khả năng cấp điện từ kết quả nhận diện pin. Lưu kết quả đã làm sạch trong [PROGRESS](../management/PROGRESS.md).
