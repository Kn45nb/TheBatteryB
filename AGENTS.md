---
id: CTX-TBB-AGENTS-001
title: "Quy tắc làm việc với TheBatteryB"
version: "1.0.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2026-12-31T23:59:38+07:00"
updated_by: Codex
device: "KN45N-B550-ARP"
---

# Quy tắc làm việc với TheBatteryB

Bắt đầu mỗi phiên bằng tiếng Việt. Đọc [chỉ mục Context](.context/INDEX.md) và các chính sách được dẫn ở đó trước khi thao tác. Kiểm tra gốc Git, nhánh, commit và thay đổi cục bộ. Giữ nguyên công việc có sẵn của người dùng.

## Phạm vi kỹ thuật

Đọc [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md) để phân biệt firmware tham khảo trong `TheBatteryB/` và dự án mới sẽ tự thiết lập theo mẫu RBP_PicoW. Không suy ra quyền sửa mã cũ, sao chép SDK hoặc truy cập dự án khác từ quyết định thiết kế này.

## Làm việc và phê duyệt

1. Xác định mục tiêu, dùng lại các câu trả lời đã có. Với thiết kế mới, thảo luận, chốt phương án rồi mới viết mã khi được duyệt thực hiện.
2. Áp dụng [quyền thao tác](.context/governance/PERMISSIONS.md), [phạm vi truy cập](.context/governance/ACCESS_POLICY.md) và [bảo mật](.context/governance/SECURITY.md). Chỉ tự đọc dữ liệu thông thường liên quan trong dự án.
3. Trình riêng từng tệp quản trị, kể cả `AGENTS.md`, `PROJECT_CONTEXT.md` và từng tệp trong `.context/`. Với mã nguồn, trình theo nhóm cùng chức năng và liệt kê tệp. Không mở rộng quyền từ một mục đã duyệt sang mục khác.
4. Đọc lại trước khi ghi. Nếu có thay đổi đồng thời, giữ nguyên phần xung đột, báo khác biệt và tiếp tục phần độc lập đã duyệt.
5. Báo tệp đã đổi, kiểm chứng thực tế, giới hạn và việc còn mở. Đề xuất riêng việc cập nhật Context khi cần. Ghi nhận kết quả build và thử trên bo riêng biệt.
