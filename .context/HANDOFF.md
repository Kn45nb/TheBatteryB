---
id: CTX-TBB-HANDOFF-001
title: "Bàn giao Template_Project_Kn45nb"
version: "2.0.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T20:32:50+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Bàn giao Template_Project_Kn45nb

**Tiếp tục thiết kế từ [STD-Q11](management/BACKLOG.md#template--std-q11)** về định danh khi nhiều Device cùng làm việc. Đã ghi STD-Q01–Q10. Mốc rà soát định kỳ tiếp theo là STD-Q20 theo [quy trình](conventions/WORKFLOW.md#cập-nhật-sau-mỗi-10-câu-thảo-luận).

## Khi mở lại

1. Đọc [Extended Core](INDEX.md#extended-core). Đối chiếu repo, Device, branch, HEAD, diff và tệp chưa theo dõi. Đợt 031–042 bắt đầu từ `4e81e33` trên `New-Build`, máy `KN45N-RC14-UD`. Tại thời điểm bàn giao, thay đổi chỉ ở local. Kiểm tra đủ hai ADR và Manifest khi đổi máy.
2. Đọc [ADR-0012](decisions/ADR-0012.md), [ADR-0013](decisions/ADR-0013.md) và [tiến độ](management/PROGRESS.md). Đây là thiết kế đã chốt. Chưa triển khai hệ thống hoặc kiểm chứng build offline.
3. Nếu khởi tạo dự án con, dùng [Manifest](../PLATFORM_MANIFEST.md). Không mang theo số câu, trạng thái thực thi hoặc quyền của dự án gốc.
4. Duyệt 031–042 chỉ áp dụng cho đợt ghi tài liệu này. Mục 030 chưa được duyệt. Áp dụng [quyền](governance/PERMISSIONS.md) khi chuyển máy hoặc phiên.

## Lịch sử TheBatteryB

Đã lưu Q1–Q6, dừng trước Q7 về BMS. Không tiếp tục phát triển pin theo mặc định. Giữ [ADR-0011](decisions/ADR-0011.md) và cây firmware cũ để tra cứu. Trong cây này chỉ đọc `TheBatteryB/TheBatteryB.c`.
