---
id: CTX-TBB-PERMISSIONS-001
title: "Quyền thao tác trong Template_Project_Kn45nb"
version: "2.0.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T21:24:12+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Quyền thao tác trong Template_Project_Kn45nb

Đọc đầy đủ [Core · Quyền và phê duyệt](../../.core/rules/permissions/GUIDE.md) cùng tệp này trước khi áp dụng. Giữ các giới hạn riêng của Project. Nếu thiếu nguồn hoặc có xung đột, dừng phần phụ thuộc và báo để đối chiếu.

## Quyền cơ bản

Áp dụng [Quyền cơ bản](../../.core/rules/permissions/GUIDE.md#quyền-cơ-bản).

## Trình duyệt và thời hạn

Áp dụng [Trình duyệt và thời hạn](../../.core/rules/permissions/GUIDE.md#trình-duyệt-và-thời-hạn) cho mọi Device. Không kế thừa quyền từ RBP_PicoW.

## Git, build và thiết bị

Áp dụng [Git, build và thiết bị](../../.core/rules/permissions/GUIDE.md#git-build-và-thiết-bị).

## Lệnh quyền

Tra [Lệnh quyền](../../.core/rules/permissions/GUIDE.md#lệnh-quyền).

## Phạm vi theo dự án

Mọi Device của Template_Project_Kn45nb áp dụng cùng chính sách. Tên máy chỉ phục vụ truy vết. Khi đổi nhánh, so lại từng đích và trình lại phần thay đổi phạm vi. Dự án con xác định quyền riêng, kể cả quyền thường trực.

## Lịch sử phê duyệt

Các đợt 001–020, 021–029 và 031–042 chỉ áp dụng cho tài liệu đã duyệt tại thời điểm đó. Mục 030 chưa được duyệt. Đợt P1 043–063 là quyền T1 cho từng tệp. Những mã này không cấp quyền cho phiên mới, giai đoạn sau hoặc thao tác Git.

Các mục 064–070 chỉ dùng để ghi P2. P3.0 cho phép đọc 071–073 theo nhóm T2. P3.1 chỉ cấp T1 cho từng tệp 074–096. Không dùng lại các quyền này để di chuyển SDK, chỉnh build, chạy V01 hoặc thao tác Git.
