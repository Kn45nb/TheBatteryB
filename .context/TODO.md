---
id: CTX-HIST-TODO-001
title: "TODO · Bản gốc ngày 13/12/2026"
version: "2.0.0"
status: Archived
owner: Kn45nb
language: vi
category: History
updated_at: "2026-12-16T20:52:14+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Việc còn lại

> Bản lịch sử ngày 13/12/2026, giữ tại đường dẫn cũ để đối chiếu. Từ 16/12/2026, dùng [nguồn kế nhiệm](management/BACKLOG.md) theo [ánh xạ v2](INDEX.md#ánh-xạ-khi-chuyển-đổi). Các hướng dẫn và liên kết bên dưới phản ánh thời điểm ghi ban đầu.

Cập nhật 2026-12-13T22:58:00+07:00 · Device `KN45N-RC14-UD`

## Tiếp tục ngay · Thảo luận UX/UI Core 0

- [ ] Chọn bố cục. A carousel ba icon, B một icon lớn, C dock có con trỏ, hoặc bố cục riêng. Phác thảo A chia 128 × 64 thành tên y=0–7, icon y=8–47, mô tả y=48–55, chỉ báo y=56–63. Icon giữa 32 × 32, hai bên 16 × 16, font 5 × 7 là đề xuất.
- [ ] Chọn animation khi đứng yên gồm floating, breathing, sprite riêng hoặc floating kết hợp sprite. Chốt người thiết kế bitmap thử. Bitmap 32 × 32 đơn sắc chiếm 128 byte chưa tính metadata.
- [ ] Chốt kiểu chuyển cảnh và thời lượng. Đề xuất Ease-In-Out 200 ms, tương ứng 6 khoảng frame ở 30 FPS, còn 100 ms trước bước cuộn kế. Tốc độ cuộn 300 ms/mục đã chốt.
- [ ] Chọn ngôn ngữ OLED (Anh, Việt không dấu, Việt có dấu), font và tốc độ chữ chạy. Chốt cách báo task đang chạy khi duyệt mục khác, thời lượng `!`, đảo màu, tiến trình giữ B và trạng thái chờ dừng.

## Cần làm rõ trước triển khai

- [ ] Phân xử khi A/C bắt đầu ở 2.950 ms của B nhưng chưa đủ 100 ms lúc B vượt ngưỡng. Xét cả nhiễu, A+C trong khi đang cuộn, B giữ khi rảnh và task tự xong khi đang giữ. Chốt xử lý sự kiện trong chuyển cảnh.
- [ ] Xác định PIO, DMA, tần số mẫu, chống dội, cách chống tràn và duy trì DMA, bus menu, thời điểm dựng/gửi và xử lý khung trễ. Chốt tín hiệu phản hồi của Core 1 để Core 0 biết task, lượt chạy và kết quả dừng.
- [ ] Chờ mô tả Sleeping. Để riêng nội dung Task1–3, quy trình ép dừng liên quan RAM/DMA/SD, phục hồi OLED và bus bị giữ thấp.
- [ ] Tổng hợp sơ đồ trạng thái, bố cục và bảng hành vi để người dùng xác nhận trước khi viết C. Khi được phép triển khai, kiểm tra biên 99/100/3.000/3.001 ms, tổ hợp chồng 99/100 ms, cuộn vòng, hủy B, chống lệnh trùng, từ chối khi bận, rồi build và đo trên bo nếu có.

## Đồng bộ và thiết bị

- [ ] Xác nhận bí danh Device-L, các máy khác, vai trò và đường dẫn khi người dùng cung cấp. Xem [DEVICES](DEVICES.md).
- [ ] Kiểm tra commit và nhánh chứa bộ nhớ khi chuyển máy. Thư mục công cụ và cache build riêng từng máy.
