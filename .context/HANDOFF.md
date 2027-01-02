---
id: CTX-TBB-HANDOFF-001
title: "Bàn giao Template_Project_Kn45nb"
version: "2.16.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T20:44:38+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
document_mode: HYBRID
report: CHECKPOINT
---

# Bàn giao Template_Project_Kn45nb

## Phát triển Template gốc

**Dừng sau P5.8.4.** Đầu vào main aec55fb. Kiểm tra Git và Device trước khi tiếp tục. Kn45nb tự commit và push bằng GitHub Desktop.

1. Đọc [Adaptive Context](INDEX.md#adaptive-context), [STD-Q36](decisions/ADR-0032.md) và [kết quả](verification/P5_8_4_RESULTS.md). Dùng Extended Core khi cần dự phòng.
2. SUB-003 đến [SUB-007](records/subtasks/01a2d6a4-d066-763b-bb05-f77552763518.yaml) đang ACTIVE / CLOSURE. Chờ Approval chính thức, không dùng lại quyền 729–784.
3. Chờ Kn45nb kiểm tra trước [P5.8.5](architecture/P5_8_MIGRATION.md). Đề xuất tiếp theo từ 785.

<!-- CORE:BEGIN CHECKPOINT sha256=e16caca4912b408b85f8862dfd487f5f8d619e39ab0a986e458c6fe8859fb3f0 -->
Project có 36 câu. Đã rà mốc 30. Mốc tiếp theo 40, còn 4 câu.
<!-- CORE:END CHECKPOINT -->

## Dự án con

Nếu mục tiêu là tạo dự án con, bắt đầu từ [Manifest](../PLATFORM_MANIFEST.md) và [quy trình khởi tạo](conventions/WORKFLOW.md#mục-đích-phiên). Không kế thừa bộ đếm STD của Template. Nếu dự án con đã có bàn giao riêng, dùng bàn giao đó.

## Lịch sử TheBatteryB

Đã lưu Q1–Q6, dừng trước Q7 về BMS. Không tiếp tục phát triển pin theo mặc định. Giữ [ADR-0011](decisions/ADR-0011.md) và firmware cũ tại gốc repo để tra cứu. Trong mã cũ chỉ đọc `TheBatteryB.c`.
