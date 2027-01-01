---
id: CTX-TBB-HANDOFF-001
title: "Bàn giao Template_Project_Kn45nb"
version: "2.4.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T21:36:43+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Bàn giao Template_Project_Kn45nb

## Phát triển Template gốc

**P3 hoàn thành tại local. Tiếp theo trình duyệt P4 theo [ADR-0015](decisions/ADR-0015.md) và [V02–V03](management/BACKLOG.md#kiểm-chứng-template).**

1. Đọc [Extended Core](INDEX.md#extended-core) và [Core 0.1.0](../.core/CHANGELOG.md). Đợt P3.2–P3.3 bắt đầu trên [RC14](devices/KN45N-RC14-UD.md), nhánh `main` tại `ae240c0`. Kn45nb tự commit và push. Khi đổi máy, kiểm tra HEAD và đủ 3.610 tệp SDK trong Platform.
2. [V01 đã đạt](management/PROGRESS.md#p33--v01). Chưa build do thiếu công cụ trên máy. Xem [Manifest](../PLATFORM_MANIFEST.md) và theo dõi V10 ở P7.
3. Giữ mốc STD-Q20. Nếu phát sinh quyết định mới, tiếp tục STD-Q21 và rà ở STD-Q30 theo [quy trình](conventions/WORKFLOW.md#cập-nhật-sau-mỗi-10-câu-thảo-luận).
4. Quyền 097–125 kết thúc cùng đợt P3. Trình riêng từng tệp quản trị và từng nhóm mã theo [quyền thao tác](governance/PERMISSIONS.md) trước khi ghi. Phạm vi hiện tại đến P9. P10 để sau.

## Dự án con

Nếu mục tiêu là tạo dự án con, bắt đầu từ [Manifest](../PLATFORM_MANIFEST.md) và [quy trình khởi tạo](conventions/WORKFLOW.md#mục-đích-phiên). Không kế thừa bộ đếm STD của Template. Nếu dự án con đã có bàn giao riêng, dùng bàn giao đó.

## Lịch sử TheBatteryB

Đã lưu Q1–Q6, dừng trước Q7 về BMS. Không tiếp tục phát triển pin theo mặc định. Giữ [ADR-0011](decisions/ADR-0011.md) và firmware cũ tại gốc repo để tra cứu. Trong mã cũ chỉ đọc `TheBatteryB.c`.
