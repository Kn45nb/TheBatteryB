---
id: CTX-CORE-CHANGELOG-001
title: "Lịch sử Core"
version: "1.12.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T20:44:38+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Lịch sử Core

## Đang phát triển cho 0.9.0 · P5.8.4

Thêm [Adaptive Context](../.context/architecture/ADAPTIVE_CONTEXT.md) và RUL-033–035. CLI context cần Git trong PATH. Giữ Extended Core để đọc thủ công.

## Đang phát triển cho 0.9.0 · P5.8.3

Thêm RUL-031–032 và [báo cáo SSOT](../.context/architecture/HYBRID_SSOT.md). Tài liệu cũ mặc định AUTHORED. CLI chỉ đọc, không cần cài thêm gói.

## Đang phát triển cho 0.9.0 · P5.8.2

Thêm RUL-028–030 và [Hybrid Approval](../.context/architecture/HYBRID_APPROVAL.md). Giữ APR 0.7.0 để tra lịch sử. Schema phê duyệt mới 0.10.0. CLI codes --apply từ chối nếu chỉ có digest. Chưa phát hành Core mới.

## Đang phát triển cho 0.9.0 · P5.8.1

Thêm [Profile Engine](profiles/README.md), sáu Profile và danh mục Capability. Đọc Project 0.5.0 hoặc 0.9.0. Mẫu mới chọn STANDARD + ASSISTED, Template gốc chọn ADVANCED + ASSISTED. Giữ nguyên 27 Rule. CLI phân biệt yêu cầu và giới hạn thực tế, xem trước chuyển đổi, chưa tự cấp quyền. VERSION vẫn là 0.8.0. Khi đồng bộ cần lấy đủ mọi tệp P5.8.1 vì bản Core cũ tại 204bb42 chưa hỗ trợ schema Project mới.

## 0.8.0 · Kiểm chứng P5.6

Bổ sung [runner tích hợp](scripts/tests/integration/README.md) và lựa chọn test --all, test --integration theo nhóm. Đã sửa V05.09. MOVE kiểm tra quyền trên đối tượng và Subtask trực thuộc cả khi lập phương án lẫn khi áp dụng. Chặn nếu hiệu lực là APPROVED hoặc PENDING. Bổ sung năm kiểm thử hồi quy. Giữ nguyên schema và 27 Rule. Các thiết kế STD-Q27–Q32 chờ triển khai riêng.

## 0.7.0 · Lifecycle và Q&A

Thêm RUL-022–027, [Lifecycle](scripts/lifecycle.py), [Approval](scripts/approvals.py), [Verification](scripts/verification.py), [Q&A](scripts/qa.py) và [Checkpoint](scripts/checkpoints.py). [Mẫu](templates/records/README.md) và schema mới dùng 0.7.0. Đọc được hồ sơ cơ sở 0.5.0, Code Event 0.6.0 và Rule Policy 0.4.0. Hỗ trợ prefix Q, APR, VER.

Trước khi nâng cấp, đối chiếu UID Rule, các số đã cấp, dữ liệu thiết bị, bằng chứng và mốc riêng từng phạm vi. Không sao chép baseline của Template vào Project khác. Khi chưa đủ bằng chứng giữ lịch sử gốc. Chạy doctor, test, lifecycle --validate, qa --checkpoints và kiểm tra các hồ sơ liên quan. Phục hồi cần giữ bản sao dữ liệu mới và dùng lại gói tương thích đã được duyệt.

## 0.6.0 · Scoped Code

Bổ sung [CLI](scripts/codes.py), [lịch sử](scripts/code_events.py), [phân tích xung đột](scripts/conflicts.py) và [chuyển phạm vi](scripts/moves.py). Giữ schema Records 0.5.0 và Rule Policy 0.4.0. Các sự kiện và phương án dùng 0.6.0.

Khi nâng dự án cũ, đối chiếu lịch sử tích hợp của từng phạm vi, giữ UID và trình tạo BASELINE cho mỗi hồ sơ hiện có. Giữ provisional khi chưa đủ bằng chứng. Không sao chép sự kiện từ dự án khác. Doctor và records kiểm tra chuỗi sự kiện, không tự khởi tạo khi thiếu. Chạy codes --validate, doctor và test trước khi sử dụng. Khi phục hồi bản cũ, bảo toàn dữ liệu và lịch sử riêng.

## 0.5.0 · Hồ sơ công việc

Thêm [sáu mẫu và schema](templates/records/README.md), [Records](scripts/records.py) và [kiểm thử](scripts/tests/test_records.py). Core và schema Records dùng 0.5.0. Rule Policy vẫn dùng schema 0.4.0.

Doctor cần .context/PROJECT.yaml, kiểm tra Platform do Project chọn, UID, các liên kết và hồ sơ Device. Trước khi nâng cấp dự án cũ, trình tạo Project và các hồ sơ thuộc chính dự án đó trên bản sao đã duyệt. Giữ định danh có sẵn. Không sao chép dữ liệu công việc từ Template. Lệnh rules vẫn nhận --platform riêng. Chạy doctor, records --validate và test trước khi áp dụng. Khi cần khôi phục, giữ dữ liệu đã tạo và trình phục hồi cả gói Core tương thích.

## 0.4.0 · Hybrid ID cho Rule Policy

Đổi định dạng từ schema 0.2.0 sang [RULES 0.4.0](schemas/RULES.schema.json) và [RULESET 0.4.0](schemas/RULESET.schema.json). Kết quả effective dùng UID làm khóa. Lệnh rules hỗ trợ --validate, --code, --key, --uid và --scope. Doctor kiểm tra cả Core và Project mặc định. Truyền --platform cho rules để kiểm tra thêm Platform.

### Nâng cấp dự án dùng schema cũ

1. Trên bản sao được duyệt, lưu lại bản Core cũ, các tùy chỉnh, danh sách Platform và giá trị hiệu lực. Cập nhật đồng bộ schema, scripts, VERSION, [RuleSet Core](rules/RULESET.yaml) và sáu cặp RULES/GUIDE. Giữ nguyên UID đã cấp của gói.
2. Với từng target cũ, đối chiếu Key, chủ sở hữu, Policy và giá trị. Khi xác định đúng một nguồn, dùng UID của khai báo đó làm target_uid. Không sinh UID mới cho ghi đè. Nếu thiếu hoặc mơ hồ, dừng phần liên quan và trình đối chiếu. Bộ đọc từ chối target cũ.
3. Quy tắc riêng cần RuleSet của nguồn sở hữu, UID đã kiểm chứng và Code theo phạm vi. Cập nhật schema_version trong từng tệp đã chuyển đổi. Đối chiếu mọi công cụ đọc effective.
4. Chạy doctor, test và rules --validate với các Platform của dự án. So sánh giá trị hiệu lực, quyền, UID và số lượng trước khi áp dụng. Khi cần khôi phục, trình lại cả gói cũ và tùy chỉnh tương ứng. Không tự nâng dự án con.

## 0.3.0 · Runtime Windows x64 và Identity

Đóng gói [CPython 3.14.11](runtime/README.md), thêm [launcher](../core.cmd), [doctor](scripts/doctor.py), [identity](scripts/identity.py) và [kiểm thử UUIDv7](scripts/tests/test_identity.py). Khi nâng cấp, đưa cả core.cmd tại gốc vào phạm vi duyệt. Chạy `core.cmd doctor` và `core.cmd test` trên bản sao đã xác minh trước khi áp dụng.

Giữ schema Rule Policy 0.2.0 và Code tạm. Phiên bản Core được kiểm tra riêng. Chưa có cơ chế tự ghi UID. Các lệnh gọi Python hệ thống bên dưới mô tả phiên bản cũ.

## 0.2.0 · Rule Policy

Sáu nhóm bên dưới có thêm RULES.yaml cạnh GUIDE.md. [Schema](schemas/RULES.schema.json) và [công cụ](scripts/rules.py) kiểm tra năm Policy, nguồn giá trị và xung đột giữa các cấp. Dùng Python 3.13 với thư viện chuẩn, tệp YAML 1.2 viết theo cú pháp JSON. Code dùng tạm trong gói này đến khi chuyển sang UID đã kiểm chứng. Gói không tự đồng bộ hay cấp quyền.

Sau khi cập nhật, chạy `python -B .core/scripts/tests/test_rules.py` rồi `python -B .core/scripts/rules.py` với từng `--platform` đang dùng trong cùng lệnh. Đối chiếu kết quả với tùy chỉnh Project trước khi tiếp tục.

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
