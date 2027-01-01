---
id: CTX-TBB-HANDOFF-001
title: "Bàn giao Template_Project_Kn45nb"
version: "2.2.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T21:14:07+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Bàn giao Template_Project_Kn45nb

## Phát triển Template gốc

**P2 đã chốt. Bước tiếp theo là [lập bảng chuyển đổi P3](management/BACKLOG.md#p3--tách-core-platform-và-project).** Giữ nguyên checkout trong lúc khảo sát. Trình danh sách tệp và phạm vi trước khi triển khai.

1. Đọc [Extended Core](INDEX.md#extended-core), kiểm tra Device, branch, HEAD và thay đổi local. Bản P2 được chuẩn bị trên [RC14](devices/KN45N-RC14-UD.md) từ `main` tại `54ec797`. Kn45nb tự commit và push. Khi chuyển máy, xác minh đủ ADR-0014–0016 và [tiến độ P2](management/PROGRESS.md).
2. Đọc [chỉ mục quyết định](decisions/INDEX.md), [định danh](decisions/ADR-0014.md), [cấu trúc đích](decisions/ADR-0015.md), [phối hợp](decisions/ADR-0016.md) và [Manifest](../PLATFORM_MANIFEST.md). Dùng quy trình P1 trong giai đoạn chuyển tiếp. Chưa tạo Core, hồ sơ UID hoặc nhánh điều phối.
3. Đã lưu STD-Q01–Q20. Nếu cần thêm quyết định trong chuỗi này, tiếp tục STD-Q21 và rà tại STD-Q30 theo [quy trình](conventions/WORKFLOW.md#cập-nhật-sau-mỗi-10-câu-thảo-luận). Không hỏi lại quyết định đã chốt.
4. Quyền T1 của 064–070 kết thúc sau đợt ghi tài liệu P2. Áp dụng [chính sách quyền](governance/PERMISSIONS.md) cho P3. Các ca kiểm chứng trong backlog chưa chạy.

## Dự án con

Nếu mục tiêu là tạo dự án con, bắt đầu từ [Manifest](../PLATFORM_MANIFEST.md) và [quy trình khởi tạo](conventions/WORKFLOW.md#mục-đích-phiên). Không kế thừa bộ đếm STD của Template. Nếu dự án con đã có bàn giao riêng, dùng bàn giao đó.

## Lịch sử TheBatteryB

Đã lưu Q1–Q6, dừng trước Q7 về BMS. Không tiếp tục phát triển pin theo mặc định. Giữ [ADR-0011](decisions/ADR-0011.md) và firmware cũ tại gốc repo để tra cứu. Trong mã cũ chỉ đọc `TheBatteryB.c`.
