---
id: CTX-TPL-Q30-REVIEW-001
title: "Checkpoint Project 30 · Rà soát kiến trúc"
version: "1.0.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T06:52:11+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Checkpoint Project 30 · Rà soát kiến trúc

Kn45nb đã xác nhận kết quả rà soát STD-Q30 và bổ sung P5.7–P5.9 trước khi tiếp tục STD-Q31. Tài liệu này ghi lại mốc đã rà theo quyền 482–535. Mốc 30 gồm baseline 24 và Q-025 đến Q-030. Q-031, Q-032 thuộc chu kỳ sau. Không điều chỉnh lại baseline hoặc chu kỳ 10 câu.

## Phạm vi đã đối chiếu

[STD-Q27](../decisions/ADR-0023.md) tách mức quản lý. [STD-Q28](../decisions/ADR-0024.md) tách quyền tự chủ. [STD-Q29](../decisions/ADR-0025.md) xác định nguồn chính. [STD-Q30](../decisions/ADR-0026.md) giới hạn dữ liệu nạp theo phạm vi. So với [quy trình cũ](../INDEX.md#extended-core), khảo sát tại 6fca9cb ghi nhận 15 tệp khởi động có 74.044 byte, trong đó PROGRESS.md chiếm 18.644 byte. Đây là kích thước tệp trên máy, chưa đo token.

## Tám phát hiện

| # | Mức | Bằng chứng và ảnh hưởng | Xử lý cần kiểm tra |
| --- | --- | --- | --- |
| 1 | Cao | [Schema Project](../../.core/schemas/PROJECT.schema.json) từ chối trường mới | Đọc bản cũ, chuyển đổi có duyệt, không tự tăng quyền |
| 2 | Cao | [RUL-005](../../.core/rules/permissions/RULES.yaml) khóa duyệt từng tệp | Giữ hiệu lực đến khi Core gốc và tài liệu cùng được nâng |
| 3 | Cao | [blockers](../../.core/scripts/lifecycle.py) yêu cầu Approval và Verification khi đóng | Xác định điều kiện theo loại việc và rủi ro cho ESSENTIAL |
| 4 | Cao | Extended Core yêu cầu đọc đủ nguồn trong khi L0–L4 nạp chọn lọc | Chứng minh không bỏ nguồn bắt buộc, thử cả khi Resolver lỗi |
| 5 | Cao | Kết quả FAILED cùng revision có thể chặn PASSED | Giữ bằng chứng cũ, gắn kết quả với phiên bản thật, định nghĩa thử lại cùng revision |
| 6 | Cao | Các quyết định trong hội thoại chưa có hồ sơ Approval tương ứng | Xác định căn cứ và giới hạn ghi nhận, không hồi tố quyền |
| 7 | Trung bình | [read_records](../../.core/scripts/records.py) quét toàn bộ kho | Đo chi phí truy vấn, dùng index có thể tái tạo, giữ kiểm tra đầy đủ |
| 8 | Thấp | DELEGATED dùng cho Profile và thao tác | Phân biệt trường, xem xét tên SCOPE_APPROVED trước khi đổi |

## Kết luận

Giữ UUIDv7, Scoped Code, một cấp Subtask, quy trình offline và các bằng chứng cũ. Tách thiết kế P5.7, triển khai P5.8 và nghiệm thu P5.9. Mốc rà soát hoàn thành không có nghĩa tám vấn đề đã được triển khai. Xem [kế hoạch](../architecture/P5_8_MIGRATION.md) và [kiểm chứng](../architecture/P5_9_ACCEPTANCE.md).
