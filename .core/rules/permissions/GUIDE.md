---
id: CTX-CORE-PERMISSIONS-001
title: "Quyền và phê duyệt"
version: "1.3.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T08:12:45+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Quyền và phê duyệt

## Quyền cơ bản

| Mã | Quyền | Điều kiện |
| --- | --- | --- |
| PER-001 | READ (R) | Đọc, tìm kiếm và phân tích dữ liệu thông thường liên quan trong checkout theo phạm vi và phân loại bảo mật. |
| PER-002 | ADD (A) | Duyệt trước khi tạo tệp, thư mục hoặc tài nguyên. |
| PER-003 | UPDATE (U) | Duyệt trước khi sửa, ghi đè, đổi cấu hình hoặc trạng thái Git. |
| PER-004 | DELETE (D) | Chỉ xóa đúng tài nguyên được duyệt rõ ràng. Báo nguy cơ mất dữ liệu và cách phục hồi. |

Xét tác động thực tế của cả lệnh, script, tiến trình con và chuyển hướng. Sao chép cần R nguồn và A hoặc U đích. Di chuyển cần thêm D nguồn. Xóa một đoạn trong tệp là U, phải nêu dữ liệu hoặc chức năng bị mất.

## Trình duyệt và thời hạn

Mỗi đề xuất ghi mã, hành động, đường dẫn, mục đích, thời hạn, ảnh hưởng và kết quả dự kiến. Duyệt riêng từng tệp Context, kể cả metadata, liên kết và nhật ký. Mã nguồn có thể duyệt theo nhóm cùng chức năng với danh sách tệp cụ thể. Chỉ thực hiện phần đã duyệt rõ ràng. Thay đổi phạm vi cần trình lại phần phát sinh.

| Mức | Hết hiệu lực |
| --- | --- |
| T1 · Một lần | Khi hoàn tất thao tác đã duyệt. |
| T2 · Nhóm | Khi kết thúc nhóm công việc đã duyệt. |
| T3 · Nhiệm vụ | Khi nhiệm vụ kết thúc. |
| T4 · Phiên | Khi phiên kết thúc. |
| T5 · Thường trực | Khi bị sửa hoặc thu hồi. Chỉ áp dụng quyền được ghi nhận cho đúng dự án. |

T1–T4 hết hiệu lực khi đổi máy hoặc mở phiên mới. Áp dụng mốc kết thúc sớm nhất. Chỉ READ thông thường trong dự án là mặc định T5. Không kế thừa quyền từ dự án khác. Khi thu hồi, dừng phần liên quan tại điểm an toàn gần nhất, báo trạng thái từng tệp và không tự hoàn tác.

## Git, build và thiết bị

- Đọc trạng thái, lịch sử và diff cục bộ theo R. Trình riêng từng commit kèm tệp và thông điệp trước khi stage. Giữ nguyên phần người dùng đã stage.
- Duyệt riêng khi thay đổi nhánh, fetch, pull, push, ghi trên GitHub hoặc sửa lịch sử. Với thao tác có thể mất dữ liệu, trình lệnh, rủi ro và cách phục hồi.
- Build và test cần xét R đầu vào, A/U đầu ra và log, D nếu dọn dữ liệu. Chỉ lặp trong nhóm đã duyệt. Xin duyệt riêng khi cài công cụ, đổi SDK, cấu hình IDE hoặc môi trường.
- Duyệt riêng trước khi dò USB/COM, mở kết nối, reset, vào bootloader, nạp firmware hoặc ghi bộ nhớ. Xác định thiết bị đích và vùng tác động.

## Lệnh quyền

Nhận tiếng Việt tương đương hoặc tiền tố `Permission` với `Status`, `Review`, `History` để tra quyền theo bằng chứng hiện có, `Grant`, `Approve`, `Reject` để quyết định, `Revoke`, `Revoke All` để thu hồi. `Lock` giới hạn ở đọc được phép. `Unlock` cho phép nhận cấp quyền mới, không phục hồi quyền đã thu hồi.

## Hybrid ID

| Code | Key | Policy |
| --- | --- | --- |
| [RUL-004](RULES.yaml) | permissions.approve_operations | EXTEND_ONLY |
| [RUL-005](RULES.yaml) | permissions.governance_per_file | LOCKED |
| [RUL-006](RULES.yaml) | permissions.code_by_function | LOCKED |
| [RUL-007](RULES.yaml) | permissions.separate_git_approval | LOCKED |

## Lifecycle

| Code | Key | Policy |
| --- | --- | --- |
| [RUL-025](RULES.yaml) | permissions.approval_values | EXTEND_ONLY |
| [RUL-026](RULES.yaml) | permissions.require_valid_approval | LOCKED |

Đánh giá từng phê duyệt theo đúng đề xuất, đối tượng, Device, thao tác, tài nguyên, phiên bản và thời hạn. Xét hiệu lực lúc thực hiện khi rà lịch sử. Quyền đã hết hạn hoặc thu hồi không dùng cho thao tác mới. Duyệt thiết kế không thay quyền triển khai, Git, build hay thiết bị. Hồ sơ trống, giá trị mở rộng hoặc nhãn NOT_REQUIRED tự khai không cấp quyền. Cần đối chiếu chính sách gốc và sự chấp thuận của người có thẩm quyền.

## Hybrid Approval

| Code | Key | Policy |
| --- | --- | --- |
| [RUL-028](RULES.yaml) | permissions.bind_proposal | LOCKED |
| [RUL-029](RULES.yaml) | permissions.require_live_evidence | LOCKED |

Một câu duyệt có thể chọn nhiều mục cụ thể của cùng đề xuất. Giữ từng tệp quản trị, nhóm chức năng và Git riêng. Khớp nội dung, revision, Device, Session, thao tác và đường dẫn. Không dùng digest, CLI, Profile hoặc YAML làm bằng chứng độc lập. Đổi phạm vi, thu hồi hay thiếu căn cứ thì dừng phần liên quan.
