---
id: CTX-HANDOFF-001
title: "RBP_PicoW — Session Handoff"
version: "2.5.1"
status: Active
owner: Kn45nb
language: vi
updated_at: "2026-12-29T05:42:56+07:00"
updated_by: Codex
device: "KN45N-B550-ARP"
---

# Bàn giao cho phiên tiếp theo

Khi nhận `Context Resume`, kiểm tra checkout rồi tiếp tục [câu 50 về Task0](#điểm-dừng). Đã ghi đến câu 49.

## Mở checkout

1. Đọc [AGENTS](../AGENTS.md) → [INDEX](INDEX.md#extended-core) → [PROJECT](PROJECT.md) → [WORKFLOW](conventions/WORKFLOW.md) → [PROGRESS v2](management/PROGRESS.md) → HANDOFF. Sau đó tra [ánh xạ nguồn](INDEX.md#ánh-xạ-khi-chuyển-đổi) nếu gặp đường dẫn cũ.
2. Xác định gốc dự án và [Device](devices/INDEX.md#nhận-diện-khi-chuyển-máy). Máy ghi bàn giao là `KN45N-B550-ARP`, chưa có hồ sơ riêng. Bí danh `Device-L` chưa được xác nhận. Chỉ thao tác trong checkout, ưu tiên đường dẫn tương đối.
3. Kiểm tra `git status --short --branch --untracked-files=all`, `git log -1 --oneline` và diff. Ngày 29/12/2026, nhánh `Menu-task-🤯` tại `cde01ee` đã chứa 041–051. Đợt 052–061 sửa 8 tệp và tạo 2 ADR. Đã đối chiếu đủ 10 tệp trong hai commit local. `8dcd08d` chứa 052–057 và 061, `6e0363f` chứa 058–060 (PROGRESS, BACKLOG và HANDOFF). Checkout sạch tại `6e0363f` trước lần rà soát này. Khi mở phiên, kiểm tra riêng các thay đổi sau mốc đó. Chưa xác minh trực tiếp GitHub.

## Đã có gì

| Luồng | Kết quả và bằng chứng |
| --- | --- |
| Shared Project Context | 001–002 thiết lập AGENTS và INDEX. 003–005 thiết lập [quyền](governance/PERMISSIONS.md), [bảo mật](governance/SECURITY.md) và [phạm vi](governance/ACCESS_POLICY.md). 006–008 chuẩn hóa quy trình, [lập trình](conventions/CODING.md) và [tài liệu](conventions/DOCUMENTATION.md). 009–011 cập nhật PROJECT, PROGRESS và HANDOFF. Từ 012 đã đồng bộ điều hướng và chuyển nguồn theo [INDEX](INDEX.md). |
| Firmware | [main.c](../main.c) quét nút theo lịch 1 ms. A/B gọi trực tiếp Task1/2, ButtonC dừng. [Bộ điều phối](../.mod/Task/task.c) chạy tối đa một task trên Core 1. [Task1](../.mod/Task1/task1.c) thử hai OLED DMA theo lịch 30 Hz, [Task2](../.mod/Task2/task2.c) thử thời gian. Menu, PIO Input, Task3 và lệnh ép dừng mới chưa được triển khai. |

Đợt chuyển đổi v2 chỉ thay đổi tài liệu. Chưa build lại, nạp hoặc đo trên Pico trong đợt này. Xem [bằng chứng kiểm chứng](management/PROGRESS.md#bằng-chứng-và-giới-hạn-kiểm-chứng) và [kinh nghiệm](knowledge/MEMORY.md#sự-cố-và-bằng-chứng).

## Thiết kế cần giữ

- **Core 0** sở hữu OLED menu 128 × 64 riêng, nhận nút qua PIO + DMA, dựng và truyền Full Frame liên tục với mục tiêu 30 FPS kể cả khi Core 1 bận. Ý tưởng bàn giao OLED cho Task1 trong [tài liệu lịch sử](../PROJECT_CONTEXT.md) đã được thay thế.
- **Menu** theo [ADR-0004](decisions/ADR-0004.md). H1 cho task đang chạy, H2 dành cho thông tin hệ thống sau này, Body cho mục đang xem, Footer một dòng. Icon vuông 40 × 40 viền bốn góc. Text English tĩnh, giới hạn 10 / 3 × 13 / 20 ký tự (Footer chia 12/8 theo [ADR-0009](decisions/ADR-0009.md)). Thông số menu dùng `// Hằng/Biến`.
- **Input** bỏ qua dưới 100 ms, xử lý nhấn ngắn khi nhả từ 100 đến hết 3.000 ms, nhấn giữ khi trên 3.000 ms. A/C trái/phải, giữ tự cuộn 300 ms/mục. A+C đồng thời ít nhất 100 ms chọn Sleeping.
- **B** ngắn chạy mục chọn khi rảnh, yêu cầu hủy an toàn tại đúng task đang chạy, nháy `!` ba lần trên H1 khi chọn mục khác lúc bận. B giữ yêu cầu ép dừng task đang chạy ở mọi vị trí. A/C hợp lệ khi B còn chờ phải hủy thao tác B và điều hướng, tránh lệnh muộn. Xem [quyết định Input](decisions/ADR-0002.md#input-và-điều-hướng).
- **Core 1** chạy một task mỗi lượt, cung cấp Runtime Data. [ADR-0005](decisions/ADR-0005.md) cho phép ép hủy dù có thể hỏng dữ liệu. Vẫn phải xác minh tài nguyên sẵn sàng trước lượt mới. Phân công theo [ADR-0008](decisions/ADR-0008.md), chi tiết phục hồi còn mở.

## Điểm dừng

### Câu 50 · Bộ đếm Task0

Kn45nb yêu cầu Task0 chạy trên Core 1, xuất dãy số tăng dần và lặp khi chạm ngưỡng. Mọi mã thử ở Task0. Kn45nb tự chọn cách kiểm thử. Tiếp tục từ [các lựa chọn và thông số đề xuất của câu 50](management/BACKLOG.md#câu-50--task0). Kn45nb chưa chọn phương án hoặc xác nhận thông số. Tiếp tục thảo luận, chưa viết C.

Sau khi chốt câu 50, trình cập nhật phần còn thiếu của 41–50 theo [lịch mỗi 10 câu](conventions/WORKFLOW.md#cập-nhật-sau-mỗi-10-câu-thảo-luận). Xem [tiến độ theo đợt](management/PROGRESS.md) và [thứ tự kiểm thử](verification/CORE0.md#menu-và-task0). Ưu tiên Menu 30 FPS. Giới hạn 50% CPU Core 0 là tạm chốt, chưa đo.

### Tiếp tục Emergency Recovery

Giữ [ADR-0008](decisions/ADR-0008.md) với Stack riêng và reset Core 1 lần hai. Không mở lại câu 2–9. Còn phải xác minh đường khởi động, cô lập tài nguyên, điều kiện chạy tiếp và trường hợp lỗi theo [Backlog](management/BACKLOG.md#emergency-stack).

### Tiếp tục UX/UI Core 0

Áp dụng [animation](decisions/ADR-0006.md), [H1](decisions/ADR-0007.md), [Footer và lỗi](decisions/ADR-0009.md), [Heartbeat](decisions/ADR-0010.md) và [ACK/NACK](architecture/SYSTEM.md#start-và-phản-hồi). Sau Task0, rà các ca C03/C04, D06/D07, nút chồng ngưỡng, PIO/DMA, font và Sleeping trong [Backlog](management/BACKLOG.md). Tổng hợp thiết kế để duyệt trước khi viết firmware.

### Đồng bộ tài liệu

Khi cần chuyển máy, đối chiếu các tệp mới và diff, trình riêng commit cùng danh sách tệp và thông điệp. Xin duyệt đồng bộ nhánh, sau đó xác minh commit và sáu bước khởi động ở máy nhận. Khi có xung đột, giữ cả hai bản kèm nguồn và mốc thời gian.

## Quyền khi tiếp tục

Mọi Device dùng chung chính sách dự án. Khi đổi máy hoặc mở phiên mới, T1–T4 hết hiệu lực. Chỉ kế thừa T5 đã ghi nhận theo [quy định chuyển máy](governance/PERMISSIONS.md#thời-hạn-và-chuyển-máy). Quyền tự duyệt một lần kết thúc khi hoàn thành kiến trúc Context v2. Không kế thừa cho firmware, thao tác Git hoặc lần sửa tài liệu sau.

Theo [quy trình phê duyệt](conventions/WORKFLOW.md#phân-tích-và-phê-duyệt), AI tự phân tích chi tiết và trình ngắn gọn các ý chính. Duyệt riêng từng tệp Context. Với thiết kế mới, chờ xác nhận khi chuyển từ thảo luận sang kết luận rồi sang viết code. Thay đổi logic task, phần cứng, cấu hình hệ thống và thao tác Git cần quyền tương ứng.
