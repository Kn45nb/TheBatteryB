---
id: CTX-CORE-CHANGELOG-001
title: "Lịch sử Core"
version: "1.0.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T21:24:12+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Lịch sử Core

## 0.1.0 · Hướng dẫn dùng chung

Bản đầu tiên tách quy tắc sử dụng lại từ sáu tài liệu quản trị và quy ước của Project. Phiên bản gói nằm trong [VERSION](VERSION). Phiên bản ở đầu mỗi tài liệu chỉ theo dõi chính tài liệu đó.

| Nguồn | Hướng dẫn của Core |
| --- | --- |
| ACCESS_POLICY | [Ranh giới truy cập](rules/access/GUIDE.md) |
| PERMISSIONS | [Quyền và phê duyệt](rules/permissions/GUIDE.md) |
| SECURITY | [Phân loại và bảo vệ dữ liệu](rules/security/GUIDE.md) |
| WORKFLOW | [Quy trình làm việc](rules/workflow/GUIDE.md) |
| DOCUMENTATION | [Quản lý tài liệu](rules/documentation/GUIDE.md) |
| CODING | [Quy ước lập trình](rules/coding/GUIDE.md) |

Gói dùng Markdown và liên kết tương đối. Project cung cấp đầu vào, phạm vi, ví dụ và chính sách riêng. Chưa có bộ xử lý Policy tự động. Khi thiếu hướng dẫn hoặc có quy tắc mâu thuẫn, dừng phần phụ thuộc để đối chiếu. Không tự mở rộng quyền.

## Nâng cấp thủ công

1. Ghi nhận phiên bản hiện dùng, khác biệt cục bộ và nguồn khôi phục. Đọc thay đổi của phiên bản đích.
2. Đối chiếu quy tắc, liên kết và giới hạn của Project và Platform trên bản sao đã duyệt. Trình riêng các tệp cần sửa, bảo toàn tùy chỉnh và dữ liệu công việc.
3. Chỉ thay gói sau khi duyệt. Kiểm tra VERSION, liên kết, hồ sơ Project và các giới hạn quyền. Nếu phát hiện sai lệch, dừng và trình phương án phục hồi. Không tự đồng bộ sang dự án khác.
