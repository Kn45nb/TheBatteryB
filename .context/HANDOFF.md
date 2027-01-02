---
id: CTX-TBB-HANDOFF-001
title: "Bàn giao Template_Project_Kn45nb"
version: "2.14.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T08:14:00+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Bàn giao Template_Project_Kn45nb

## Phát triển Template gốc

**Dừng sau P5.8.2.** Đầu vào main e25cba0. Kiểm tra Git và Device trước khi tiếp tục. Kn45nb tự commit và push bằng GitHub Desktop.

1. Đọc [Extended Core](INDEX.md#extended-core), [STD-Q34](decisions/ADR-0030.md) và [kết quả](verification/P5_8_2_RESULTS.md). Core 0.8.0, ADVANCED + ASSISTED + BASIC.
2. [SUB-005](records/subtasks/01a2d3f5-f2a3-7287-aa05-a135df038723.yaml), SUB-004 và SUB-003 đang ACTIVE / CLOSURE. Thiếu Approval chính thức. Không dùng lại quyền 593–678.
3. Project 34 câu, đã rà 30, còn 6 tới 40. Chờ Kn45nb kiểm tra trước [P5.8.3](architecture/P5_8_MIGRATION.md). Đề xuất tiếp theo từ 679.

## Dự án con

Nếu mục tiêu là tạo dự án con, bắt đầu từ [Manifest](../PLATFORM_MANIFEST.md) và [quy trình khởi tạo](conventions/WORKFLOW.md#mục-đích-phiên). Không kế thừa bộ đếm STD của Template. Nếu dự án con đã có bàn giao riêng, dùng bàn giao đó.

## Lịch sử TheBatteryB

Đã lưu Q1–Q6, dừng trước Q7 về BMS. Không tiếp tục phát triển pin theo mặc định. Giữ [ADR-0011](decisions/ADR-0011.md) và firmware cũ tại gốc repo để tra cứu. Trong mã cũ chỉ đọc `TheBatteryB.c`.
