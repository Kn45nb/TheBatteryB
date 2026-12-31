---
id: CTX-HIST-DECISIONS-001
title: "DECISIONS · Bản gốc ngày 13/12/2026"
version: "2.0.0"
status: Archived
owner: Kn45nb
language: vi
category: History
updated_at: "2026-12-16T20:52:14+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Quyết định thiết kế · Core 0

> Bản lịch sử ngày 13/12/2026, giữ tại đường dẫn cũ để đối chiếu. Từ 16/12/2026, dùng [nguồn kế nhiệm](decisions/INDEX.md) theo [ánh xạ v2](INDEX.md#ánh-xạ-khi-chuyển-đổi). Các hướng dẫn và liên kết bên dưới phản ánh thời điểm ghi ban đầu.

Cập nhật 2026-12-13T22:58:00+07:00 · Device `KN45N-RC14-UD`

Nguồn là trao đổi trực tiếp với Kn45nb đến ngày 2026-12-13. Các quyết định dưới đây là yêu cầu cho phiên bản mới, còn ở bước thảo luận. [PROJECT](PROJECT.md) mô tả firmware hiện có.

## Đã xác nhận

- Khởi động vào menu mặc định trên Core 0. Core 0 sở hữu một OLED riêng, liên tục dựng và truyền Full Frame 30 FPS kể cả khi đứng yên. Nhận ba nút bằng PIO + DMA. Menu vẫn hoạt động khi Core 1 bận.
- Danh mục vòng tròn gồm Task1, Task2, Task3 và có thể thêm mục. Mỗi mục có icon và mô tả ngắn. Core 1 chạy tối đa một task. Phải kết thúc hoặc hủy task đang chạy trước khi nhận task khác. Viết mới nội dung task và cách gọi. Task1 dùng một OLED khác là ví dụ.
- UX/UI gồm trượt ngang, phóng to mục được chọn, icon chuyển động liên tục, chữ chạy ngang khi mô tả dài và đảo màu khi xác nhận. Hiện `!` giữa màn hình khi chọn mục khác trong lúc bận.
- Tập trung thông số cấu hình menu trong khối `// Hằng/Biến`. Xem [quy ước](CONVENTIONS.md).

## Input và điều hướng

| Thao tác | Kết quả |
| --- | --- |
| Thời gian nhấn dưới 100 ms | Coi là nhiễu, bỏ qua. |
| Từ 100 ms đến hết 3.000 ms | Nhấn ngắn, xử lý khi nhả. Đúng 100 và đúng 3.000 đều thuộc khoảng này. |
| Trên 3.000 ms | Nhấn giữ đến lúc nhả. Tránh phát thêm lệnh ngắn khi nhả. |
| A / C ngắn | Trái / phải một mục. Từ đầu sang cuối và ngược lại. |
| A / C giữ | Tự cuộn theo hướng tương ứng đến khi nhả, cố định 300 ms/mục. |
| A + C chồng nhau liên tục ít nhất 100 ms | Chọn Sleeping, tiêu thụ thao tác tổ hợp để tránh điều hướng riêng. Nội dung Sleeping chờ người dùng mô tả. |
| B ngắn khi rảnh | Khi nhả, yêu cầu chạy mục đang chọn. |
| B ngắn tại đúng task đang chạy | Yêu cầu hủy an toàn. |
| B ngắn tại mục khác khi bận | Từ chối, báo `!` giữa màn hình. |
| B giữ khi có task chạy | Phát một yêu cầu ép dừng task đang chạy dù con trỏ ở đâu. Chờ nhả. |
| Đang giữ B chưa phát lệnh rồi nhấn A hoặc C hợp lệ | Hủy thao tác B an toàn, thực hiện điều hướng tương ứng. Tránh lệnh B muộn khi giữ tiếp hoặc nhả. |

Yêu cầu dừng và việc Core 1 dọn xong là hai thời điểm khác nhau. Cách ép dừng với RAM, DMA, SD hoặc lưu trữ ngoài sẽ thảo luận riêng. Cần tránh hủy nhầm lượt chạy và ghi đè bộ đệm đang sử dụng.

## Đề xuất đã được thay thế

- Ý tưởng trong [tài liệu cũ](../PROJECT_CONTEXT.md) chuyển OLED menu từ Core 0 sang Task1 đã được thay bằng quyền sở hữu riêng của Core 0.
- C điều hướng phải thay cho ButtonC dừng. Cách cũ gọi trực tiếp A/B, khóa 500 ms và hành vi task thử chỉ dùng để hiểu firmware cũ.
- Chọn PIO + DMA sau khi so sánh polling, chia nhỏ việc vẽ, ngắt timer và ngắt GPIO. Chọn Full Frame liên tục sau khi so sánh cập nhật vùng, page, so sánh buffer và cache.
- Ngưỡng giữ là **trên** 3.000 ms. A+C tính từ lúc cả hai cùng được giữ, khác với khoảng cách giữa hai cạnh nhấn. B giữ ép dừng được ở mọi vị trí, thay thế đề xuất giới hạn tại đúng mục.

## Còn ở mức đề xuất

- PIO 1.000 Hz, mỗi mẫu một từ 32 bit, vòng 256 mẫu (1.024 byte, khoảng 256 ms), chống dội riêng 5 ms, hai đệm truyền DMA, OLED menu trên I²C0. Chưa chốt cách đóng gói, lịch xử lý và ngoại vi cụ thể. PIO lấy mẫu độc lập, CPU vẫn phải xử lý trước khi ghi đè.
- Lưu định danh lượt chạy lúc nhấn B, hủy thao tác chờ khi lượt đó kết thúc, chờ nhả sau khi hủy. Hoãn quyết định ép dừng nếu A/C đang chờ đủ 100 ms là đề xuất cần chốt.
- Các lựa chọn đồ họa, thông báo và trạng thái chi tiết nằm trong [TODO](TODO.md).
