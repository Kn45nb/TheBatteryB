---
id: CTX-TBB-PROJECT-001
title: "Template_Project_Kn45nb · Mục tiêu và phạm vi"
version: "2.0.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T20:32:50+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Template_Project_Kn45nb

Kn45nb dùng [New-Build](https://github.com/Kn45nb/Template_Project_Kn45nb/tree/New-Build) để xây dựng mẫu khởi tạo dự án phần mềm. Ưu tiên quy trình có thể dùng lại khi đổi nền tảng, máy làm việc hoặc phiên AI.

## Phạm vi hiện tại

- **Core** quản lý quy tắc chung và cách phối hợp. Mỗi dự án con giữ bản riêng đến khi chủ động nâng cấp. Xem [ADR-0012](decisions/ADR-0012.md).
- **Platform** tập hợp SDK, công cụ và quy tắc đặc thù. Raspberry Pi Pico (W) là ví dụ tùy chọn đầu tiên. Dùng [Manifest](../PLATFORM_MANIFEST.md) khi clone hoặc đổi nền tảng.
- **Project** lưu mục tiêu, dữ liệu và tùy chỉnh riêng. Xác định lại phạm vi, lịch sử và quyền cho dự án mới. Xem [ADR-0013](decisions/ADR-0013.md).

## Mục tiêu môi trường

Ưu tiên đóng gói các phụ thuộc được phép phân phối để máy mới có thể clone và build offline. Với từng phụ thuộc ngoài như Python, cần ghi phiên bản đã thử, kiến trúc, mục đích, cách cài và cách xác minh. Chỉ xác nhận khả năng build sau khi thử trên checkout sạch. Hiện đang thiết kế, xem [tiến độ](management/PROGRESS.md).

## Nguồn gốc TheBatteryB

Mục tiêu phát triển bo và pin đã dừng. [ADR-0011](decisions/ADR-0011.md), [kiến trúc pin](architecture/SYSTEM.md) và [ghi chú kỹ thuật](knowledge/MEMORY.md) chỉ phục vụ tra cứu. Giữ nguyên tên đường dẫn cũ và ID tài liệu để truy vết. Trong cây cũ chỉ đọc [TheBatteryB.c](../TheBatteryB/TheBatteryB.c) theo chính sách truy cập.
