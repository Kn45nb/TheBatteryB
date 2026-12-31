---
id: CTX-HIST-DEVICES-001
title: "DEVICES · Bản gốc ngày 13/12/2026"
version: "2.0.0"
status: Archived
owner: Kn45nb
language: vi
category: History
updated_at: "2026-12-16T20:52:14+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Thiết bị và môi trường

> Bản lịch sử ngày 13/12/2026, giữ tại đường dẫn cũ để đối chiếu. Từ 16/12/2026, dùng [nguồn kế nhiệm](devices/INDEX.md) theo [ánh xạ v2](INDEX.md#ánh-xạ-khi-chuyển-đổi). Các hướng dẫn và liên kết bên dưới phản ánh thời điểm ghi ban đầu.

Cập nhật 2026-12-13T22:58:00+07:00 · Device `KN45N-RC14-UD`

| Định danh | Vai trò và môi trường | Đường dẫn | Mức xác nhận |
| --- | --- | --- | --- |
| `KN45N-RC14-UD` | Máy đang mở checkout, Windows, PowerShell 7.6.9. Có cây công cụ và kết quả build cục bộ. | `D:\GIT\RBP_PicoW` | Tên máy quan sát qua môi trường phiên này. Vai trò lâu dài và bí danh chưa được xác nhận. |
| `Device-L` | Người dùng đã nêu bí danh. Chưa biết tên máy, vai trò, hệ điều hành, shell, bộ công cụ. | Chưa xác định | Chưa đủ dữ liệu ghép với tên máy quan sát được. |

Hai dòng là hai định danh, số máy vật lý chưa xác định. Chưa truy xuất được tên hoặc khác biệt của Device nào khác từ hội thoại, ngữ cảnh bộ nhớ được cung cấp hay tài liệu và lịch sử dự án đã rà. Khi có dữ liệu mới, ghi riêng nguồn và ngày xác nhận. Không suy ra cấu hình Device-L từ máy hiện tại.

## Nhận diện khi chuyển máy

Trong PowerShell, xem `[Environment]::MachineName`, `$PSVersionTable.PSVersion`, `git rev-parse --show-toplevel`, `git status --short --branch` và `git log -1 --oneline`. Đối chiếu bảng và [HANDOFF](HANDOFF.md). Nếu bí danh chưa rõ, ghi tên quan sát được và hỏi khi cần phân biệt. Chỉ thao tác trong checkout.

## Môi trường build

- SDK trong `pico-sdk-master/` khai báo 2.3.1, target `pico_w`. README mô tả Windows x64, CMake 4.5.1, Ninja 1.13.2, Arm GNU Toolchain 15.3.rel2, pioasm và picotool 2.3.1, Python 3. Trên máy quan sát được đã thấy các tệp công cụ trong `.tool/` gồm cấu hình pioasm. Phiên này chưa chạy kiểm tra phiên bản nhị phân hay Python.
- `.tool/`, `build-offline/`, `build-manual/` và `build-check/` bị bỏ qua bởi Git. Máy mới cần bộ công cụ riêng và cache build tại đúng checkout. Không chép cache chứa đường dẫn máy cũ. VS Code dùng `${workspaceFolder}` và `build-offline/compile_commands.json`.
- Từ gốc repo, `.\build-offline.cmd check` kiểm tra biên dịch/liên kết. `.\build-offline.cmd` xuất `build-offline/main.uf2` bằng picotool. `build-uf2.cmd` dùng cây `build-manual` cũ. Xem [README](../README.md).
- Đã thấy `main.elf` và `main.uf2` trong `build-offline/`. Chưa xác định firmware trên bo, thiết bị USB đang nối hoặc kết quả đo. Pico W là bo đích, tách biệt với định danh máy phát triển.
