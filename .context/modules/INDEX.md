---
id: CTX-MOD-INDEX-001
title: "Giao diện các module hiện có"
version: "2.4.0"
status: Active
owner: Kn45nb
language: vi
category: Modules
updated_at: "2026-12-29T05:42:56+07:00"
updated_by: Codex
device: "KN45N-B550-ARP"
---

# Giao diện các module hiện có

Tại `9591329`, [CMake](../../CMakeLists.txt) cấu hình chương trình cho Pico W. Đọc cùng [luồng hai core](../architecture/SYSTEM.md). Không dùng giao diện thử làm đặc tả bắt buộc cho Task1–3 mới.

## Bộ điều phối

Đối chiếu [API](../../.mod/Task/task.h) và [cài đặt](../../.mod/Task/task.c).

| Lời gọi | Điều kiện và kết quả |
| --- | --- |
| `task_request_start(task)` | IDLE nhận task, trả TASK_ACCEPTED và chuyển STARTING. Khi bận, cùng con trỏ trả TASK_ALREADY_ACTIVE, khác con trỏ trả TASK_BUSY. |
| `task_request_stop()` | Chỉ chuyển STARTING hoặc RUNNING sang STOP_REQUESTED. Hàm không nhận mã lượt và không trả xác nhận hoàn tất. |
| `task_try_commit(fn, state)` | Chỉ gọi fn khi RUNNING, trả trạng thái cho phép. |
| `task_scheduler_step()` | STARTING chuyển RUNNING và gọi start. run_step trả false thì yêu cầu dừng. STOP_REQUESTED gọi begin_stop một lần, kể cả khi chưa start, rồi sang STOPPING. |
| `stop_step()` | TASK_STOP_PENDING tiếp tục dọn. TASK_STOP_DONE xóa active và về IDLE. Lỗi chuyển STOP_FAULT, chặn nhận lượt mới. |

## Task và driver

- [Task1](../../.mod/Task1/task1.c) mở hai màn. `poll_frame()` đợi cả hai hoàn tất. Trạng thái âm hoặc vẫn chưa xong sau 33.333 µs dẫn đến lỗi. Khi dừng, `begin_stop()` gọi `ssd1308_close()` cho cả hai, `stop_step()` trả TASK_STOP_DONE. Màn có thể giữ một phần khung.
- [SSD1308](../../.lib/SSD1308/ssd1308.h) nhận pixel qua `ssd1308_prepare()`, gửi bằng `ssd1308_submit()` và báo trạng thái qua `ssd1308_transfer_status()`. Kiểm tra [driver](../../.lib/SSD1308/ssd1308.c) trước khi đổi vòng đời DMA.
- [Task2](../../.mod/Task2/task2.c) thử thời gian tối đa 1.000 ms. Task3 chưa có. Xem [kinh nghiệm dừng task](../knowledge/MEMORY.md#bài-học-từ-firmware-thử).

Khi có module mới, bổ sung đường dẫn API, đầu vào, đầu ra, lỗi, chủ sở hữu tài nguyên và cách kiểm chứng theo [CODING](../conventions/CODING.md#module-api-và-dependency).

## TaskTemplate

Kế hoạch ngày 24/12/2026, chưa tạo mã. Kn45nb muốn có task mẫu để nhân bản, với [giới hạn text](../decisions/ADR-0004.md#giới-hạn-text) ghi ngay tại khai báo. Mẫu cần minh họa thông tin menu, icon, thực thi, [Runtime Data và xử lý dừng](../decisions/ADR-0005.md).

Đề xuất đặt trong `.mod/TaskTemplate/` với `task_template.h` cho giao diện, `task_template.c` cho dữ liệu và vòng đời, `task_template_icon.h` cho bitmap. Cân nhắc dùng hằng chung, kiểm tra chuỗi tĩnh khi biên dịch và giới hạn dữ liệu lúc chạy. Tên tệp và API còn chờ [Q&A](../management/BACKLOG.md).

### Phạm vi đợt đầu ngày 26/12/2026

- C1: TaskTemplate chỉ làm mẫu để nhân bản, không đăng ký vào menu và không chạy trên Core 1. Mẫu dự kiến minh họa [cấu hình icon](../decisions/ADR-0006.md), text, Runtime Data và cách dừng.
- Task0 (Demo) xuất hiện trong menu và chạy như task thông thường trên Core 1 để kiểm thử các tính năng, gồm [phản hồi H1](../decisions/ADR-0007.md). Bitmap còn mở. Theo [câu 48–49](../verification/CORE0.md#menu-và-task0), đặt toàn bộ mã thử trong Task0. Xuất dãy số tăng dần, lặp khi chạm ngưỡng qua Footer. Kn45nb tự chọn cách đánh giá. [Câu 50](../management/BACKLOG.md#câu-50--task0) còn mở về F1/F2 và thông số bộ đếm.
- Chỉ dự kiến tạo hai module trên ở đợt đầu. Chưa tạo mã hoặc quyết định cách xử lý Task1 và Task2 hiện hữu.

## Emergency Recovery

Theo [ADR-0008](../decisions/ADR-0008.md), FS2 yêu cầu mỗi task có một tệp C riêng cho hàm xử lý hậu quả. Core 1 sau khi khởi tạo lại thực thi hàm do task bị ép hủy khai báo. Phải xét cả khởi tạo dở, dừng dở và tài nguyên chưa được trả. Tách hàm này khỏi quy trình dừng thông thường của lượt cũ.

Tên dự kiến là `.mod/TaskTemplate/task_template_emergency.c` và `.mod/Task0/task0_emergency.c`. Chưa tạo các tệp này. Theo 4A, hàm chỉ dừng DMA/PIO, trả tài nguyên, reset ngoại vi thuộc task, kiểm tra và báo kết quả. Không cấp phát động hoặc khôi phục dữ liệu. Vị trí điều phối chung, chữ ký hàm, dạng [Recovery Context](../architecture/SYSTEM.md#stack-và-recovery-context) và kết quả trả về chưa chốt.
