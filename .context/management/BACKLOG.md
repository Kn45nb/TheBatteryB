---
id: CTX-TBB-BACKLOG-001
title: "Việc còn mở"
version: "1.1.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T07:58:04+07:00"
updated_by: Codex
device: "KN45N-B550-ARP"
---

# Việc còn mở

## Tiếp theo · Q7

Xác định model BMS hoặc bộ pin có sẵn cho thử nghiệm A và tài liệu giao tiếp được phép sử dụng. Nếu chưa chọn, thống nhất tiêu chí lựa chọn. Chưa mặc định BMS dùng cùng giao thức với mainboard.

## Thứ tự đề xuất

| Việc | Kết quả cần chốt |
| --- | --- |
| 1. Nguồn dữ liệu | Danh sách trường BMS đọc được, đơn vị, dấu dòng, cách nhận biết dữ liệu thiếu và giới hạn đọc |
| 2. Host chính | Model mainboard thử đầu tiên, hỗ trợ báo pin qua SMBus, firmware và OS mục tiêu |
| 3. Host phụ | Cấu hình desktop thiếu SMBus, định dạng USB HID và tiêu chí Windows nhận pin |
| 4. Xử lý chung | Mẫu dữ liệu, độ trễ, thời hạn mẫu, hành vi lỗi và phục hồi |
| 5. Dự án mới | Thống nhất cấu trúc mã, SDK, toolchain và cách build trước khi trình thực thi |
| 6. Kiểm chứng A | Chốt [ca kiểm chứng](../verification/BATTERY.md) và điều kiện chuyển sang B |
| 7. Giai đoạn B | Chọn phương pháp đo, hiệu chuẩn và đánh giá sai số SOC |

Phạm vi cấp điện, chuyển nguồn và sạc cần thảo luận riêng. Chưa có đề xuất triển khai phần đó trong đợt Context này.

## Kiểm tra trước khi tái sử dụng

- **USB HID · V06–V07.** Đối chiếu [sai khác ID 1](../knowledge/MEMORY.md#sai-khác-ở-input-report-id-1) trước khi dùng lại logic cũ. Kiểm tra độ dài, thứ tự trường, bit trạng thái và dấu. Khi được phép thử, so sánh gói IN và GET_REPORT với cùng mẫu nguồn rồi kiểm tra hiển thị trên Windows.
- **Build · V01.** SETUP-003-G1 tạm hoãn. Chọn compiler cho công cụ Windows, xác minh pioasm và picotool chạy được dưới chính sách hiện tại của máy, rồi kiểm chứng riêng ELF và UF2. Xem [đối chứng B550](../knowledge/MEMORY.md#môi-trường-build-trên-b550).

Hai việc trên có thể xử lý độc lập với thảo luận Q7. Cần duyệt riêng trước khi thay đổi môi trường, build hoặc truy cập thiết bị.
