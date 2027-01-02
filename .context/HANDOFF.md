---
id: CTX-TBB-HANDOFF-001
title: "Bàn giao Template_Project_Kn45nb"
version: "2.13.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T07:39:32+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Bàn giao Template_Project_Kn45nb

## Phát triển Template gốc

**Dừng sau P5.8.1.** Đầu vào main tại 204bb42, KN45N-RC14-UD. Phần mới ở local khi bàn giao. Kiểm tra lại Git, Device và thay đổi đồng thời. Kn45nb tự commit và push qua GitHub Desktop.

1. Nạp [Extended Core](INDEX.md#extended-core), [quyền hiện hành](governance/PERMISSIONS.md) và [STD-Q33](decisions/ADR-0029.md). Core 0.8.0, Project schema 0.9.0. Chạy `core.cmd doctor` và `core.cmd profiles --explain`. Template chọn ADVANCED + ASSISTED + BASIC. RUL-005 vẫn đòi duyệt từng tệp quản trị.
2. [SUB-004](records/subtasks/01a2d3d4-e9c5-712b-909c-c30bc35abdcb.yaml) và SUB-003 cùng ACTIVE / CLOSURE. [VER-001 của SUB-004](records/verifications/01a2d3d4-e9c5-712b-909c-c31296d35f57.yaml) PASSED. [Bằng chứng](verification/P5_8_1_RESULTS.md). Còn thiếu Approval đúng revision. Không cấp quyền hồi tố hoặc dùng lại Session.
3. Project 33 câu, đã rà 30, còn 7 đến 40. Rà qa --checkpoints. Tiếp theo dự kiến STD-Q34 về Hybrid Approval tại P5.8.2. Xem [kế hoạch](architecture/P5_8_MIGRATION.md). Chưa thực hiện.
4. Quyền 536–592 chỉ áp dụng đợt P5.8.1. Chờ Kn45nb kiểm tra và trình phạm vi mới từ 593. Không chuyển tiếp quyền sang Git, thiết bị, Project con hay giai đoạn sau.

## Dự án con

Nếu mục tiêu là tạo dự án con, bắt đầu từ [Manifest](../PLATFORM_MANIFEST.md) và [quy trình khởi tạo](conventions/WORKFLOW.md#mục-đích-phiên). Không kế thừa bộ đếm STD của Template. Nếu dự án con đã có bàn giao riêng, dùng bàn giao đó.

## Lịch sử TheBatteryB

Đã lưu Q1–Q6, dừng trước Q7 về BMS. Không tiếp tục phát triển pin theo mặc định. Giữ [ADR-0011](decisions/ADR-0011.md) và firmware cũ tại gốc repo để tra cứu. Trong mã cũ chỉ đọc `TheBatteryB.c`.
