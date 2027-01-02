---
id: CTX-TPL-P582-RESULTS
title: "P5.8.2 · Kiểm chứng Hybrid Approval"
version: "1.0.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T08:14:00+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# P5.8.2 · Kiểm chứng Hybrid Approval

Đầu vào main e25cba0. Kn45nb duyệt 593–678. [Quyết định](../decisions/ADR-0030.md) và [SUB-005](../records/subtasks/01a2d3f5-f2a3-7287-aa05-a135df038723.yaml).

- Python đóng gói, PATH chỉ có System32. `core.cmd test --all` đạt 150/150 hồi quy, 46/46 V04–V07 và 4/4 ApprovalFlow. Mô phỏng trên một máy. Đã sửa dữ liệu thử thiếu UID và bước nạp schema trước khi chạy lại.
- Đã kiểm tra duyệt một phần, sai phiên, hết hạn, thu hồi, thay đổi đề xuất và thiếu sự kiện. Nguồn khớp bản sao SHA-256. Báo cáo tích hợp trước khi ghi hồ sơ có SHA-256 `6c26ba1572fe7cdec43dd2a64a2c9451f39bb21faf2e918e345784a2370658f3`.
- Giữ 100 UID, thêm 3 Rule và 10 UID nghiệp vụ. Project 34 câu, 29 Record, 29 Code Event. [VER-001](../records/verifications/01a2d3f5-f2a3-7287-aa05-a13c878e5826.yaml) PASSED. Chưa có Approval chính thức để đóng. Không tạo quyền hồi tố.

Giới hạn kiểm tra nằm ở [Hybrid Approval](../architecture/HYBRID_APPROVAL.md). Chưa xác minh danh tính độc lập, đồng bộ Git thật hay thử bo.
