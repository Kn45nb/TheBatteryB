---
id: CTX-TBB-HANDOFF-001
title: "Bàn giao Template_Project_Kn45nb"
version: "2.5.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T21:42:07+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Bàn giao Template_Project_Kn45nb

## Phát triển Template gốc

**P4.0–P4.1 hoàn thành tại local. Tiếp theo trình duyệt P5, bắt đầu bằng kiểm chứng bộ sinh UUIDv7 theo [ADR-0014](decisions/ADR-0014.md).**

1. Đọc [Extended Core](INDEX.md#extended-core) và [Core 0.2.0](../.core/CHANGELOG.md). Đợt P4.0–P4.1 bắt đầu trên [RC14](devices/KN45N-RC14-UD.md), nhánh `main` tại `941f0e3`. Kn45nb tự commit và push. Khi đổi máy, kiểm tra HEAD và đủ 3.610 tệp SDK trong Platform.
2. [V01–V03 đã đạt](management/PROGRESS.md). [Rule Policy](../README.md#kiểm-tra-rule-policy) dùng Code tạm. Chưa cấp UID chính thức. Khi chuyển sang UID, kiểm tra lại sáu nhóm và các tham chiếu. Chưa build do thiếu công cụ trên máy. Xem [Manifest](../PLATFORM_MANIFEST.md) và theo dõi V10 ở P7.
3. Giữ mốc STD-Q20. Nếu phát sinh quyết định mới, tiếp tục STD-Q21 và rà ở STD-Q30 theo [quy trình](conventions/WORKFLOW.md#cập-nhật-sau-mỗi-10-câu-thảo-luận).
4. Quyền 126–144 kết thúc cùng đợt P4.0–P4.1. Trình riêng từng tệp quản trị và từng nhóm mã theo [quyền thao tác](governance/PERMISSIONS.md) trước khi ghi. Phạm vi hiện tại đến P9. P10 để sau.

## Dự án con

Nếu mục tiêu là tạo dự án con, bắt đầu từ [Manifest](../PLATFORM_MANIFEST.md) và [quy trình khởi tạo](conventions/WORKFLOW.md#mục-đích-phiên). Không kế thừa bộ đếm STD của Template. Nếu dự án con đã có bàn giao riêng, dùng bàn giao đó.

## Lịch sử TheBatteryB

Đã lưu Q1–Q6, dừng trước Q7 về BMS. Không tiếp tục phát triển pin theo mặc định. Giữ [ADR-0011](decisions/ADR-0011.md) và firmware cũ tại gốc repo để tra cứu. Trong mã cũ chỉ đọc `TheBatteryB.c`.
