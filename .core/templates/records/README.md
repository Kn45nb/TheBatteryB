---
id: CTX-CORE-RECORDS-001
title: "Mẫu hồ sơ công việc"
version: "1.4.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T08:04:09+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Mẫu hồ sơ công việc

## Project và Profile

[PROJECT.yaml](PROJECT.yaml) dùng schema 0.9.0 với hai UID dùng chung cho STANDARD và ASSISTED, sync_mode BASIC. Khi tạo dự án mới, cấp UID riêng cho Project và giữ nguyên UID Profile thuộc Core. Thay đổi lựa chọn bằng UID đúng loại sau khi được duyệt. Core vẫn đọc Project 0.5.0. Xem [hướng dẫn](../../profiles/README.md).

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

## Lịch sử Code từ Core 0.6.0

[Mẫu sự kiện](CODE_EVENT.yaml) theo [schema](../../schemas/CODE_EVENT.schema.json). Dùng một tệp `.context/events/codes/<uid>.yaml` cho mỗi sự kiện. Chỉ ghi sau khi duyệt. Giữ created_at có múi giờ, device_uid, approved_by, reason và trạng thái công bố published. Không dùng tệp mẫu làm bằng chứng duyệt.

| Sự kiện | Khi sử dụng |
| --- | --- |
| BASELINE | Khởi tạo lịch sử cho hồ sơ đã đối chiếu |
| ALLOCATE | Cấp mới offline, bắt đầu provisional |
| CONFIRM | Xác nhận Code hiện tại sau đối chiếu |
| RENUMBER | Cùng phạm vi, số mới provisional. Ghi retained_uid khi giải quyết trùng mã |
| MOVE | Đổi UID cha, ghi cả hai phạm vi và Code. Tại đích bắt đầu provisional |
| RETIRE | Kết thúc chuỗi, giữ hồ sơ và số đã dùng |

Hai loại đầu mở chuỗi với previous_uid, old_scope_uid và old_code là chuỗi rỗng. Mỗi sự kiện sau tham chiếu UID ngay trước của cùng đối tượng. Nếu ghi dở dang, đối chiếu hồ sơ với sự kiện, giữ cả hai phiên bản và trình phương án khôi phục. Không tự xóa sự kiện hoặc hạ số cấp tiếp theo.

[Mẫu phương án](CODE_PLAN.yaml) theo [schema](../../schemas/CODE_PLAN.schema.json) mô tả một thay đổi. Dấu kiểm snapshot bao gồm các hồ sơ và sự kiện đã nạp. Khi nguồn thay đổi, lập và duyệt lại. Dữ liệu mẫu không có quyền thực thi. Các lệnh codes chỉ áp dụng trực tiếp CONFIRM, RENUMBER và MOVE. Tạo hồ sơ mới kèm ALLOCATE, khởi tạo BASELINE hoặc RETIRE cần duyệt tệp riêng.

## Lifecycle và Q&A từ Core 0.7.0

| Mẫu | Đích và quy tắc |
| --- | --- |
| [LIFECYCLE](LIFECYCLE.yaml) | Khối lifecycle trong Branch, Task hoặc Subtask. Mỗi Task và Subtask có khối này cần chuỗi sự kiện bắt đầu bằng INIT |
| [APPROVAL](APPROVAL.yaml) | records/approvals, Code APR theo đối tượng. Cần bằng chứng, thời hạn và thời điểm thực hiện khi xét đóng |
| [VERIFICATION](VERIFICATION.yaml) | records/verifications, Code VER theo Task hoặc Subtask. Ghi riêng STATIC, UNIT, BUILD, INTEGRATION hoặc HARDWARE |
| [QUESTION](QUESTION.yaml) | records/questions, Code Q theo UID phạm vi. Trạng thái OPEN, CONCLUDED, REVIEW hoặc MERGED |
| [QA_BASELINE](QA_BASELINE.yaml) | qa/baselines, mỗi phạm vi tối đa một mốc chuyển tiếp kèm nguồn. count tách biệt last_number |
| [CHECKPOINT](CHECKPOINT.yaml) | qa/checkpoints, một hồ sơ cho mỗi phạm vi và mốc. COMPLETED cần bằng chứng |
| [LIFECYCLE_EVENT](LIFECYCLE_EVENT.yaml) | events/lifecycle, nối previous_uid theo từng công việc, ghi INIT, UPDATE, REOPEN hoặc CANCEL |
| [QA_EVENT](QA_EVENT.yaml) | events/qa, nối previous_uid theo từng câu hỏi, ghi OPEN, CONCLUDE, REVISE, REVIEW hoặc MERGE |

Các thư mục tính từ .context. Đặt tên tệp theo UID. Dùng placeholder làm hướng dẫn, thay bằng dữ liệu đã duyệt. Giữ nguyên UID cũ, không tạo lại quyền từ mẫu. Hồ sơ Q, APR, VER cần sự kiện Code tương ứng. Câu hỏi chưa kết luận, đang đối chiếu hoặc đã gộp không tăng tổng. Phiên mới tham chiếu phạm vi công việc qua qa_scope_uid. Question có thể thuộc cấp cha đã xác định.

Khi tạo Lifecycle, liên kết các hồ sơ Approval, Verification và Subtask bắt buộc bằng UID. Khi mở lại, ghi lý do, phiên bản mới và các UID kết quả cũ bị ảnh hưởng. Chỉ đánh dấu COMPLETED sau khi đối chiếu tiêu chí, hồ sơ đúng phiên bản, phụ thuộc, xung đột và bàn giao. Tệp lịch sử P5.3 có thể chưa có Lifecycle. Không tự suy ra trạng thái còn thiếu.

## Kiểm chứng

Từ gốc checkout, dùng `core.cmd records --validate`, sau đó `core.cmd records --tree`. Chỉ tạo thư mục khi có hồ sơ. [Records](../../scripts/records.py) đọc các tệp hiện có và không tự sửa lỗi. Trùng Code trong cùng phạm vi sẽ chặn lần nạp. Với Code trùng ở nhiều phạm vi, dùng đường dẫn Code đầy đủ hoặc UID.

## Hybrid Approval

Schema 0.10.0 dùng PROPOSAL trong `.context/proposals/`, APPROVAL trong `.context/records/approvals/`, APPROVAL_EVENT trong `.context/events/approvals/` và HISTORICAL_ACCEPTANCE trong `.context/verification/historical/`. Tên tệp là UID.yaml. Chỉ APPROVAL dùng Code APR và Code Event. Mẫu chứa placeholder, không cấp quyền. Bản 0.7.0 giữ schema riêng để đọc lịch sử.
