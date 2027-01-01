---
id: CTX-TBB-HANDOFF-001
title: "Bàn giao Template_Project_Kn45nb"
version: "2.8.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T22:38:03+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Bàn giao Template_Project_Kn45nb

## Phát triển Template gốc

**P5.3 hoàn thành tại local. Tiếp theo trình duyệt P5.4 về Scoped Code, chuyển phạm vi và xử lý xung đột.**

1. Đọc [Extended Core](INDEX.md#extended-core), [Core 0.5.0](../.core/CHANGELOG.md) và [STD-Q23](decisions/ADR-0019.md). Bắt đầu P5.3 trên [RC14](devices/KN45N-RC14-UD.md), main tại `38e144f`, khi P5.1–P5.2 chưa commit. Kn45nb tự commit và push.
2. [PRJ-001](PROJECT.yaml) → [BR-001](records/branches/01a2d1e4-c28b-70b3-9be0-109235179b4a.yaml) → [TSK-001](records/tasks/01a2d1e4-c28b-70b3-9be0-109384ddd5fc.yaml) → [SUB-001](records/subtasks/01a2d1e4-c28b-70b3-9be0-1094bf8147b9.yaml) → [SES-001](records/sessions/01a2d1e4-c28b-70b3-9be0-10959216e808.yaml) trên [DEV-001](records/devices/01a2d1e4-c28b-70b3-9be0-10966fb6e62f.yaml). Giữ 28 UID chính thức. Sáu Code mới chờ đối chiếu lịch sử theo [ADR-0014](decisions/ADR-0014.md). Phiên tiếp theo cần Session riêng khi được duyệt.
3. Theo [kết quả P5.3](management/PROGRESS.md), lịch sử trước mốc này nằm trong Markdown. Giữ mốc STD-Q23. Nếu có quyết định mới, tiếp tục STD-Q24 và rà ở STD-Q30 theo [quy trình](conventions/WORKFLOW.md#cập-nhật-sau-mỗi-10-câu-thảo-luận).
4. Quyền 212–256 kết thúc cùng P5.3. Trình từng tệp quản trị và nhóm mã theo [quyền thao tác](governance/PERMISSIONS.md) trước khi ghi. Phạm vi đến P9. P10 để sau.

## Dự án con

Nếu mục tiêu là tạo dự án con, bắt đầu từ [Manifest](../PLATFORM_MANIFEST.md) và [quy trình khởi tạo](conventions/WORKFLOW.md#mục-đích-phiên). Không kế thừa bộ đếm STD của Template. Nếu dự án con đã có bàn giao riêng, dùng bàn giao đó.

## Lịch sử TheBatteryB

Đã lưu Q1–Q6, dừng trước Q7 về BMS. Không tiếp tục phát triển pin theo mặc định. Giữ [ADR-0011](decisions/ADR-0011.md) và firmware cũ tại gốc repo để tra cứu. Trong mã cũ chỉ đọc `TheBatteryB.c`.
