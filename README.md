---
id: CTX-TPL-README-001
title: "Template_Project_Kn45nb"
version: "1.0.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T20:32:50+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Template_Project_Kn45nb

Mẫu dự án phần mềm của Kn45nb đang được thiết kế trên [nhánh New-Build](https://github.com/Kn45nb/Template_Project_Kn45nb/tree/New-Build). Mục tiêu là dùng chung quy trình làm việc giữa nhiều dự án và nhiều máy. Mỗi dự án giữ phiên bản Core riêng và chủ động chọn Platform.

## Khi clone để tạo dự án mới

1. Đọc [quy tắc làm việc](AGENTS.md) và [chỉ mục Context](.context/INDEX.md).
2. Mở [PLATFORM_MANIFEST.md](PLATFORM_MANIFEST.md) để nhận diện SDK, firmware tham khảo và tài liệu cần điều chỉnh.
3. Chọn Platform đích, xác định thành phần giữ lại và khởi tạo mục tiêu, quyền, tiến độ riêng theo phạm vi đã duyệt.

Raspberry Pi Pico (W) là Platform mẫu tùy chọn. Thư mục `TheBatteryB/` lưu firmware pin cũ. Bộ công cụ offline chưa được đóng gói và kiểm chứng trên máy mới.

Để tiếp tục phát triển chính Template, xem [bàn giao](.context/HANDOFF.md) và [các quyết định thiết kế](.context/decisions/INDEX.md).
