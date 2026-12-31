---
id: CTX-ARCH-SYSTEM-001
title: "Luồng xử lý trên hai core"
version: "2.3.0"
status: Active
owner: Kn45nb
language: vi
category: Architecture
updated_at: "2026-12-29T05:30:12+07:00"
updated_by: Codex
device: "KN45N-B550-ARP"
---

# Luồng xử lý trên hai core

Đối chiếu mã tại `9591329` với [tổng quan và sơ đồ chân](../PROJECT.md#phần-cứng-và-tín-hiệu). Phần này mô tả checkout. Chưa xác định bản nạp trên bo.

## Luồng đang có

1. [main.c](../../main.c) quét GPIO trên Core 0. Khi lệnh chạy được chấp nhận, `sem_release(&wake)` đánh thức Core 1. Yêu cầu dừng thay đổi trạng thái trong bộ điều phối.
2. Core 1 chờ semaphore khi rảnh. Mỗi lần `task_scheduler_step()` trả về true, vòng lặp nghỉ 50 µs trước bước tiếp theo. Khi trả false, Core 1 quay lại chờ.
3. [Bộ điều phối](../modules/INDEX.md#bộ-điều-phối) bảo vệ con trỏ task và trạng thái bằng critical section. Các hàm vòng đời chạy ngoài khóa. Riêng callback bàn giao trong `task_try_commit()` chạy dưới khóa khi trạng thái là RUNNING. Giữ callback ngắn.
4. Task1 gửi hai màn rồi dựng đệm kế tiếp. Task2 thử thời gian. Khi task tự kết thúc hoặc nhận yêu cầu dừng, Core 1 dọn tài nguyên trước khi cho phép chạy lượt mới.

## Ranh giới cần giữ khi thiết kế menu

| Thành phần | Yêu cầu mới | Còn phải quyết định |
| --- | --- | --- |
| Core 0 | Duy trì menu và tiếp nhận mẫu nút kể cả khi Core 1 bận | Ngân sách xử lý mỗi khung, lịch tiêu thụ mẫu và xử lý tràn |
| Kênh lệnh | Tách mục đang xem khỏi task đang chạy, chặn lượt mới khi chưa dọn xong | Cách nhận diện lượt, phản hồi trạng thái và hủy lệnh chờ |
| Core 1 | Một task, hủy thường tại điểm an toàn, ép hủy có thể mất dữ liệu | Khả năng khởi động phục hồi và báo lỗi theo tài nguyên |
| OLED và DMA | Core 0 giữ màn menu, không ghi đè vùng DMA còn đọc | Phân bổ bus, kênh và đệm cho từng core |

PIO + DMA có thể thu mẫu trong khi CPU vẽ. Nếu CPU xử lý quá muộn, mẫu chưa đọc có thể bị ghi đè. Cần kiểm tra [độ trễ và tràn](../verification/CORE0.md#đo-trên-bo) trước khi kết luận hệ thống nhận đủ lệnh.

Xem [ADR về menu](../decisions/ADR-0001.md), [bảng hành vi nút](../decisions/ADR-0002.md#input-và-điều-hướng) và [các câu hỏi mở](../management/BACKLOG.md).

## Luồng dự kiến của menu

Core 1 cung cấp Runtime Data của lượt chạy → Core 0 nhận text → Footer hiển thị theo [phân vùng 12/8](../decisions/ADR-0009.md#h1-và-footer). H1 nhận diện lượt đang chạy, Body theo mục đang xem. Kiểm tra Sequence Counter và Run ID theo thiết kế bên dưới.

Chiều ngược lại, Core 0 phân biệt hủy thường và ép hủy. [ADR-0005](../decisions/ADR-0005.md) tách yêu cầu buộc dừng khỏi xác nhận có thể tái sử dụng tài nguyên. API tại mốc đối chiếu chưa có các luồng mới này.

## Khởi động sau Force Stop

Theo [ADR-0008](../decisions/ADR-0008.md), Core 0 reset Core 1 rồi khởi chạy lại vào Emergency Recovery. Core 1 nhận diện lượt bị ngắt, thu hồi tài nguyên và chạy [hàm đặc thù](../modules/INDEX.md#emergency-recovery). Sau đó mới đánh giá khả năng nhận task tiếp. Đây là luồng dự kiến. Cần phân biệt reset thành công, vào được hàm phục hồi và có kết quả phục hồi.

Hai điểm cần kiểm chứng trước khi triển khai 1B:

- [Pico SDK 2.3.1](../../pico-sdk-master/src/rp2_common/pico_multicore/multicore.c) dùng FIFO blocking trong reset và launch. Wrapper chạy khởi tạo theo core trước khi gọi entry. Timeout đặt sau lời gọi blocking không xử lý được trường hợp mắc kẹt bên trong lời gọi đó.
- [task_try_commit](../../.mod/Task/task.c) chạy callback trong critical section. Reset giữa lúc giữ spinlock có thể làm đường phục hồi hoặc menu bị kẹt nếu cần lại khóa này. Cần rà cả khóa SDK. Không mặc định giải phóng mọi khóa hoặc reset khối ngoại vi dùng chung với menu.

## Stack và Recovery Context

Stack lưu ngữ cảnh gọi hàm, thanh ghi và biến cục bộ cần RAM. Khi launch, SDK thiết lập lại Stack Pointer. Nội dung SRAM cũ không phải bản ghi đáng tin cậy để tiếp tục task. Reset riêng Core 1 không bảo đảm DMA đã ngừng truy cập bộ nhớ.

Chọn Emergency Stack riêng theo [ADR-0008](../decisions/ADR-0008.md). Dự kiến dùng `multicore_launch_core1_with_stack()`. Sau khi Core 1 báo thành công và đứng chờ an toàn, Core 0 reset lần hai rồi launch trên Normal Stack. 4 KiB chỉ là ví dụ (1,52% của 264 KiB SRAM), chưa đo mức sử dụng hoặc xác minh ELF.

Recovery Context tách khỏi Stack. Đối chiếu phạm vi task khai báo và tài nguyên thực nhận/trả. Dự kiến lưu Task ID, Run ID, tài nguyên và bước cuối. Còn phải xử lý cập nhật dở, khóa chưa trả, FIFO, IRQ và DMA trước khi tái sử dụng tài nguyên.

## Hai vùng giao tiếp

Theo [ADR-0009](../decisions/ADR-0009.md), mỗi vùng có một core ghi. Core còn lại chỉ đọc qua giao diện `const` và MPU. Phân nhóm dự kiến như sau.

| Vùng | Chủ ghi | Nội dung |
| --- | --- | --- |
| A | Core 0 | Lệnh, Task ID, Run ID và tham số |
| B | Core 1 | ACK/NACK riêng, trạng thái task, Runtime Data, lỗi từng module, kết quả recovery và hai Heartbeat độc lập |

Mỗi nhóm có Sequence Counter riêng. Dự kiến kiểm tra trước và sau khi sao chép, chỉ nhận cùng phiên bản hoàn chỉnh của đúng lượt. Bỏ qua bản ghi dở, không lặp chờ. Mỗi nhóm chỉ có một nguồn ghi, kể cả khi IRQ xen vào scheduler. Phải xác minh cách đồng bộ bộ nhớ, tràn bộ đếm, dữ liệu sau reset, ánh xạ SRAM và MPU trên từng core. MPU của CPU không ngăn DMA ghi nhầm vùng.

## Start và phản hồi

1. Core 0 gửi Start với Run ID và thông tin thời hạn, bật giám sát IRQ. Kiểm tra phản hồi mỗi 1 ms độc lập với Render. Thời hạn tiếp nhận mặc định 50 ms.
2. Core 1 kiểm tra hiệu lực và điều kiện nhận. Khi từ chối, trả NACK kèm Run ID và nguyên nhân. Khi nhận, công bố xong ACK riêng cho Run ID trước mọi bước khởi tạo rồi chạy ngay. Trạng thái Running không được ghi đè ACK.
3. Dùng ACK đúng lượt để theo dõi scheduler theo [ADR-0010](../decisions/ADR-0010.md). Không dùng bản hiển thị cũ để suy ra kết quả lệnh.
4. Nếu lệnh chưa được nhận khi hết hạn, báo H1, lệnh hết hiệu lực và người dùng phải nhấn B lại. Phân biệt nhận muộn với nhận đúng hạn nhưng Core 0 đọc ACK muộn. Câu 40 chốt thứ tự phản hồi, chưa chốt xử lý cảnh báo khi đọc ACK muộn. Cần chống chạy trùng trước khi cho phép gửi lượt mới.
