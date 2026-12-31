---
id: CTX-MGMT-BACKLOG-001
title: "Việc còn lại và câu hỏi cần chốt"
version: "2.5.0"
status: Active
owner: Kn45nb
language: vi
category: Management
updated_at: "2026-12-29T05:42:56+07:00"
updated_by: Codex
device: "KN45N-B550-ARP"
---

# Việc còn lại và câu hỏi cần chốt

Nguồn kế nhiệm [TODO ngày 13/12](../TODO.md). Khi cập nhật TODO, ghi việc đang mở tại đây và kết quả đã kiểm chứng ở [PROGRESS](PROGRESS.md).

## Trạng thái Context

- [x] Hoàn thành sáu bước Extended Core và phân tách tài liệu theo [INDEX](../INDEX.md). Giữ đường dẫn lịch sử để đối chiếu.
- [x] Xác nhận Context v2 trong commit local `0221dba`.
- [x] Đối chiếu local đợt 052–061 tại `6e0363f`, đủ 10 tệp theo [tiến độ](PROGRESS.md).
- [ ] Khi được duyệt, xác minh trực tiếp nhánh trên GitHub và mở đủ sáu bước tại checkout khác.

## Câu 50 · Task0

- [x] Task0 xuất dãy số tăng dần, lặp lại khi chạm ngưỡng. Kn45nb tự chọn phương pháp kiểm thử theo [47B–49](../verification/CORE0.md#menu-và-task0).
- [ ] Chốt cách dùng F1/F2, số bắt đầu, ngưỡng, có hiển thị ngưỡng trước khi lặp hay không, bước tăng và chu kỳ. Xác định cách giữ F2 cho lỗi khi cần.
- [ ] Khi chốt câu 50, trình cập nhật mốc 41–50. Tiếp theo là 51–60.

**Phương án đang thảo luận, chưa chốt**

| Phương án | Cách hiển thị bộ đếm Task0 |
| --- | --- |
| 50A (đề xuất) | F1 đếm tăng, F2 giữ chức năng báo lỗi. |
| 50B | F1 và F2 đếm tăng độc lập. |
| 50C | F1 đếm tăng, F2 đếm giảm. |
| 50D | Một bộ đếm dùng cả 20 ký tự. |

Thông số đề xuất cho 50A là bắt đầu từ 0, ngưỡng 999.999, bước 1, chu kỳ 1 ms, hiển thị sáu chữ số có số 0 ở đầu (`000000`). Dự kiến cho phép chỉnh các giá trị và đánh dấu `//@Kn45nb#Nội dung`. Các phương án 50B–50D cần làm rõ cách xử lý lỗi vì chúng dùng vùng F2 của [Footer](../decisions/ADR-0009.md#h1-và-footer).

## Emergency Stack

- [x] [ADR-0008](../decisions/ADR-0008.md) chốt FS2, 1B, 2B, 3B, 4A, 5C, 6C, 7C, 8C và cách báo lỗi câu 9.
- [ ] Định cỡ Stack, kiểm tra SRAM, DMA, IRQ, khóa và FIFO blocking. Xác định trình tự cô lập, bản ghi dở, timeout recovery, cách báo lỗi và điều kiện trở lại scheduler khi launch hoặc phục hồi thất bại.
- [ ] Phân xử C03/C04 (Fault hoặc Stopping khi giữ B), D06/D07 (timeout hoặc nhấn lại khi chờ). Chốt cách thoát thanh 100% để tránh che lỗi. Xem [ma trận](../verification/CORE0.md#force-stop-và-restart).

## Tiếp tục ngay · Thảo luận UX/UI Core 0

- [x] Chọn Split Layout, H1/H2, Body B1, I2-D, T4, FT2, English và Footer một dòng. M4/D4/R1 thay chữ chạy. Xem [ADR-0004](../decisions/ADR-0004.md).
- [x] Xác định yêu cầu [Runtime Data và ép hủy](../decisions/ADR-0005.md), gồm chấp nhận rủi ro mất dữ liệu.
- [x] [ADR-0006](../decisions/ADR-0006.md) chốt A5, E3, viền B1, cách quay lại mục do task chọn, S3, T3 và ngắt chuyển cảnh khi có điều hướng mới. Kn45nb và trợ lý cùng thiết kế bitmap sau.
- [x] [TaskTemplate](../modules/INDEX.md#tasktemplate) chỉ làm mẫu (C1). Task0 là demo chạy như task thông thường.
- [x] [ADR-0007](../decisions/ADR-0007.md) chốt Press Animation, SP1, ST1, ER3, V2 và Busy nháy ba lần trên H1.
- [x] Chốt Short Name do task khai báo, Busy 600 ms, Force Stop ưu tiên trên Stop Fault và giữ 100% khi chờ kết quả.
- [ ] Khi trở lại UX/UI, xử lý thay đổi trạng thái giữa lúc nháy Busy, STOP_REQUESTED, độ dài Short Name và [các trường hợp còn mở](../decisions/ADR-0007.md#chưa-chốt).
- [x] [ADR-0009](../decisions/ADR-0009.md) chốt F1/F2, lỗi và hai vùng nhớ. [ADR-0010](../decisions/ADR-0010.md) chốt Heartbeat và timeout Start.
- [ ] Chốt API, trường hợp chưa có dữ liệu, mã lỗi và H2 Demo_Fun1. Xác định cách xử lý ACK được đọc muộn, mốc đúng 50 ms và trạng thái khi NACK.
- [ ] Xác minh MPU sau reset, địa chỉ ánh xạ, đồng bộ bộ nhớ, Run ID và Sequence Counter khi bị ngắt giữa lần ghi. Chốt giới hạn thay đổi timeout của task.

## Cần làm rõ trước triển khai

- [ ] Chốt nét góc, font phụ, kích thước vùng, đường cong chuyển cảnh, mã lỗi và bitmap. Xác định cách thử chuyển mục khi menu chỉ có Task0.
- [ ] Phân xử khi A/C bắt đầu ở 2.950 ms của B nhưng chưa đủ 100 ms lúc B vượt ngưỡng. Xét cả nhiễu, A+C trong khi đang cuộn, B giữ khi rảnh và task tự xong khi đang giữ. Làm rõ B trong lúc đổi mục, giữ quy tắc ngắt ngay với điều hướng mới.
- [ ] Xác định PIO, DMA, tần số mẫu, chống dội, cách chống tràn và duy trì DMA, bus menu, thời điểm dựng/gửi theo lịch 30 FPS và cách đo tải 45F. Chốt phản hồi khi dừng và xác minh IPC 1 ms.
- [ ] Chờ mô tả Sleeping. Để riêng nội dung Task1–3, chi tiết phục hồi RAM/DMA/SD, phục hồi OLED và bus bị giữ thấp.
- [ ] Tổng hợp sơ đồ trạng thái, bố cục và bảng hành vi để người dùng xác nhận trước khi viết C. Khi được phép triển khai, kiểm tra biên 99/100/3.000/3.001 ms, tổ hợp chồng 99/100 ms, cuộn vòng, hủy B, chống lệnh trùng, từ chối khi bận, rồi build và đo trên bo nếu có.

Đối chiếu [ADR](../decisions/INDEX.md) và [kế hoạch kiểm thử](../verification/CORE0.md) trước khi chuyển sang code.

## Đồng bộ và thiết bị

- [ ] Xác nhận bí danh Device-L, các máy khác, vai trò và đường dẫn khi người dùng cung cấp. Xem [DEVICES](../devices/INDEX.md).
- [ ] Kiểm tra commit và nhánh chứa bộ nhớ khi chuyển máy. Thư mục công cụ và cache build riêng từng máy.
