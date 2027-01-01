---
id: CTX-TBB-HANDOFF-001
title: "Bàn giao Template_Project_Kn45nb"
version: "2.3.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T21:24:12+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Bàn giao Template_Project_Kn45nb

## Phát triển Template gốc

**P3.0 và P3.1 đã hoàn thành ở local. Bước tiếp theo là [trình phương án P3.2](management/BACKLOG.md#p32--trình-phương-án-chuyển-sdk).** Chưa chuyển SDK, chưa chạy V01 và chưa sang P4.

1. Đọc [Extended Core](INDEX.md#extended-core) cùng sáu hướng dẫn [Core 0.1.0](../.core/CHANGELOG.md). Kiểm tra Device, branch, HEAD và tệp chưa theo dõi. Đợt này bắt đầu trên [RC14](devices/KN45N-RC14-UD.md) tại `main` ở `76745f4`. Kn45nb tự commit và push. Khi đổi máy, xác minh có đủ Core, Platform và tài liệu Project.
2. Đọc [kiểm kê Platform](../.platform/raspberry-pi-pico/PLATFORM.yaml), [kết quả P3.0](management/PROGRESS.md#p30--rà-phụ-thuộc), [ADR-0015](decisions/ADR-0015.md) và [Manifest](../PLATFORM_MANIFEST.md). Cần giải quyết khác biệt giữa SDK trong repo và SDK do IDE chọn trước khi chuyển.
3. Giữ mốc STD-Q20. Nếu phát sinh quyết định mới, tiếp tục STD-Q21 và rà ở STD-Q30 theo [quy trình](conventions/WORKFLOW.md#cập-nhật-sau-mỗi-10-câu-thảo-luận).
4. Quyền 071–096 chỉ áp dụng cho hai đợt đã hoàn thành. Trình riêng [quyền](governance/PERMISSIONS.md) cho bước sau, kể cả đọc thêm mã cũ, đổi cấu hình hoặc thử nghiệm.

## Dự án con

Nếu mục tiêu là tạo dự án con, bắt đầu từ [Manifest](../PLATFORM_MANIFEST.md) và [quy trình khởi tạo](conventions/WORKFLOW.md#mục-đích-phiên). Không kế thừa bộ đếm STD của Template. Nếu dự án con đã có bàn giao riêng, dùng bàn giao đó.

## Lịch sử TheBatteryB

Đã lưu Q1–Q6, dừng trước Q7 về BMS. Không tiếp tục phát triển pin theo mặc định. Giữ [ADR-0011](decisions/ADR-0011.md) và firmware cũ tại gốc repo để tra cứu. Trong mã cũ chỉ đọc `TheBatteryB.c`.
