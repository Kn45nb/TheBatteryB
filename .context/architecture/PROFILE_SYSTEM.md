---
id: CTX-TPL-PROFILE-SYSTEM-001
title: "P5.8.1 · Cách Core phân giải Profile"
version: "1.1.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T08:14:00+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# P5.8.1 · Cách Core phân giải Profile

[STD-Q33](../decisions/ADR-0029.md) tách ba trục. Template gốc dùng ADVANCED + ASSISTED + BASIC. [Project mẫu](../../.core/templates/records/PROJECT.yaml) dùng STANDARD + ASSISTED + BASIC. Các giá trị này hướng dẫn phân giải cấu hình. AGENTS và quyền hiện hành vẫn áp dụng.

## Dữ liệu và luồng đọc

1. [records.py](../../.core/scripts/records.py) chọn schema theo schema_version của Project. Bản [0.5.0](../../.core/schemas/PROJECT_0_5.schema.json) đi theo LEGACY, không có UID Profile, không tự thêm trường. Bản [0.9.0](../../.core/schemas/PROJECT.schema.json) yêu cầu management.profile_uid và autonomy.profile_uid. Cả hai giữ sync_mode độc lập.
2. [profiles.py](../../.core/scripts/profiles.py) đọc [danh mục](../../.core/profiles/CAPABILITIES.yaml) và Profile trong checkout hiện tại. Kiểm tra cấu trúc, khóa, tập giá trị, trục, tên tệp và UUIDv7. Từ chối UID thiếu, trùng hoặc trỏ sai loại. Giữ định danh ngoài dãy Code của hồ sơ công việc.
3. [rules.py](../../.core/scripts/rules.py) chỉ lấy Rule bảo vệ từ Core trong tập đã hợp nhất. Không cho khai báo của Project cùng tên thay thế nguồn. Mọi lỗi dữ liệu chặn phân giải thay vì dùng quyền rộng hơn.
4. requested cho biết lựa chọn theo Code. resolved chứa Capability của các UID được chọn. effective mô tả kiểm tra hiện có. Truy vấn chỉ đọc, grants_issued luôn false. Khi chưa có chức năng thực thi, tra unsupported và đối chiếu chính sách thủ công.

## Management

| Khả năng | ESSENTIAL | STANDARD | ADVANCED |
| --- | --- | --- | --- |
| Task | OPTIONAL | REQUIRED | REQUIRED |
| Subtask | OPTIONAL | OPTIONAL | OPTIONAL |
| Session, Handoff, Audit | MINIMAL | STANDARD | DETAILED |
| Device và Lifecycle | BASIC | STANDARD | DETAILED |
| Approval và Verification | REQUIRED_ONLY | SCOPED | DETAILED |
| Event | MINIMAL | SELECTIVE | DETAILED |
| Q&A và Checkpoint | ENABLED | ENABLED | ENABLED |

Đây là cấu hình yêu cầu. P5.8.1 tiếp tục kiểm tra hồ sơ theo Core hiện tại. ESSENTIAL không bỏ điều kiện đóng, ADVANCED không tự sinh thêm Event. Subtask vẫn tối đa một cấp.

## Autonomy

| Hoạt động | MANUAL | ASSISTED | DELEGATED |
| --- | --- | --- | --- |
| Đọc trong quyền, phân tích | AUTO | AUTO | AUTO |
| Task, Session, kiểm thử, Verification và Context | EXPLICIT | SCOPE_APPROVED | SCOPE_APPROVED |
| Sửa mã nguồn | EXPLICIT | FUNCTION_APPROVED | SCOPE_APPROVED |
| Thay kiến trúc, Core, quyền, commit và push | EXPLICIT | EXPLICIT | EXPLICIT |
| Git phá hủy | LOCKED | LOCKED | LOCKED |

AUTO chỉ áp dụng trong phạm vi được phép. SCOPE_APPROVED cần quyền theo phạm vi. FUNCTION_APPROVED cần duyệt nhóm chức năng. EXPLICIT cần duyệt riêng. LOCKED chặn thao tác. P5.8.1 vẫn yêu cầu kiểm tra quyền thật trước mỗi lần ghi.

| Nguồn | Giới hạn đang áp dụng |
| --- | --- |
| RUL-001–003 | Kiểm tra đường dẫn thực, quyền ngoài checkout và phân loại đọc |
| RUL-004–006 | Duyệt thao tác ghi, từng tài liệu quản trị và nhóm mã |
| RUL-007 | Git cần duyệt riêng |
| RUL-026–027 | Approval hợp lệ và kiểm tra đóng công việc |

## Ma trận và chuyển đổi

Ba mức quản lý × ba mức tự chủ × hai Sync Mode cho 18 cấu hình. Xem [CLI](../../.core/profiles/README.md) và [ma trận thực chạy](../verification/P5_8_1_RESULTS.md). Chín cấu hình BASIC hỗ trợ quy trình hiện có. Chín cấu hình COORDINATED báo UNSUPPORTED cho đồng bộ điều phối, không hạ ngầm xuống BASIC.

Đọc bản cũ, kiểm tra trạng thái Git và quyền, lập kế hoạch, đối chiếu thay đổi, xin duyệt, kiểm tra lại SHA-256 ngay trước ghi rồi kiểm chứng bản mới. Giữ UID, Code, Platform, chế độ đồng bộ, Q&A, mốc tạo và liên kết. Chỉ đổi schema, hai tham chiếu và updated_at. Khi phải quay lại, đối chiếu phiên bản gốc cùng thay đổi mới của User trước khi phục hồi phần được phép. Không tự reset Git.

[Hybrid Approval](HYBRID_APPROVAL.md) kiểm tra từng mục kể cả khi dùng DELEGATED. Profile không tự cấp quyền.
