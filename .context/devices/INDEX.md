---
id: CTX-DEV-INDEX-001
title: "Nhận diện Device"
version: "2.0.0"
status: Active
owner: Kn45nb
language: vi
category: Devices
updated_at: "2026-12-16T20:52:14+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Nhận diện Device

Theo [hồ sơ ban đầu](../DEVICES.md) và lần kiểm tra ngày 16/12/2026, có hai định danh. Chưa xác định số máy vật lý.

| Định danh | Xác minh | Phần còn thiếu |
| --- | --- | --- |
| [KN45N-RC14-UD](KN45N-RC14-UD.md) | Hostname quan sát tại checkout Windows | Bí danh và vai trò lâu dài |
| Device-L | Người dùng đã nêu tên gọi | Hostname, vai trò, OS, shell, công cụ, đường dẫn và quan hệ với máy trên |

Chưa có thông tin xác nhận về máy khác. Chỉ thêm hồ sơ riêng khi có dữ liệu, ghi nguồn và mốc xác minh. [Chính sách quyền](../decisions/ADR-0003.md) dùng chung cho mọi máy.

## Nhận diện khi chuyển máy

Trong PowerShell, xem `[Environment]::MachineName`, `$PSVersionTable.PSVersion`, `git rev-parse --show-toplevel`, `git status --short --branch` và `git log -1 --oneline`. Đối chiếu bảng và [HANDOFF](../HANDOFF.md). Nếu bí danh chưa rõ, ghi tên quan sát được và hỏi khi cần phân biệt. Chỉ thao tác trong checkout.

Kiểm tra cả tệp chưa theo dõi và [lưu ý về cache](KN45N-RC14-UD.md#môi-trường-build) trước khi tái sử dụng kết quả build.
