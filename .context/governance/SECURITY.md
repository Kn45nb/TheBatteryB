---
id: CTX-TBB-SECURITY-001
title: "Bảo vệ dữ liệu Template_Project_Kn45nb"
version: "2.0.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T21:24:12+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Bảo vệ dữ liệu Template_Project_Kn45nb

Đọc đầy đủ [Core · Bảo vệ dữ liệu](../../.core/rules/security/GUIDE.md) cùng tệp này trước khi áp dụng. Giữ các giới hạn riêng của Project. Nếu thiếu nguồn hoặc có xung đột, dừng phần phụ thuộc và báo để đối chiếu.

## Phân loại trước khi truy cập

Áp dụng [Phân loại trước khi truy cập](../../.core/rules/security/GUIDE.md#phân-loại-trước-khi-truy-cập).

## Chia sẻ và đồng bộ

Áp dụng [Chia sẻ và đồng bộ](../../.core/rules/security/GUIDE.md#chia-sẻ-và-đồng-bộ).

## Khi có sự cố

Áp dụng [Khi có sự cố](../../.core/rules/security/GUIDE.md#khi-có-sự-cố).

## Dữ liệu khi tạo dự án con

Áp dụng [Dữ liệu khi tạo dự án con](../../.core/rules/security/GUIDE.md#dữ-liệu-khi-tạo-dự-án-con).

## Bằng chứng thử pin

Khi ghi log BMS, SMBus hoặc USB HID vào tài liệu, chỉ giữ trường cần đối chiếu. Che serial pin, định danh máy và dữ liệu riêng của thiết bị trước khi chia sẻ. Đây là ví dụ cho firmware tham khảo. Quy định bảo vệ dữ liệu áp dụng trên mọi Device.
