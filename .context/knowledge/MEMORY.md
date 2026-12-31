---
id: CTX-TBB-MEMORY-001
title: "Kinh nghiệm làm việc với TheBatteryB"
version: "1.0.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T01:43:00+07:00"
updated_by: Codex
device: "KN45N-B550-ARP"
---

# Kinh nghiệm làm việc với TheBatteryB

## Cách trao đổi

Dùng tiếng Việt, giữ thuật ngữ kỹ thuật và tên tệp bằng tiếng Anh. Ưu tiên đường dẫn tương đối, sơ đồ luồng và bảng khi so sánh. Thảo luận từng phần. Dùng lại câu trả lời đã có và chỉ hỏi khi lựa chọn ảnh hưởng đến kết quả. Khi Kn45nb nói “ngoài lề” hoặc “thảo luận trước”, giữ ở mức thiết kế.

## Đọc bằng chứng

- Chỉ đọc [tệp chứa main](../../TheBatteryB/TheBatteryB.c) trong project cũ. Phân biệt các giá trị khởi tạo và report tham khảo với số đo pin thật.
- Ghi riêng lịch dự kiến, kết quả build, thử trên máy, đo trên bo và quan sát phía host. Hiện chưa có bài học từ thử nghiệm phần cứng của dự án mới.
- Dùng [PROGRESS](../management/PROGRESS.md) để đối chiếu bằng chứng. Khi chuyển máy, kiểm tra [Device](../devices/INDEX.md) và nhánh trước khi tiếp tục.
