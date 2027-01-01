---
id: CTX-TBB-HANDOFF-001
title: "Bàn giao TheBatteryB"
version: "1.1.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T07:58:50+07:00"
updated_by: Codex
device: "KN45N-B550-ARP"
---

# Bàn giao TheBatteryB

**Đã ghi Q1–Q6. Tiếp tục từ [Q7 về BMS](management/BACKLOG.md#tiếp-theo--q7).** Chưa chốt thiết kế chi tiết hoặc triển khai firmware. Khi hoàn tất Q10, trình cập nhật theo [lịch Q&A](conventions/WORKFLOW.md#cập-nhật-sau-mỗi-10-câu-thảo-luận).

## Khi mở lại

1. Đọc [Extended Core](INDEX.md#extended-core), kiểm tra Device, branch, HEAD, diff và tệp chưa theo dõi. Commit `4714082` trên `New-Build` đã ghi đợt 001–020. Đợt 021–029 dọn tài liệu local, giữ project cũ. Xem [ghi chú kỹ thuật](knowledge/MEMORY.md) để tra HID và build.
2. Đối chiếu [tiến độ](management/PROGRESS.md) và [quyết định nguồn dữ liệu](decisions/ADR-0011.md). Chỉ đọc `TheBatteryB/TheBatteryB.c` trong cây cũ. Chưa build, chưa có số đo.
3. Tiếp tục thảo luận từ Q7. Phân biệt BMS phía pin với SMBus hoặc USB HID phía host. Chưa chốt model hay API.
4. Phê duyệt 021–029 chỉ dành cho đợt dọn tài liệu local. Mục 030 không được duyệt. Áp dụng lại [quyền](governance/PERMISSIONS.md) khi chuyển phiên hoặc chuyển máy.
