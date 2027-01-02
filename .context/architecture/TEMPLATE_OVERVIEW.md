---
id: CTX-TPL-OVERVIEW-001
title: "Template · Cấu trúc và quy trình vận hành"
version: "1.3.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T08:14:00+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Template · Cấu trúc và quy trình vận hành

**Core 0.8.0 · P5.8.2.** Mục 1–15 là hướng dẫn sử dụng và giới hạn hiện tại. Mục 16–20 tổng hợp thiết kế đã chốt. Mọi thao tác ghi vẫn tuân theo [quyền hiện hành](../governance/PERMISSIONS.md).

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

30 Rule trong sáu nhóm. LOCKED giữ nguyên. RESTRICT_ONLY chỉ thu hẹp. EXTEND_ONLY chỉ bổ sung. OVERRIDABLE cho thay chuỗi hợp lệ. CONFIGURABLE cho điều chỉnh tham số. Ví dụ trích [RUL-011](../../.core/rules/workflow/RULES.yaml) quy định chu kỳ mặc định.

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
      ├─ SUB-003            P5.6 · ACTIVE / CLOSURE
      │  ├─ SES-001         kiểm chứng ban đầu
      │  ├─ SES-002         xác minh sau sửa
      │  ├─ VER-001         FAILED · trước sửa
      │  └─ VER-002         PASSED · 6fca9cb
      ├─ SUB-004            P5.8.1 · ACTIVE / CLOSURE
      │  ├─ SES-001         triển khai Profile
      │  └─ VER-001         PASSED · kiểm tra hai schema
      └─ SUB-005            P5.8.2 · ACTIVE / CLOSURE
         ├─ SES-001         Hybrid Approval
         └─ VER-001         PASSED
DEV-001                     máy độc lập
```

Mỗi Branch theo một vấn đề. Task có thể chứa Session trực tiếp hoặc qua một cấp Subtask. VER-001 thuộc Subtask. Cùng tên SES-001 được phép ở nhiều cha khác nhau. Dùng đường dẫn đầy đủ hoặc UID khi tra cứu.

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

Project, Branch, Task và Subtask đếm riêng. Session trỏ về phạm vi liên quan. Device không có bộ đếm riêng. Sửa câu trả lời không tạo câu mới. Sau đồng bộ từ 9 lên 11 vẫn phải rà mốc 10. Chỉ ghi hoàn thành khi có bằng chứng. Tại P5.8.2, Project có baseline 24 và STD-Q25–Q34. Đã rà mốc 30, còn 6 câu tới 40.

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

## 16. Bản đồ quyết định STD-Q01–Q32

Đọc theo công việc. [Chỉ mục ADR](../decisions/INDEX.md) lưu căn cứ. Mục 17–19 dưới đây mô tả đích thiết kế, chưa thay đổi quyền đang áp dụng.

| Quyết định | Nội dung kiểm soát |
| --- | --- |
| [Q01–Q05](../decisions/ADR-0012.md) | Core dùng chung, Pico là Platform đầu tiên, nâng cấp riêng, kế thừa theo Policy, YAML và Markdown |
| [Q06–Q10](../decisions/ADR-0013.md) | Cây công việc, tài nguyên, BASIC/COORDINATED, bốn thuộc tính vòng đời và Q&A |
| [Q11–Q14](../decisions/ADR-0014.md) | Hybrid ID, UUIDv7, Scoped Code, cấp số và phân xử xung đột |
| [Q15–Q17](../decisions/ADR-0015.md) | Nguồn quản lý, hồ sơ, vòng đời và hợp nhất Rule |
| [Q18–Q20](../decisions/ADR-0016.md) | Device và quyền, Claim/Release, bắt đầu phiên và bàn giao |
| [Q21](../decisions/ADR-0017.md), [Q22](../decisions/ADR-0018.md) | Runtime nhúng và định danh RuleSet |
| [Q23](../decisions/ADR-0019.md), [Q24](../decisions/ADR-0020.md) | Sáu loại hồ sơ nền tảng, lịch sử Code, MOVE và xử lý offline |
| [Q25](../decisions/ADR-0021.md), [Q26](../decisions/ADR-0022.md) | Lifecycle, Q&A, kiểm chứng trong bộ nhớ và trên bản sao |
| [Q27](../decisions/ADR-0023.md), [Q28](../decisions/ADR-0024.md) | Mức quản lý và quyền tự chủ độc lập |
| [Q29](../decisions/ADR-0025.md), [Q30](../decisions/ADR-0026.md) | Nguồn dữ liệu chính và Context theo phạm vi |
| [Q31](../decisions/ADR-0027.md), [Q32](../decisions/ADR-0028.md) | Tự động hóa nghiệp vụ, trách nhiệm và quyền thao tác Git |

## 17. Ba lựa chọn độc lập cho dự án mới

| Trục | Mức | Tác động |
| --- | --- | --- |
| Management | ESSENTIAL · **STANDARD** · ADVANCED | Từ hồ sơ tối thiểu tới quản lý theo Task và kiểm toán chi tiết |
| Autonomy | MANUAL · **ASSISTED** · DELEGATED | Duyệt chi tiết, theo nhóm kèm quản trị được giao, hoặc theo phạm vi Task |
| Sync | **BASIC** · COORDINATED | Bàn giao thủ công hoặc bổ sung Claim đã xác minh trên nguồn chung |

Chữ đậm là mặc định của mẫu mới. Theo [STD-Q33](../decisions/ADR-0029.md), Template gốc đã chọn ADVANCED + ASSISTED + BASIC theo UID. [Profile Engine](PROFILE_SYSTEM.md) đã kiểm tra 18 tổ hợp. Bảng dưới mô tả mục tiêu. Xem `core.cmd profiles --explain` để biết giới hạn thực tế, gồm duyệt từng tệp quản trị.

| Hoạt động | MANUAL | ASSISTED | DELEGATED |
| --- | --- | --- | --- |
| Đọc dữ liệu được phép | Tự động | Tự động | Tự động |
| Sửa mã | Chi tiết | Nhóm chức năng | Task và tài nguyên đã giao |
| Ghi Context, kiểm thử | Trình riêng | Theo nghiệp vụ đã duyệt | Theo quyền được giao |
| Thay kiến trúc, Core hoặc quyền | Duyệt riêng | Duyệt riêng | Duyệt riêng |

Mức quyền thao tác AUTO, DELEGATED, EXPLICIT và LOCKED được xét theo hành động thực tế. Khi không xác minh được quyền, giữ giới hạn cũ và dừng phần phụ thuộc.

## 18. Nguồn chính và cách AI nạp dữ liệu

YAML sở hữu trạng thái, UID, quan hệ và chính sách. Markdown sở hữu kiến thức, mục tiêu, quyết định và phân tích bằng chứng. Git sở hữu lịch sử phiên bản và trạng thái checkout. Dựng lại đường dẫn, hiệu lực Approval và bộ đếm từ nguồn. Không suy ra trạng thái Task từ commit.

| Chế độ đích | Ví dụ | Cách cập nhật |
| --- | --- | --- |
| AUTHORED | AGENTS, PROJECT.md, ADR, GUIDE, MEMORY | Giữ nội dung biên soạn, sửa theo quyền |
| HYBRID | README, INDEX, HANDOFF, PROGRESS, BACKLOG | Chỉ sinh lại vùng đã đánh dấu sau khi kiểm tra sửa tay |
| GENERATED | Báo cáo cây Task, Q&A, Approval | Tạo lại từ nguồn có thể truy vết |

1. L0 nạp nhận diện, bảo mật và giới hạn bắt buộc.
2. L1 nạp mục tiêu, Rule hiệu lực, Device, Git và các vấn đề quan trọng.
3. L2 nạp Task, phiên gần nhất, quyền, tài nguyên và phụ thuộc.
4. L3 nạp ADR, mã, quy ước và Platform liên quan khi phát sinh nhu cầu.
5. L4 tra lịch sử và bằng chứng cũ khi cần đối chiếu.

Mỗi gói cần trỏ về nguồn và revision. Phân biệt VALID, STALE, PARTIAL, CONFLICT, INVALID. Tính cả thay đổi chưa commit và quyền hết hạn. Nếu quá ngân sách, chia lượt đọc và giữ đầy đủ nguồn bắt buộc. Cache và chỉ mục dự kiến nằm trong .local/context/ riêng từng checkout, tái tạo offline. Chưa áp dụng ngân sách token cố định.

## 19. Từ giao việc đến đồng bộ

| Chủ thể | Trách nhiệm |
| --- | --- |
| Kn45nb | Chốt mục tiêu, ngoại lệ, phạm vi quyền và phát hành. Dùng GitHub Desktop làm Git client chính |
| AI | Phân tích ý định, chọn phạm vi, biên soạn, thực hiện phần được phép và rà xung đột ngữ nghĩa |
| Core | Kiểm tra đề xuất và quyền, cấp UID, ghi hồ sơ, kiểm tra quan hệ, phục hồi ghi dở |
| Git và GitHub | Lịch sử tệp, ref, diff, đồng bộ và xung đột khi tích hợp |

Ví dụ OLED và Button cùng sửa giao diện dùng chung. AI nêu rõ tệp chung, Device và giới hạn trước khi xin duyệt. Core rà quyền và dữ liệu hiện tại, chuẩn bị thay đổi, kiểm tra lại trước ghi, xác minh sau ghi và lưu nhật ký phục hồi cục bộ. Gửi lại cùng yêu cầu phải cho cùng kết quả. Cập nhật khi có sự kiện, Checkpoint và bàn giao Session. Nếu phiên dở dang thì đối chiếu thay đổi trước khi phục hồi. User kiểm tra diff trên GitHub Desktop.

STANDALONE không có Git, LOCAL_GIT chỉ có kho cục bộ, REMOTE_GIT có cấu hình remote. Khả năng kết nối và mức đồng bộ phải xác minh riêng. Mặc định ánh xạ Branch 1:1 khi dùng Git. Xóa ref vẫn giữ hồ sơ. Task và commit có thể liên kết nhiều–nhiều.

| Mức Git | Hành động và quyền mục tiêu |
| --- | --- |
| G0 | Đọc trạng thái local trong phạm vi được phép |
| G1 | Đối chiếu remote theo quyền truy cập |
| G2 | Fetch cập nhật ref, stage, commit, chuyển nhánh cần duyệt riêng |
| G3 | Push, pull, merge, rebase cần duyệt riêng |
| G4 | Thao tác có nguy cơ mất dữ liệu mặc định khóa, cần mở khóa và duyệt cụ thể |

## 20. Điểm dừng P5.8.2

Đọc [kết quả P5.6](../verification/P5_RESULTS.md), [Checkpoint 30](../verification/STD_Q30_REVIEW.md), [chuyển đổi P5.8](P5_8_MIGRATION.md) và [nghiệm thu P5.9](P5_9_ACCEPTANCE.md). Xem [kết quả P5.8.1](../verification/P5_8_1_RESULTS.md). Xem [Hybrid Approval](HYBRID_APPROVAL.md) và [kết quả P5.8.2](../verification/P5_8_2_RESULTS.md). P6 quản lý Claim, P7 đóng gói môi trường Pico, P8 khởi tạo dự án độc lập, P9 thử bản clone mới. P10 để sau.
