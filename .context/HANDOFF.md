---
id: CTX-TBB-HANDOFF-001
title: "Bàn giao Template_Project_Kn45nb"
version: "2.11.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T00:32:55+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Bàn giao Template_Project_Kn45nb

## Phát triển Template gốc

**P5.6 bị chặn tại V05.09. Chưa sang P6.** Nhắc Kn45nb kiểm tra [tổng quan](architecture/TEMPLATE_OVERVIEW.md) và trình lại khi đủ điều kiện nghiệm thu.

1. Đọc [Extended Core](INDEX.md#extended-core), [STD-Q26](decisions/ADR-0022.md) và [kết quả](verification/P5_RESULTS.md). main tại 1937a9e, thay đổi còn local. Kn45nb tự commit và push.
2. Tạm dừng MOVE khi có quyền liên quan. Đề xuất 452–453 cho moves.py và tests/test_moves.py trong .core/scripts. Chờ duyệt riêng. Kiểm tra lại 46 ca, hồi quy và bằng chứng trước khi nâng Core. Trình riêng việc cập nhật hồ sơ sau khi sửa. Không chuyển tiếp quyền 396–451 sang phạm vi mới.
3. [SUB-003](records/subtasks/01a2d24e-db19-7186-a6ff-33cf10e2acec.yaml) BLOCKED, [Session](records/sessions/01a2d24e-db19-7186-a6ff-33d0b04c3d67.yaml) của DEV-001 và [VER-001](records/verifications/01a2d24e-db19-7186-a6ff-33d18ad0f45f.yaml) FAILED. Các Code mới provisional. Không tái sử dụng Session. TSK-001 và SUB-002 chưa đóng. Không có hồ sơ Approval chính thức. Giữ 60 UID.
4. Project đã chốt [STD-Q26](records/questions/01a2d24e-db19-7186-a6ff-33d6caa21bc3.yaml), mốc tiếp theo 30, còn 4. Câu kế tiếp nếu có là STD-Q27. Rà qa --checkpoints và [quyền](governance/PERMISSIONS.md) trước khi tiếp tục. P10 để sau.

## Dự án con

Nếu mục tiêu là tạo dự án con, bắt đầu từ [Manifest](../PLATFORM_MANIFEST.md) và [quy trình khởi tạo](conventions/WORKFLOW.md#mục-đích-phiên). Không kế thừa bộ đếm STD của Template. Nếu dự án con đã có bàn giao riêng, dùng bàn giao đó.

## Lịch sử TheBatteryB

Đã lưu Q1–Q6, dừng trước Q7 về BMS. Không tiếp tục phát triển pin theo mặc định. Giữ [ADR-0011](decisions/ADR-0011.md) và firmware cũ tại gốc repo để tra cứu. Trong mã cũ chỉ đọc `TheBatteryB.c`.
