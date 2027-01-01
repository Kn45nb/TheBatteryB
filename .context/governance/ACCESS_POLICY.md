---
id: CTX-TBB-ACCESS-001
title: "Phạm vi truy cập Template_Project_Kn45nb"
version: "1.3.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T21:02:27+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Phạm vi truy cập Template_Project_Kn45nb

## Xác định gốc dự án

Đối chiếu thư mục người dùng mở với `git rev-parse --show-toplevel` và [AGENTS.md](../../AGENTS.md). Dùng đường dẫn tương đối từ gốc checkout. Kiểm tra đường dẫn thực của nguồn, đích và thư mục cha hiện hữu gần nhất trước khi tạo mới. Kiểm tra cả `..`, liên kết tượng trưng, junction, submodule và đường dẫn do script tạo. Nếu đích vượt phạm vi hoặc chưa xác định được, dừng phần phụ thuộc và xin duyệt mở rộng.

| Tài nguyên | Phạm vi |
| --- | --- |
| `AGENTS.md`, `.context/` | Đọc theo [chỉ mục](../INDEX.md). Trình duyệt từng tệp trước khi ghi, kể cả tạo mới. |
| `TheBatteryB.c`, `LIB/`, `CMakeLists.txt`, `pico_sdk_import.cmake`, `blink.pio`, `.vscode/`, `.map` | Mã và cấu hình Extension RBP cũ nằm ở gốc repo. Chỉ được đọc `TheBatteryB.c` chứa `main()` để tham khảo. Đọc thêm, sửa, di chuyển hoặc xóa tài nguyên cũ cần duyệt riêng. |
| [Manifest](../../PLATFORM_MANIFEST.md) | Dùng để phân loại trước khi trình duyệt. Nhãn tài nguyên không cấp quyền đọc hoặc sửa. |
| `README.md`, `LICENSE` và tài liệu thường | Đọc phần liên quan, đối chiếu với mã và phiên bản hiện hành. |
| Mã mới, SDK, công cụ, cấu hình và sản phẩm build | Xác định đường dẫn và quyền cần thiết trước khi tạo hay thay đổi. Không tự chạy script vừa đọc. |
| `.git/` | Tra cứu qua Git theo [PERMISSIONS.md](PERMISSIONS.md). Không sửa trực tiếp dữ liệu nội bộ. |

## Ngoài checkout

Bản Template gốc, dự án con và RBP_PicoW là các checkout độc lập. Việc clone hoặc đổi tên không mở rộng phạm vi truy cập. Trước khi truy cập dự án khác, xác định mục đích, đường dẫn, tài liệu và thời hạn được duyệt. Ưu tiên Context tái sử dụng, giao diện công khai, đầu vào và đầu ra. Đọc sâu mã nội bộ hoặc sao chép tài nguyên cần phạm vi tương ứng.

Công cụ trong thư mục người dùng, thiết bị, dịch vụ mạng và kho từ xa có phạm vi riêng. Không suy ra quyền từ khả năng truy cập của tài khoản. Áp dụng đồng thời [SECURITY.md](SECURITY.md) và giới hạn của môi trường. Các quy tắc này hướng dẫn trợ lý, không thay đổi quyền hệ thống tệp.
