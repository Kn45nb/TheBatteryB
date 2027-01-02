---
id: CTX-TPL-P58-MIGRATION-001
title: "P5.8 · Kế hoạch chuyển đổi từ Core 0.8.0"
version: "1.4.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T20:44:38+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# P5.8 · Kế hoạch chuyển đổi từ Core 0.8.0

**Phạm vi đã duyệt ở P5.7 chỉ gồm thiết kế.** Bắt đầu từ Core 0.8.0, Project schema 0.5.0, Rule Policy schema 0.4.0, dữ liệu Code 0.6.0 và Lifecycle/Q&A 0.7.0. Đây là mốc trước chuyển đổi. Đọc [tám phát hiện](../verification/STD_Q30_REVIEW.md) và [tiêu chí P5.9](P5_9_ACCEPTANCE.md).

## Trạng thái P5.8.1

[STD-Q33](../decisions/ADR-0029.md) đã triển khai đọc 0.5.0, 0.9.0 và chuyển riêng Template gốc theo 567. [Kết quả](../verification/P5_8_1_RESULTS.md) xác nhận giữ dữ liệu cũ và giới hạn quyền. Đã bổ sung [Hybrid Approval](APPROVAL_MIGRATION.md) tại P5.8.2. Đã triển khai [Hybrid SSOT](HYBRID_SSOT.md) tại P5.8.3. Đã triển khai [Adaptive Context](ADAPTIVE_CONTEXT.md) tại P5.8.4. Các mục 5–8 chờ duyệt. Với Project khác, chạy `core.cmd profiles --plan-migration` trước khi đề xuất ghi. Không tự đổi phiên bản khi mở Project.

## 1. Chọn đường chuyển đổi

| Đầu vào | Cách xử lý | Điều kiện dừng |
| --- | --- | --- |
| Project hiện hữu | Đọc theo schema đã ghi, giữ UID, Code, phân công và quyền cũ | Gặp schema không hỗ trợ hoặc liên kết lỗi |
| Project mới | Đề xuất STANDARD + ASSISTED + BASIC, khởi tạo danh tính mới ở P8 | Phát hiện quyền hoặc lịch sử thừa kế nhầm |
| Nâng bản Core thủ công | So sánh VERSION, CHANGELOG, UID Rule và override trước khi đổi | Quy tắc mới xung đột hoặc làm tăng quyền ngầm |
| Thiếu Git hoặc mất mạng | Giữ chức năng offline, báo trạng thái chưa xác minh | Không cho thao tác phụ thuộc bằng chứng remote |

Mỗi dự án con tự chọn thời điểm nâng cấp. Không chạy chuyển đổi chỉ vì mở phiên. Không sử dụng tên máy thay cho UID. Mốc chuẩn của P5.7 là 84 UID, 21 Record, 21 Code Event, 27 Rule, Project 32 câu và Checkpoint 30. Khi dự án phát sinh dữ liệu mới, lập lại danh sách đầu vào trước khi so sánh.

## 2. Tám nhóm công việc cần trình duyệt

| Mục | Nguồn và đích dự kiến | Cách bảo toàn |
| --- | --- | --- |
| P5.8.1 | [PROJECT.yaml](../PROJECT.yaml), [schema](../../.core/schemas/PROJECT.schema.json) và danh mục Profile trong .core/profiles/ | Hỗ trợ đọc bản cũ. Chỉ ghi phiên bản mới sau duyệt. Kiểm tra 3 × 3 × 2 tổ hợp |
| P5.8.2 | [Quyền](../../.core/rules/permissions/GUIDE.md), approvals.py, lifecycle.py, AGENTS và governance | So khớp đề xuất, Device, tài nguyên, thao tác, revision và thời hạn. Tách duyệt thiết kế khỏi thực thi |
| P5.8.3 | Metadata tài liệu và .core/scripts/reports/ | Phân loại từng tài liệu. Giữ ID, nội dung thủ công và liên kết. Báo sửa tay trước khi sinh lại |
| P5.8.4 | INDEX, Extended Core và .core/scripts/context/ | L0–L4 kèm nguồn, trạng thái và giới hạn. Khi Resolver lỗi vẫn đọc tài liệu bắt buộc thủ công |
| P5.8.5 | .core/scripts/operations/ và templates | Tạo hồ sơ theo nghiệp vụ thực. Không tạo Task cho từng tin nhắn hoặc ghi quyền hồi tố |
| P5.8.6 | .core/scripts/transaction/ và .local/transactions/ | Định danh yêu cầu, nhật ký, kiểm tra đồng thời, phục hồi có đối chiếu. Loại nội dung tạm khỏi Git |
| P5.8.7 | Lớp đọc Git và ánh xạ Branch | Không đổi ref theo tên suy đoán. Bảo toàn checkout và phân biệt G0–G4 |
| P5.8.8 | core.cmd, CLI, tài liệu và bộ test | Giữ các lệnh cũ, mã thoát rõ ràng, chạy offline. Chỉ công bố chức năng đã thử |

Đường dẫn mới là dự kiến. Xác định tệp, quyền và tác động cụ thể khi trình từng nhóm. Chưa tạo .local, index, cache, journal hoặc nhánh điều phối.

## 3. Chính sách cần đối chiếu

| Rule | Hướng xử lý tại Core gốc |
| --- | --- |
| 001–003, 008–010 | Giữ đường dẫn thực, quyền ngoài checkout, bảo mật và giới hạn kế thừa |
| 004–007 | Mở rộng phân loại thao tác. Rà 005 về duyệt từng tệp, 006 về nhóm chức năng, 007 về quyền Git riêng. Tiếp tục áp dụng bản hiện hành cho đến khi chốt bản thay thế |
| 011–014 | Giữ chu kỳ, phạm vi Q&A, thiết kế trước triển khai và một cấp Subtask |
| 015–017 | Giữ quy ước code, kiểm tra phụ thuộc và kiểm chứng |
| 018–021 | Bảo toàn ID, tên, metadata và kiểm tra liên kết. Thêm chế độ tài liệu mà không làm mất nội dung |
| 022–024 | Giữ tập trạng thái hiện hữu. Kiểm tra dữ liệu mở rộng theo Policy |
| 025–027 | Rà ủy quyền, hiệu lực, bằng chứng đúng revision và tiêu chí đóng theo rủi ro |

Mọi thay đổi LOCKED phải được duyệt tại nguồn sở hữu. Không đổi UID của Rule hiện có. Chưa cấp trước Code cho Rule mới. Tách tên trường Profile và mức quyền. Chốt cách xử lý kiểm thử lại cùng revision trước khi thay điều kiện đóng. Cần quyết định cách xác thực nguồn phê duyệt khi môi trường không cung cấp bằng chứng độc lập.

## 4. Trình tự và phục hồi

1. Chụp danh sách tệp, SHA-256, HEAD khi có Git, thay đổi local, phiên bản và các liên kết UID. Đối chiếu quyền đọc, ghi và nơi lưu bản phục hồi.
2. Lập bảng trước/sau trên bản sao cô lập. Liệt kê dữ liệu giữ nguyên, thêm, chuyển đổi, thao tác không hỗ trợ và quyền có thể thay đổi. Trình User trước khi áp dụng.
3. Kiểm tra schema, lịch sử, quyền và các vùng HYBRID. Chuẩn bị dữ liệu mới riêng, đọc lại đích ngay trước ghi. Gặp thay đổi đồng thời thì bảo toàn bản mới của User.
4. Ghi theo từng nghiệp vụ và lưu tiến độ phục hồi. Chạy lại cùng yêu cầu không cấp thêm UID. Không dùng reset hoặc xóa Working Tree làm phương án khôi phục.
5. Đọc lại toàn bộ nguồn, so sánh theo UID, kiểm tra mức quyền trước/sau, chạy [P5.9](P5_9_ACCEPTANCE.md). Chỉ hoàn tất khi các sai khác đều có căn cứ. Nếu phải phục hồi, so sánh từng tệp với bản đã ghi và bản gốc trước khi khôi phục phần được phép.

P6 xử lý Claim/Release, P7 đóng gói Pico offline, P8 khởi tạo dự án con và P9 thử bản clone mới. Không gộp các quyền này vào P5.8.
