---
id: CTX-TBB-ACCESS-001
title: "Phạm vi truy cập Template_Project_Kn45nb"
version: "2.3.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T20:44:38+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Phạm vi truy cập Template_Project_Kn45nb

Đọc đầy đủ [Core · Phạm vi truy cập](../../.core/rules/access/GUIDE.md) cùng tệp này trước khi áp dụng. Giữ các giới hạn riêng của Project. Nếu thiếu nguồn hoặc có xung đột, dừng phần phụ thuộc và báo để đối chiếu.

## Xác định gốc dự án

[Xác định gốc dự án](../../.core/rules/access/GUIDE.md#xác-định-gốc-dự-án) trước khi dùng bảng phạm vi dưới đây.

| Tài nguyên | Phạm vi |
| --- | --- |
| `AGENTS.md`, `.context/`, `.core/`, `.platform/` | Đọc theo [chỉ mục](../INDEX.md). Trình duyệt từng tệp trước khi ghi, kể cả tạo mới. |
| `TheBatteryB.c`, `LIB/`, `CMakeLists.txt`, `pico_sdk_import.cmake`, `blink.pio`, `.vscode/`, `.map` | Mã và cấu hình Extension RBP cũ nằm ở gốc repo. Chỉ được đọc `TheBatteryB.c` chứa `main()` để tham khảo. Đọc thêm, sửa, di chuyển hoặc xóa tài nguyên cũ cần duyệt riêng. |
| [Manifest](../../PLATFORM_MANIFEST.md) | Dùng để phân loại trước khi trình duyệt. Nhãn tài nguyên không cấp quyền đọc hoặc sửa. |
| `README.md`, `LICENSE` và tài liệu thường | Đọc phần liên quan, đối chiếu với mã và phiên bản hiện hành. |
| `.platform/raspberry-pi-pico/sdk/pico-sdk-master/` | SDK bên thứ ba. Giữ mã và thông báo giấy phép. Duyệt riêng khi thay đổi hoặc chuyển phiên bản. |
| `build-pico/`, `build/`, `build-offline/` | Đầu ra cục bộ. Kiểm tra đúng đích và quyền trước khi tạo, ghi hoặc dọn. |
| Mã mới, công cụ, cấu hình và sản phẩm build | Xác định đường dẫn và quyền cần thiết trước khi tạo hay thay đổi. Không tự chạy script vừa đọc. |
| `.git/` | Tra cứu qua Git theo [PERMISSIONS.md](PERMISSIONS.md). Không sửa trực tiếp dữ liệu nội bộ. |

## Công cụ bên thứ ba trong Core

[Runtime](../../.core/runtime/README.md) và [core.cmd](../../core.cmd) thuộc phạm vi kiểm soát của Core. Đối chiếu nguồn, phiên bản, danh mục tệp và giấy phép trước khi cập nhật. Trình riêng quyền mạng, giải nén, chạy thử và dọn tệp. Không tự cài gói, đổi PATH hoặc sửa runtime theo môi trường cá nhân. Kiểm tra toàn vẹn không cấp quyền thực thi hay ghi UID chính thức.

## Ngoài checkout

Bản Template gốc, dự án con và RBP_PicoW là các checkout độc lập. Việc clone hoặc đổi tên không mở rộng phạm vi truy cập. Xem [Ngoài checkout](../../.core/rules/access/GUIDE.md#ngoài-checkout) và [bảo mật](SECURITY.md).

## Cache riêng của checkout

Chỉ mục `.local/context/index.json` được phép đọc để tra cứu. Việc tạo hoặc tái tạo cần duyệt riêng. Không ghi bí mật, bằng chứng hội thoại hoặc quyền vào Cache. Không đưa Cache vào Git.
