---
id: CTX-HIST-MEMORY-001
title: "MEMORY · Bản gốc ngày 13/12/2026"
version: "2.0.0"
status: Archived
owner: Kn45nb
language: vi
category: History
updated_at: "2026-12-16T20:52:14+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Ghi nhớ khi làm việc với Kn45nb

> Bản lịch sử ngày 13/12/2026, giữ tại đường dẫn cũ để đối chiếu. Từ 16/12/2026, dùng [nguồn kế nhiệm](knowledge/MEMORY.md) theo [ánh xạ v2](INDEX.md#ánh-xạ-khi-chuyển-đổi). Các hướng dẫn và liên kết bên dưới phản ánh thời điểm ghi ban đầu.

Cập nhật 2026-12-13T22:58:00+07:00 · Device `KN45N-RC14-UD`

- Trao đổi bằng tiếng Việt. Ưu tiên sơ đồ trạng thái, timeline và bảng so sánh khi phân tích thiết kế. Người dùng muốn thảo luận từng phần, được hỏi về lựa chọn có ảnh hưởng trước khi chốt. “Ngoài lề” hoặc “thảo luận trước” là trao đổi ở mức thiết kế.
- Phạm vi là thư mục dự án. Lần này là `D:\GIT\RBP_PicoW`. Giữ đường dẫn dùng chung tương đối. Yêu cầu thiết lập bộ nhớ chỉ cho phép cập nhật tài liệu được chỉ định. Không lưu dữ liệu xác thực.
- Gọi nút C là ButtonC khi mô tả lệnh dừng của firmware cũ. Với menu mới, C đi phải, B phụ trách chọn và hủy. Xem [quyết định](DECISIONS.md).
- Mỗi task chịu trách nhiệm về điểm dừng an toàn của mình. Ý tưởng cũ cho Task1 ngắn từng là đợi hết chu kỳ. Mã hiện tại hủy nhanh DMA khi dừng và OLED có thể giữ nửa khung. Với task ghi dữ liệu phải bàn điểm đảm bảo nhất quán. Thảo luận cũ từng đề cập ghi bộ nhớ ở Task2, hiện Task2 chỉ thử thời gian. Chức năng các task mới còn mở.
- Vòng đời cũ đi từ IDLE → STARTING → RUNNING → STOP_REQUESTED → STOPPING → IDLE. `begin_stop()` gọi một lần kể cả khi hủy trước `start()`. `stop_step()` trả PENDING để dọn tiếp, DONE khi an toàn, FAULT dẫn tới STOP_FAULT khóa lượt mới. Tránh vẽ, đợi ngoại vi hoặc dọn dẹp trong khóa.
- Công việc từng hoãn gồm phục hồi từng OLED và đánh giá gửi lại giây chưa đổi. Thiết kế cũ đề xuất giữ kênh DMA, xác nhận DMA thôi đọc trước khi tái dùng đệm, bỏ khung lỗi, thử lại từng màn ở chu kỳ sau, xác nhận phục hồi sau một khung trọn vẹn. Nếu cả hai lỗi vẫn theo dõi riêng. Cần xem lại phạm vi khi hai màn thuộc hai core.
- Phân biệt mốc lịch, tính toán, build và đo trên Pico. Lịch cũ lấy lần gửi đầu làm t₀, tₙ = t₀ + floor(n × 1.000.000 / 30) µs. Ba khoảng đầu là 33.333, 33.333, 33.334 µs. Trễ thì nhảy tới mốc tuyệt đối kế tiếp. Ước tính truyền khoảng 24,4 ms/khung thường ở 400 kHz, chưa có số đo. Ngưỡng 33.333 µs trong `poll_frame()` cũ giám sát truyền quá hạn.

## Sự cố và bằng chứng

- Commit `80e6a45` sửa phụ thuộc build Pico W bằng gói pioasm cục bộ khi có, liên kết CYW43 và thư viện toán. CMake hiện có `pico_cyw43_arch_none`, `m`, `pico_sync`. Tài liệu bàn giao ghi từng build thành công và thử một số ca vòng đời trên máy, thiếu log chi tiết từng ca.
- Phiên trước gặp lỗi DNS khi `git ls-remote` tới GitHub. Lúc đó connector GitHub đọc được commit `44abe6e`. Đây là cách đối chiếu tại thời điểm đó, chưa xác minh DNS đã phục hồi. Tuân thủ phạm vi local của phiên hiện tại.
- `build-offline.cmd check` chỉ sinh ELF. UF2 cũ có thể còn trên đĩa. Dùng bước xuất UF2 thành công để xác nhận bản nạp. Cache CMake chứa đường dẫn tuyệt đối, mỗi máy cần cấu hình build riêng.
- I²C bị giữ thấp, mất mẫu khi tràn vòng, xung đột hủy B và lệnh dừng muộn là các tình huống cần thiết kế hoặc kiểm thử. Chưa có kết quả khắc phục trên bo.
