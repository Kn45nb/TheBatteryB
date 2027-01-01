---
id: CTX-TPL-OVERVIEW-001
title: "Template · Cấu trúc và quy trình vận hành"
version: "1.0.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T00:30:32+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Template · Cấu trúc và quy trình vận hành

## 1. Mục tiêu

Template dùng để khởi tạo nhiều dự án phần mềm độc lập. Việc phát triển mẫu gốc và sử dụng mẫu để tạo dự án mới có vòng đời riêng. Pico (W) là Platform tùy chọn đầu tiên. Xem [phạm vi](../PROJECT.md).

## 2. Ba lớp

```mermaid
flowchart LR
  C["Core · quy tắc chung"] --> P["Platform · đặc thù kỹ thuật"]
  P --> J["Project · lựa chọn và dữ liệu riêng"]
  J --> E["Quy tắc hiệu lực theo Policy"]
```

Core có phiên bản riêng. Platform và Project dùng target_uid để tùy chỉnh trong phạm vi cho phép. Chỉ sửa Core khi phát triển bản dùng chung.

## 3. Bản đồ repo

| Vị trí | Đọc hoặc sửa khi nào |
| --- | --- |
| [AGENTS.md](../../AGENTS.md) và [INDEX](../INDEX.md) | Mở phiên, xác định thứ tự đọc, quyền và cách làm việc |
| [README](../../README.md), [core.cmd](../../core.cmd) | Hướng dẫn người dùng và điểm chạy CLI |
| [.core](../../.core/) | VERSION, CHANGELOG, rules, schemas, templates, runtime, scripts và tests |
| [.platform](../../.platform/) và [Manifest](../../PLATFORM_MANIFEST.md) | Kiểm kê SDK, công cụ, phụ thuộc và tệp liên quan Pico ở gốc |
| [PROJECT.yaml](../PROJECT.yaml) và thư mục tùy chọn `.context/overrides/` | Danh tính, Platform và tùy chỉnh của Project |
| [records](../records/), [devices](../devices/), [events](../events/), [qa](../qa/) | Hồ sơ, máy, lịch sử thay đổi và mốc rà Context |
| [governance](../governance/), [decisions](../decisions/), [management](../management/) | Phân quyền, lý do quyết định, tiến độ và việc còn lại |
| [verification](../verification/), [HANDOFF](../HANDOFF.md) | Kiểm chứng và điểm tiếp tục |

YAML lưu dữ liệu có schema. Core hiện đọc tập con tương thích JSON. Markdown hướng dẫn và mô tả bằng chứng. Không tự sửa lịch sử để khớp phần diễn giải.

## 4. Rule Policy

27 Rule trong sáu nhóm. LOCKED giữ nguyên. RESTRICT_ONLY chỉ thu hẹp. EXTEND_ONLY chỉ bổ sung. OVERRIDABLE cho thay chuỗi hợp lệ. CONFIGURABLE cho điều chỉnh tham số. Ví dụ trích [RUL-011](../../.core/rules/workflow/RULES.yaml) quy định chu kỳ mặc định.

```json
{"code":"RUL-011","key":"workflow.qa_interval","policy":"CONFIGURABLE","value":10}
```

Đoạn trên chỉ minh họa. Khi ghi phải theo schema đầy đủ. Tra [quy tắc hợp nhất](../../README.md#kiểm-tra-rule-policy) trước khi phối hợp nhiều Platform.

## 5. Định danh

UUIDv7 cố định được sinh qua công cụ của Core. Code ngắn chỉ duy nhất trong phạm vi tương ứng. Dựng đường dẫn từ quan hệ UID. Không lấy Code làm khóa liên kết. Đổi tên nhánh trong metadata không đổi Git. Số đã dùng được giữ trong lịch sử.

## 6. Hồ sơ mẫu

```text
PRJ-001
└─ BR-001 (main)
   └─ TSK-001
      ├─ SUB-001 / SES-001  P5.3
      ├─ SUB-002 / SES-001  P5.5
      └─ SUB-003 / SES-001  P5.6
         └─ VER-001         kiểm chứng của SUB-003
DEV-001                     máy độc lập
```

Mỗi Branch theo một vấn đề. Task có thể chứa Session trực tiếp hoặc qua một cấp Subtask. VER-001 thuộc Subtask. Cùng tên SES-001 được phép ở ba cha khác nhau. Dùng đường dẫn đầy đủ hoặc UID khi tra cứu.

## 7. Device và tài nguyên

Một Device có thể tham gia nhiều Task. Mặc định EXCLUSIVE cho một máy. COLLABORATIVE khi cần nhiều máy. Kiểm tra vùng owned, shared, reference và excluded trước khi ghi. Máy chưa phân công cần được giao việc. Phạm vi tài nguyên không tự cấp quyền thao tác.

## 8. Bắt đầu phiên

Kiểm tra repo, nhánh, HEAD, thay đổi local, [bàn giao](../HANDOFF.md) và Device. Đọc Extended Core, xác định Task và tài nguyên, thống nhất kết quả mong đợi. Mỗi phiên mới có UID riêng. Trình từng tệp quản trị và nhóm mã trước khi ghi. Đọc lại tệp để phát hiện thay đổi đồng thời.

## 9. Hai máy trên cùng nhánh

Ví dụ giả định máy A sửa bộ đọc cấu hình và máy B viết kiểm thử. Dùng hai Task riêng trên cùng Branch hoặc hai Subtask của một Task phối hợp. Mỗi máy mở Session riêng. Thống nhất người sửa tệp shared trước khi bắt đầu. Trong BASIC, đối chiếu Git và bàn giao thủ công. Chỉ có DEV-001 trong mẫu hiện tại. Claim/Release cho COORDINATED thuộc P6.

## 10. Offline và chuyển phạm vi

Nếu hai máy cùng cấp TSK-002 với hai UID, giữ cả hai. Khi cả hai provisional, đề xuất giữ Code cho UID nhỏ hơn. Confirmed được ưu tiên. Hai confirmed cần quyết định thủ công. Cùng UID nhưng khác nội dung cần đối chiếu thay đổi. Kiểm tra đề xuất, lịch sử và quyền trước khi áp dụng. Đọc lại cây và kiểm tra liên kết. Khi MOVE phải rà cả quyền của công việc con. Xem [V05.09](../verification/P5_RESULTS.md) trước mọi lần chuyển.

## 11. Bốn thuộc tính độc lập

| Thuộc tính | Câu hỏi |
| --- | --- |
| Status | Công việc đang chạy, bị chặn hay đã đóng? |
| Phase | Đang thiết kế, thực hiện hay kiểm chứng? |
| Approval | Ai cho phép thao tác nào, với máy, tài nguyên, đề xuất, thời hạn và phiên bản nào? |
| Verification | Đã thử gì, trên phiên bản nào, kết quả và bằng chứng ở đâu? |

Chỉ đóng khi đạt tiêu chí, xử lý phụ thuộc, công việc con bắt buộc, xung đột, quyền, bằng chứng và bàn giao. Mở lại cần lý do và revision mới. Kết quả test không tự tạo Approval.

## 12. Q&A

Project, Branch, Task và Subtask đếm riêng. Session trỏ về phạm vi liên quan. Device không có bộ đếm riêng. Sửa câu trả lời không tạo câu mới. Sau đồng bộ từ 9 lên 11 vẫn phải rà mốc 10. Chỉ ghi hoàn thành khi có bằng chứng. Project mẫu có baseline 24, STD-Q25 và STD-Q26, còn 4 câu đến mốc 30.

## 13. Kiểm tra và kết thúc phiên

```powershell
.\core.cmd doctor
.\core.cmd rules --validate --platform raspberry-pi-pico
.\core.cmd records --tree
.\core.cmd codes --conflicts
.\core.cmd lifecycle --status
.\core.cmd approvals --list
.\core.cmd verification --list
.\core.cmd qa --checkpoints
.\core.cmd test
```

Xem [cách chạy tích hợp](../../.core/scripts/tests/integration/README.md) khi cần ghi bản sao. Báo diff, bằng chứng và giới hạn. Trình cập nhật PROGRESS, BACKLOG, HANDOFF và ADR khi cần. Kn45nb kiểm tra, commit và push qua GitHub Desktop. Máy khác chỉ nhận dữ liệu đã đồng bộ.

## 14. Clone và khởi tạo

Clone để tiếp tục cùng dự án thì giữ UID và lịch sử chung, xác nhận Device mới. Để tạo dự án độc lập, tách repo và remote, sinh danh tính mới, chọn Platform, rà toàn bộ Manifest, khởi tạo quyền, Device, bộ đếm, hồ sơ và bàn giao sạch. Giữ UID của Rule dùng chung. Không kế thừa quyền cũ hay sao chép .git thủ công. P8 sẽ chuẩn hóa khởi tạo. Hiện cần rà từng bước.

## 15. Môi trường và nâng cấp

Windows x64 có thể chạy Core qua Python 3.14.11 Embeddable kèm repo. Git hoặc GitHub Desktop phục vụ đồng bộ. Đối chiếu Manifest trước khi build Pico. Mỗi dự án giữ Core riêng. Kn45nb chủ động đưa thay đổi về mẫu gốc. Khi nâng dự án con, đọc [CHANGELOG](../../.core/CHANGELOG.md), đối chiếu schema và override, giữ bản có thể phục hồi, kiểm tra dữ liệu và chạy lại test trước khi chấp nhận.

## 16. Điểm dừng trước P6

Đọc [kết quả P5](../verification/P5_RESULTS.md) và [backlog](../management/BACKLOG.md). Chờ Kn45nb kiểm tra tổng quan. P6 phối hợp Git và Claim/Release. P7 đóng gói Pico offline. P8 khởi tạo dự án con. P9 thử clone sạch và kiểm tra phụ thuộc. P10 để sau.
