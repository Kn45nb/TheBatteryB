---
id: CTX-CORE-RECORDS-001
title: "Mẫu hồ sơ công việc"
version: "1.0.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T22:38:03+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Mẫu hồ sơ công việc

## Sử dụng

Mẫu YAML 1.2 dùng cú pháp JSON. Chuỗi trong dấu nhọn là chỗ cần thay, không phải dữ liệu hợp lệ. Chỉ tạo hồ sơ mới sau khi được duyệt. Chạy bộ sinh UUIDv7 đã kiểm chứng một lần cho từng đối tượng mới, đối chiếu trùng UID và thay các tham chiếu bằng UID đã cấp. Ghi cả created_at và updated_at theo ISO 8601 có múi giờ. Dùng provisional cho Code chưa đối chiếu lịch sử. Không chép mẫu thẳng vào thư mục hồ sơ.

| Mẫu | Schema | Đích từ gốc checkout |
| --- | --- | --- |
| [PROJECT](PROJECT.yaml) | [schema](../../schemas/PROJECT.schema.json) | `.context/PROJECT.yaml` |
| [BRANCH](BRANCH.yaml) | [schema](../../schemas/BRANCH.schema.json) | `.context/records/branches/<uid>.yaml` |
| [TASK](TASK.yaml) | [schema](../../schemas/TASK.schema.json) | `.context/records/tasks/<uid>.yaml` |
| [SUBTASK](SUBTASK.yaml) | [schema](../../schemas/SUBTASK.schema.json) | `.context/records/subtasks/<uid>.yaml` |
| [SESSION](SESSION.yaml) | [schema](../../schemas/SESSION.schema.json) | `.context/records/sessions/<uid>.yaml` |
| [DEVICE](DEVICE.yaml) | [schema](../../schemas/DEVICE.schema.json) | `.context/records/devices/<uid>.yaml` |

## Quan hệ

- Project khai báo danh sách Platform theo tên thư mục và chế độ đồng bộ. BASIC là mặc định. COORDINATED chưa tự kích hoạt Claim.
- Mọi hồ sơ còn lại có project_uid chung. Branch có parent_uid bằng Project UID. Task có cha là Branch, Subtask có cha là Task. depends_on chỉ tham chiếu Task hoặc Subtask và không được tạo vòng.
- Device gắn với Project qua project_uid, có hostname và profile trỏ đến Markdown trong .context/devices/. Hostname không thay UID.
- Task và Subtask chưa giao việc dùng UNASSIGNED cùng danh sách rỗng. Khi giao một máy dùng EXCLUSIVE. COLLABORATIVE cần từ hai máy. Các Device của Subtask phải thuộc phân công Task. Khai báo đường dẫn tương đối theo owned, shared, reference và excluded. Áp dụng giới hạn chặt hơn của cấp cha. Công cụ chỉ kiểm tra cấu trúc, không thực thi quyền truy cập.
- Session có parent_uid trỏ Task hoặc Subtask. device_uid phải thuộc phân công của công việc đó. Cần đối chiếu các Session trước khi thay phân công vì phiên bản này kiểm tra theo dữ liệu hiện tại.

## Kiểm chứng

Từ gốc checkout, dùng `core.cmd records --validate`, sau đó `core.cmd records --tree`. Chỉ tạo thư mục khi có hồ sơ. [Records](../../scripts/records.py) đọc các tệp hiện có và không tự sửa lỗi. Trùng Code trong cùng phạm vi sẽ chặn lần nạp. Với Code trùng ở nhiều phạm vi, dùng đường dẫn Code đầy đủ hoặc UID.
