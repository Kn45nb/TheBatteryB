---
id: CTX-TBB-INDEX-001
title: "Chỉ mục Context của Template_Project_Kn45nb"
version: "2.0.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T20:32:50+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Chỉ mục Context của Template_Project_Kn45nb

## Extended Core

1. [AGENTS](../AGENTS.md) quy định cách làm việc.
2. [INDEX](INDEX.md) và ba chính sách về [quyền thao tác](governance/PERMISSIONS.md), [phạm vi truy cập](governance/ACCESS_POLICY.md) và [bảo mật](governance/SECURITY.md) là tài liệu bắt buộc.
3. [PROJECT](PROJECT.md) ghi mục tiêu Template và phạm vi Platform.
4. [WORKFLOW](conventions/WORKFLOW.md) quy định Q&A, phê duyệt và kiểm chứng.
5. [PROGRESS](management/PROGRESS.md) ghi bằng chứng hiện có.
6. [HANDOFF](HANDOFF.md) xác định điểm tiếp tục.

Sau đó đọc [cách trao đổi](knowledge/MEMORY.md#cách-trao-đổi) và [Device](devices/INDEX.md). Khi tài liệu khác mốc, đối chiếu nhánh, yêu cầu mới nhất và bằng chứng. Báo bất đồng trước khi ghi.

Kiểm tra gốc checkout, branch, HEAD và diff local. Nếu thiếu chính sách, tra nhánh và lịch sử trước khi đề xuất khôi phục. Không tự tạo lại tệp hoặc suy đoán quyền ghi.

## Điều hướng theo nhiệm vụ

| Nhiệm vụ | Nguồn chính |
| --- | --- |
| Clone hoặc đổi Platform | [Manifest](../PLATFORM_MANIFEST.md) |
| Thiết kế Template | [Core](decisions/ADR-0012.md), [phối hợp Device](decisions/ADR-0013.md) và [backlog](management/BACKLOG.md) |
| Lịch sử đường đi dữ liệu pin | [Hệ thống](architecture/SYSTEM.md) và [trách nhiệm module](modules/INDEX.md) |
| Tra lựa chọn đã chốt | [Chỉ mục ADR](decisions/INDEX.md) |
| Lịch sử kiểm thử pin | [Backlog](management/BACKLOG.md) và [ca kiểm chứng](verification/BATTERY.md) |
| Viết mã hoặc tài liệu | [CODING](conventions/CODING.md) và [DOCUMENTATION](conventions/DOCUMENTATION.md) |
| Đối chiếu firmware cũ và build | [USB HID](knowledge/MEMORY.md#firmware-tham-khảo-và-usb-hid) và [môi trường B550](knowledge/MEMORY.md#môi-trường-build-trên-b550) |
| Tiếp tục phiên | [Bàn giao](HANDOFF.md) và [tiến độ](management/PROGRESS.md) |

Tài liệu RBP_PicoW trên nhánh khác chỉ có giá trị tham khảo. Không nhập lịch sử kỹ thuật, kết quả build, số câu thảo luận hay phê duyệt cũ vào dự án mới. Các chính sách mang tên TheBatteryB vẫn có hiệu lực tại checkout này. Tài liệu kỹ thuật về pin chỉ dùng để tra cứu.
