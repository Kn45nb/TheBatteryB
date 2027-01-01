---
id: CTX-TBB-INDEX-001
title: "Chỉ mục Context của TheBatteryB"
version: "1.2.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T07:58:50+07:00"
updated_by: Codex
device: "KN45N-B550-ARP"
---

# Chỉ mục Context của TheBatteryB

## Extended Core

1. [AGENTS](../AGENTS.md) quy định cách làm việc.
2. [INDEX](INDEX.md) và ba chính sách về [quyền thao tác](governance/PERMISSIONS.md), [phạm vi truy cập](governance/ACCESS_POLICY.md) và [bảo mật](governance/SECURITY.md) là tài liệu bắt buộc.
3. [PROJECT](PROJECT.md) ghi mục tiêu pin và lộ trình.
4. [WORKFLOW](conventions/WORKFLOW.md) quy định Q&A, phê duyệt và kiểm chứng.
5. [PROGRESS](management/PROGRESS.md) ghi bằng chứng hiện có.
6. [HANDOFF](HANDOFF.md) xác định điểm tiếp tục.

Sau đó đọc [cách trao đổi](knowledge/MEMORY.md#cách-trao-đổi) và [Device](devices/INDEX.md). Khi tài liệu khác mốc, đối chiếu nhánh, yêu cầu mới nhất và bằng chứng. Báo bất đồng trước khi ghi.

Kiểm tra gốc checkout, branch, HEAD và diff local. Nếu thiếu chính sách, tra nhánh và lịch sử trước khi đề xuất khôi phục. Không tự tạo lại tệp hoặc suy đoán quyền ghi.

## Điều hướng theo nhiệm vụ

| Nhiệm vụ | Nguồn chính |
| --- | --- |
| Phân tích đường đi dữ liệu | [Hệ thống](architecture/SYSTEM.md) và [trách nhiệm module](modules/INDEX.md) |
| Tra lựa chọn đã chốt | [Chỉ mục ADR](decisions/INDEX.md) |
| Lên kế hoạch và kiểm thử | [Backlog](management/BACKLOG.md) và [ca kiểm chứng](verification/BATTERY.md) |
| Viết mã hoặc tài liệu | [CODING](conventions/CODING.md) và [DOCUMENTATION](conventions/DOCUMENTATION.md) |
| Đối chiếu firmware cũ và build | [USB HID](knowledge/MEMORY.md#firmware-tham-khảo-và-usb-hid) và [môi trường B550](knowledge/MEMORY.md#môi-trường-build-trên-b550) |
| Tiếp tục phiên | [Bàn giao](HANDOFF.md) và [tiến độ](management/PROGRESS.md) |

Tài liệu RBP_PicoW trên nhánh khác chỉ có giá trị tham khảo. Không nhập lịch sử kỹ thuật, kết quả build, số câu thảo luận hay phê duyệt cũ vào TheBatteryB.
