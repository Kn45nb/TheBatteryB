---
id: CTX-HIST-CONVENTIONS-001
title: "CONVENTIONS · Bản gốc ngày 13/12/2026"
version: "2.0.0"
status: Archived
owner: Kn45nb
language: vi
category: History
updated_at: "2026-12-16T20:52:14+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Quy ước dự án

> Bản lịch sử ngày 13/12/2026, giữ tại đường dẫn cũ để đối chiếu. Từ 16/12/2026, dùng [nguồn kế nhiệm](INDEX.md#conventions) theo [ánh xạ v2](INDEX.md#ánh-xạ-khi-chuyển-đổi). Các hướng dẫn và liên kết bên dưới phản ánh thời điểm ghi ban đầu.

Cập nhật 2026-12-13T22:58:00+07:00 · Device `KN45N-RC14-UD`

Đọc [AGENTS.md](../AGENTS.md) để lấy ví dụ và chỉ dẫn đầy đủ. Với thiết kế mới, thảo luận → kết luận → viết code, chờ Kn45nb xác nhận khi chuyển bước. Kiểm chứng sau khi triển khai. Phân biệt đề xuất và quyết định đã chốt.

## C của Kn45nb

Áp dụng cho `main.c` và tệp C/header do Kn45nb phát triển trong `.mod/`, `.lib/`.

1. Dòng đầu `// Infomation`, giữ nguyên chính tả. Sáu trường theo thứ tự Tệp, Bo mạch, Công cụ, SDK, Tác giả, Mô tả. Dùng đường dẫn tương đối, thông tin thiếu ghi “Chưa xác định”. Đặt trước include guard.
2. Tiêu đề khối cấp tệp bằng tiếng Việt, mô tả đúng chức năng.
3. Quy tắc gốc `// Biến/Hằng` gom biến, hằng, macro, bảng, đối tượng const và extern cấp tệp. Riêng các thông số menu Core 0, người dùng yêu cầu `// Hằng/Biến`. Giới hạn ngoại lệ ở phạm vi đó. Kiểu đặt trước, biến tạm đặt trong hàm.
4. Mở và kết mỗi khối kể cả khối cuối bằng `//` liền 78 dấu `=`.
5. Đúng ba dòng trống hoàn toàn giữa hai khối.
6. Dấu `{` mở khối hàm, kiểu và lệnh ở dòng riêng, căn thẳng. `else` hoặc `else if` ở dòng sau `}`.
7. Thân một câu lệnh bỏ ngoặc phải xuống dòng, thụt bốn khoảng trắng.

`@Kn45nb#Testing` đánh dấu logic nút và nội dung vẽ thử. `@Kn45nb#AddLate` ghi việc đánh giá truyền lại OLED 2 khi số giây chưa đổi.

## Cập nhật ngữ cảnh

- [PROJECT](PROJECT.md) mô tả kiến trúc thực tế, [MEMORY](MEMORY.md) lưu kinh nghiệm, [DEVICES](DEVICES.md) lưu thông tin từng máy, [DECISIONS](DECISIONS.md) ghi quyết định và nội dung bị thay thế.
- Đọc lại trước khi ghi, chỉ cập nhật phần thay đổi. Ghi ngày giờ có múi giờ, Device và nguồn xác minh. Nếu hai máy sửa cùng nội dung, giữ cả hai bản và nêu điểm cần đối chiếu. Bảo toàn nội dung người dùng.
- Mỗi lần trạng thái thay đổi, ghi việc đã làm và kiểm chứng vào [PROGRESS](PROGRESS.md), việc còn lại vào [TODO](TODO.md), điểm tiếp tục vào [HANDOFF](HANDOFF.md). Dùng Markdown UTF-8, đường dẫn tương đối và dữ liệu có thể chia sẻ. Loại thông tin xác thực khỏi mọi ghi chú.
- Khi chuyển máy, kiểm tra nhánh, thay đổi chưa commit và phiên bản tài liệu ở cả hai đầu trước khi hợp nhất. Chỉ đồng bộ GitHub theo quyền được cấp.
