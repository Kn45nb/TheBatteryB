---
id: CTX-TBB-HANDOFF-001
title: "Bàn giao Template_Project_Kn45nb"
version: "2.1.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T21:02:27+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Bàn giao Template_Project_Kn45nb

## Phát triển Template gốc

**P1 đã hoàn thành ở local. Bắt đầu P2 tại [STD-Q11](management/BACKLOG.md#template--std-q11).** Thảo luận cách cấp ID khi hai Device tạo công việc lúc chưa đồng bộ. Chưa chốt định dạng. Đã lưu STD-Q01–Q10, mốc tiếp theo là STD-Q20 theo [quy trình](conventions/WORKFLOW.md#cập-nhật-sau-mỗi-10-câu-thảo-luận).

1. Đọc [Extended Core](INDEX.md#extended-core). Đối chiếu Device, nhánh, HEAD và tệp chưa theo dõi. P1 được chuẩn bị trên `main` tại `c5170fa` trên [RC14](devices/KN45N-RC14-UD.md) sau khi đưa nội dung `9e50319` vào working tree. Kn45nb tự commit và push. Kiểm tra đồng bộ khi đổi máy.
2. Đọc [ADR-0012](decisions/ADR-0012.md), [ADR-0013](decisions/ADR-0013.md), [tiến độ](management/PROGRESS.md) và [lộ trình](PROJECT.md#lộ-trình). P1 chỉ chuẩn hóa tài liệu. P2 tiếp tục thiết kế trước khi triển khai.
3. Phê duyệt 043–063 kết thúc sau đợt ghi P1. Áp dụng [quyền hiện hành](governance/PERMISSIONS.md) cho nhiệm vụ mới.

## Dự án con

Nếu mục tiêu là tạo dự án con, bắt đầu từ [Manifest](../PLATFORM_MANIFEST.md) và [quy trình khởi tạo](conventions/WORKFLOW.md#mục-đích-phiên). Không tiếp tục STD-Q11 của Template. Nếu dự án con đã có bàn giao riêng, dùng bàn giao đó.

## Lịch sử TheBatteryB

Đã lưu Q1–Q6, dừng trước Q7 về BMS. Không tiếp tục phát triển pin theo mặc định. Giữ [ADR-0011](decisions/ADR-0011.md) và firmware cũ tại gốc repo để tra cứu. Trong mã cũ chỉ đọc `TheBatteryB.c`.
