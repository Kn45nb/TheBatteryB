---
id: CTX-TBB-INDEX-001
title: "Chỉ mục Context của TheBatteryB"
version: "1.0.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2026-12-31T23:59:38+07:00"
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
