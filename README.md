---
id: CTX-TPL-README-001
title: "Template_Project_Kn45nb"
version: "1.1.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T21:02:27+07:00"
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

## Giới hạn hiện tại

Template đang phát triển. Bước khởi tạo còn thủ công. Chưa có Core đóng gói độc lập, Claim/Release tự động hoặc bộ công cụ đã kiểm chứng build offline. Raspberry Pi Pico (W) là Platform tùy chọn. [TheBatteryB.c](TheBatteryB.c) và `LIB/` là firmware tham khảo từ dự án pin cũ.
