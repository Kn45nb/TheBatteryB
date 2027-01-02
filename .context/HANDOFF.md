---
id: CTX-TBB-HANDOFF-001
title: "Bàn giao Template_Project_Kn45nb"
version: "2.15.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T20:24:47+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
document_mode: HYBRID
report: CHECKPOINT
---

# Bàn giao Template_Project_Kn45nb

## Phát triển Template gốc

**Dừng sau P5.8.3.** Đầu vào main 9bbc558. Kiểm tra Git và Device trước khi tiếp tục. Kn45nb tự commit và push bằng GitHub Desktop.

1. Đọc [Extended Core](INDEX.md#extended-core), [STD-Q35](decisions/ADR-0031.md) và [kết quả](verification/P5_8_3_RESULTS.md). Core 0.8.0, ADVANCED + ASSISTED + BASIC.
2. [SUB-006](records/subtasks/01a2d691-fafe-772c-a58f-fc7badff6bfa.yaml), [SUB-005](records/subtasks/01a2d3f5-f2a3-7287-aa05-a135df038723.yaml), SUB-004 và SUB-003 đang ACTIVE / CLOSURE. Thiếu Approval chính thức. Không dùng lại quyền 679–728.
3. Chờ Kn45nb kiểm tra trước [P5.8.4](architecture/P5_8_MIGRATION.md). Đề xuất tiếp theo từ 729.

<!-- CORE:BEGIN CHECKPOINT sha256=9effb8f19d2bf57c13aa29e4b70f5da5019d83db79b35c5e55020aee8a1edf9f -->
Project có 35 câu. Đã rà mốc 30. Mốc tiếp theo 40, còn 5 câu.
<!-- CORE:END CHECKPOINT -->

## Dự án con

Nếu mục tiêu là tạo dự án con, bắt đầu từ [Manifest](../PLATFORM_MANIFEST.md) và [quy trình khởi tạo](conventions/WORKFLOW.md#mục-đích-phiên). Không kế thừa bộ đếm STD của Template. Nếu dự án con đã có bàn giao riêng, dùng bàn giao đó.

## Lịch sử TheBatteryB

Đã lưu Q1–Q6, dừng trước Q7 về BMS. Không tiếp tục phát triển pin theo mặc định. Giữ [ADR-0011](decisions/ADR-0011.md) và firmware cũ tại gốc repo để tra cứu. Trong mã cũ chỉ đọc `TheBatteryB.c`.
