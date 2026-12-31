---
id: CTX-DEV-KN45N-RC14-UD-001
title: "KN45N-RC14-UD"
version: "2.0.0"
status: Active
owner: Kn45nb
language: vi
category: Devices
updated_at: "2026-12-16T20:52:14+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# KN45N-RC14-UD

Đã đối chiếu hostname và checkout `D:\GIT\RBP_PicoW` ngày 16/12/2026. [Ghi nhận ngày 13/12](../DEVICES.md) mô tả Windows, PowerShell 7.6.9 và công cụ bên dưới. Vai trò hiện biết là máy mở dự án và cập nhật tài liệu. Chưa xác nhận đây là Device-L.

## Môi trường build

Các quan sát sau thuộc mốc 13/12. Chưa chạy lại công cụ trong đợt chuyển đổi Context.

- SDK trong `pico-sdk-master/` khai báo 2.3.1, target `pico_w`. README mô tả Windows x64, CMake 4.5.1, Ninja 1.13.2, Arm GNU Toolchain 15.3.rel2, pioasm và picotool 2.3.1, Python 3. Trên máy quan sát được đã thấy các tệp công cụ trong `.tool/` gồm cấu hình pioasm. Phiên 13/12 chưa chạy kiểm tra phiên bản nhị phân hay Python.
- `.tool/`, `build-offline/`, `build-manual/` và `build-check/` bị bỏ qua bởi Git. Máy mới cần bộ công cụ riêng và cache build tại đúng checkout. Không chép cache chứa đường dẫn máy cũ. VS Code dùng `${workspaceFolder}` và `build-offline/compile_commands.json`.
- Từ gốc repo, `.\build-offline.cmd check` kiểm tra biên dịch/liên kết. `.\build-offline.cmd` xuất `build-offline/main.uf2` bằng picotool. `build-uf2.cmd` dùng cây `build-manual` cũ. Xem [README](../../README.md).
- Đã thấy `main.elf` và `main.uf2` trong `build-offline/`. Chưa xác định firmware trên bo, thiết bị USB đang nối hoặc kết quả đo. Pico W là bo đích, tách biệt với định danh máy phát triển.
