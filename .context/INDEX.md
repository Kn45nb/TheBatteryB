---
id: CTX-TBB-INDEX-001
title: "Chỉ mục Context của TheBatteryB"
version: "1.1.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T01:42:57+07:00"
updated_by: Codex
device: "KN45N-B550-ARP"
---

# Chỉ mục Context của TheBatteryB

## Thứ tự đọc đầu phiên

| Bước | Nguồn chính | Câu hỏi cần trả lời |
| --- | --- | --- |
| 1 | [AGENTS.md](../AGENTS.md) | Phiên làm việc cần tuân theo quy trình nào? |
| 2 | [INDEX.md](INDEX.md) | Tìm quy tắc và thông tin dự án ở đâu? |
| 3 | [PERMISSIONS.md](governance/PERMISSIONS.md) | Hành động nào được phép, trong bao lâu? |
| 4 | [ACCESS_POLICY.md](governance/ACCESS_POLICY.md) | Tài nguyên nào nằm trong phạm vi? |
| 5 | [SECURITY.md](governance/SECURITY.md) | Có cần duyệt riêng vì mức độ nhạy cảm không? |
| 6 | [PROJECT_CONTEXT.md](../PROJECT_CONTEXT.md) | Phần nào là mã cũ, định hướng mới là gì? |

## Kiểm tra trước khi tiếp tục

Dùng `git rev-parse --show-toplevel`, `git --no-optional-locks status --short --branch`, `git log -1 --oneline` và xem diff liên quan trong phạm vi đã cho phép. Nếu thiếu chính sách, kiểm tra nhánh và lịch sử. Không tự tạo lại tệp hoặc suy đoán quyền ghi.

Bộ Context ban đầu quản lý quyền truy cập. `PROJECT_CONTEXT.md` tiếp tục là nguồn mô tả kỹ thuật. Việc khởi tạo Context không cấp quyền thiết lập môi trường hay triển khai firmware.

## Extended Core

Ở bước 2, đọc các chính sách quản trị trong bảng đầu phiên. Đối chiếu PROJECT_CONTEXT ở bước 3 để nhận diện phạm vi dự án cũ. Dùng thứ tự sau cho phiên làm việc đầy đủ.

1. [AGENTS](../AGENTS.md) quy định cách làm việc.
2. [INDEX](INDEX.md) và [các chính sách](#thứ-tự-đọc-đầu-phiên) xác định phạm vi và quyền.
3. [PROJECT](PROJECT.md) ghi mục tiêu pin và lộ trình.
4. [WORKFLOW](conventions/WORKFLOW.md) quy định Q&A, phê duyệt và kiểm chứng.
5. [PROGRESS](management/PROGRESS.md) ghi bằng chứng hiện có.
6. [HANDOFF](HANDOFF.md) xác định điểm tiếp tục.

Sau đó đọc [cách trao đổi](knowledge/MEMORY.md#cách-trao-đổi) và [Device](devices/INDEX.md). Khi tài liệu khác mốc, đối chiếu nhánh, yêu cầu mới nhất và bằng chứng. Báo bất đồng trước khi ghi.

## Điều hướng theo nhiệm vụ

| Nhiệm vụ | Nguồn chính |
| --- | --- |
| Phân tích đường đi dữ liệu | [Hệ thống](architecture/SYSTEM.md) và [trách nhiệm module](modules/INDEX.md) |
| Tra lựa chọn đã chốt | [Chỉ mục ADR](decisions/INDEX.md) |
| Lên kế hoạch và kiểm thử | [Backlog](management/BACKLOG.md) và [ca kiểm chứng](verification/BATTERY.md) |
| Viết mã hoặc tài liệu | [CODING](conventions/CODING.md) và [DOCUMENTATION](conventions/DOCUMENTATION.md) |
| Tiếp tục phiên | [Bàn giao](HANDOFF.md) và [tiến độ](management/PROGRESS.md) |

Tài liệu RBP_PicoW trên nhánh khác chỉ có giá trị tham khảo. Không nhập lịch sử kỹ thuật, kết quả build, số câu thảo luận hay phê duyệt cũ vào TheBatteryB.
