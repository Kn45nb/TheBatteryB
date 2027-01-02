---
id: CTX-TBB-HANDOFF-001
title: "Bàn giao Template_Project_Kn45nb"
version: "2.12.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T06:55:57+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Bàn giao Template_Project_Kn45nb

## Phát triển Template gốc

**Dừng sau P5.7.** Đầu vào main tại 6fca9cb. Phần P5.7 được thực hiện tại local trên KN45N-RC14-UD. Kiểm tra lại HEAD, diff, Device và trạng thái đồng bộ khi mở phiên. Kn45nb tự commit và push bằng GitHub Desktop.

1. Nạp [Extended Core](INDEX.md#extended-core). Đọc [kiến trúc](architecture/TEMPLATE_OVERVIEW.md), [tiến độ](management/PROGRESS.md) và [bằng chứng](verification/P5_RESULTS.md). Core 0.8.0, BASIC. STD-Q27–Q32 là thiết kế. Vẫn trình từng tệp quản trị và nhóm mã theo [quyền hiện hành](governance/PERMISSIONS.md).
2. [SUB-003](records/subtasks/01a2d24e-db19-7186-a6ff-33cf10e2acec.yaml) ACTIVE / CLOSURE. [SES-002](records/sessions/01a2d3ab-b411-77ae-a0b1-cf43b81799d5.yaml) đã xác minh lại. VER-001 FAILED thuộc revision trước. [VER-002](records/verifications/01a2d3ab-b411-77ae-a0b1-cf45f213a3b6.yaml) PASSED tại 6fca9cb. V05.09 đã sửa. Không đóng khi còn thiếu Approval. Không tái sử dụng Session, quyền hay mã duyệt cũ.
3. Project có 32 câu, [Checkpoint 30](verification/STD_Q30_REVIEW.md) đã rà, còn 8 đến 40. Kiểm tra qa --checkpoints cho từng phạm vi. Mã kế tiếp dự kiến STD-Q33. Nếu cần quyết định mới, ưu tiên tương thích schema và mức quyền khi mở Project cũ.
4. 482–535 thay 454–481, chỉ cho đợt P5.7. Đọc [kế hoạch P5.8](architecture/P5_8_MIGRATION.md) và [điều kiện P5.9](architecture/P5_9_ACCEPTANCE.md). Chờ User kiểm tra báo cáo. Lập phạm vi duyệt mới từ 536 trước khi ghi. Chưa triển khai P5.8–P9, P10 để sau.

## Dự án con

Nếu mục tiêu là tạo dự án con, bắt đầu từ [Manifest](../PLATFORM_MANIFEST.md) và [quy trình khởi tạo](conventions/WORKFLOW.md#mục-đích-phiên). Không kế thừa bộ đếm STD của Template. Nếu dự án con đã có bàn giao riêng, dùng bàn giao đó.

## Lịch sử TheBatteryB

Đã lưu Q1–Q6, dừng trước Q7 về BMS. Không tiếp tục phát triển pin theo mặc định. Giữ [ADR-0011](decisions/ADR-0011.md) và firmware cũ tại gốc repo để tra cứu. Trong mã cũ chỉ đọc `TheBatteryB.c`.
