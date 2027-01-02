---
id: CTX-TPL-APPROVAL-MIGRATION
title: "Chuyển đổi Approval"
version: "1.0.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T08:12:45+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Chuyển đổi Approval

Giữ nguyên APR 0.7.0 và lịch sử Code. Không tự chuyển thành quyền mới. Schema 0.10.0 tách [bốn mẫu](../../.core/templates/records/README.md). Proposal và sự kiện dùng UID. APR giữ Scoped Code, Code Event và liên kết Lifecycle.

Khi nâng cấp, kiểm tra records, approvals và codes bằng --validate. Đối chiếu từng UID, revision và lịch sử. Thiếu sự kiện thì kiểm tra nguồn gốc và trình phần phục hồi, không tự tạo bằng chứng. Mở phiên khác phải xin quyền mới.

HISTORICAL_ACCEPTANCE chỉ lưu xác nhận riêng cho kết quả cũ đúng revision và Verification. Không thay APR, cấp quyền hay tự đóng công việc. Xem [rà soát](../verification/HISTORICAL_APPROVAL_REVIEW.md).
