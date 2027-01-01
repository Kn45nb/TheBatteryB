---
id: CTX-CORE-ACCESS-001
title: "Phạm vi truy cập"
version: "1.1.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T22:26:13+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Phạm vi truy cập

## Xác định gốc dự án

Đối chiếu thư mục người dùng mở với `git rev-parse --show-toplevel` và AGENTS.md. Dùng đường dẫn tương đối từ gốc checkout. Kiểm tra đường dẫn thực của nguồn, đích và thư mục cha hiện hữu gần nhất trước khi tạo mới. Kiểm tra cả `..`, liên kết tượng trưng, junction, submodule và đường dẫn do script tạo. Nếu đích vượt phạm vi hoặc chưa xác định được, dừng phần phụ thuộc và xin duyệt mở rộng.

## Ngoài checkout

Trước khi truy cập dự án khác, xác định mục đích, đường dẫn, tài liệu và thời hạn được duyệt. Ưu tiên Context tái sử dụng, giao diện công khai, đầu vào và đầu ra. Đọc sâu mã nội bộ hoặc sao chép tài nguyên cần phạm vi tương ứng.

Công cụ trong thư mục người dùng, thiết bị, dịch vụ mạng và kho từ xa có phạm vi riêng. Không suy ra quyền từ khả năng truy cập của tài khoản. Áp dụng đồng thời [quy tắc bảo mật](../security/GUIDE.md) và giới hạn của môi trường. Các quy tắc này hướng dẫn trợ lý, không thay đổi quyền hệ thống tệp.

## Hybrid ID

| Code | Key | Policy |
| --- | --- | --- |
| [RUL-001](RULES.yaml) | access.verify_real_path | LOCKED |
| [RUL-002](RULES.yaml) | access.separate_external_approval | LOCKED |
| [RUL-003](RULES.yaml) | access.automatic_read_classes | RESTRICT_ONLY |
