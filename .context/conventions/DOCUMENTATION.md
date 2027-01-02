---
id: CTX-TBB-CONV-DOCUMENTATION-001
title: "Documentation Conventions"
version: "2.1.0"
status: Active
owner: Kn45nb
language: vi
category: Conventions
updated_at: "2027-01-02T20:24:47+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Quy ước tài liệu

Áp dụng cho `AGENTS.md` và Shared Project Context của Kn45nb. Khi tạo hoặc chuyển đổi một tài liệu, dùng phần đầu của tệp này làm mẫu. Với tài liệu cũ, giữ nguồn hiện hành cho đến khi bản thay thế được duyệt và kiểm chứng theo [ánh xạ chuyển đổi](../INDEX.md#điều-hướng-theo-nhiệm-vụ).

Đọc đầy đủ [Core · Quản lý tài liệu](../../.core/rules/documentation/GUIDE.md) cùng tệp này trước khi áp dụng. Giữ các giới hạn riêng của Project. Nếu thiếu nguồn hoặc có xung đột, dừng phần phụ thuộc và báo để đối chiếu.

## Tên và định danh

Áp dụng [Tên và định danh](../../.core/rules/documentation/GUIDE.md#tên-và-định-danh). Giữ Document ID cũ khi tách phần chung. Các mã CTX-CORE thuộc tài liệu Core, CTX-PLT thuộc kiểm kê Platform. Xem [ADR-0014](../decisions/ADR-0014.md) về UID chính thức.

## YAML Front Matter

Áp dụng [YAML Front Matter](../../.core/rules/documentation/GUIDE.md#yaml-front-matter).

## Phiên bản và trạng thái

Áp dụng [Phiên bản và trạng thái](../../.core/rules/documentation/GUIDE.md#phiên-bản-và-trạng-thái).

## Markdown và liên kết

Áp dụng [Markdown và liên kết](../../.core/rules/documentation/GUIDE.md#markdown-và-liên-kết).

## Nguồn chính và bằng chứng

Áp dụng [Nguồn chính và bằng chứng](../../.core/rules/documentation/GUIDE.md#nguồn-chính-và-bằng-chứng).

Ví dụ, chu kỳ gửi HID cấu hình 250 ms trong mã tham khảo tương ứng 4 lượt theo lịch mỗi giây. Khi báo số report host thực nhận, cần có log và thời gian quan sát. Xem [kế hoạch kiểm chứng](../verification/BATTERY.md).

## Dung lượng Context

Áp dụng [Dung lượng Context](../../.core/rules/documentation/GUIDE.md#dung-lượng-context).

## Cập nhật, xung đột và lưu trữ

Áp dụng [Cập nhật, xung đột và lưu trữ](../../.core/rules/documentation/GUIDE.md#cập-nhật-xung-đột-và-lưu-trữ).

## Nguồn dữ liệu

Áp dụng [Hybrid SSOT](../architecture/HYBRID_SSOT.md). Giữ tài liệu SDK ngoài danh mục quản trị. Không sửa trực tiếp nội dung giữa các dấu tự động.
