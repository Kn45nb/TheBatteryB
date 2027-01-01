---
id: CTX-CORE-RUNTIME-001
title: "Python Embeddable cho Windows x64"
version: "1.0.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T22:22:38+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Python Embeddable cho Windows x64

## Dùng sau khi clone

Gói CPython 3.14.11 nằm trong `windows-x64/python/`. Mở PowerShell ở gốc checkout đã xác minh nguồn và chạy các lệnh trong phạm vi được duyệt.

```powershell
.\core.cmd doctor
.\core.cmd rules
.\core.cmd identity --check
.\core.cmd test
```

[Launcher](../../core.cmd) dùng đường dẫn tương đối với chính nó, cờ -I và -B, giữ nguyên python314._pth. Không cần Python hệ thống, pip hoặc tải thêm gói. Không cài thêm thư viện vào thư mục runtime. Lệnh identity chỉ thử trong bộ nhớ. Mã 0 báo thành công. Khi khác 0, đọc lỗi trước khi tiếp tục.

## Kiểm tra toàn vẹn

[RUNTIME.yaml](RUNTIME.yaml) dùng cú pháp JSON của YAML 1.2. Xem URL gốc, SHA-256 của ZIP, kích thước và SHA-256 từng tệp. [Doctor](../scripts/doctor.py) kiểm tra phiên bản, đường dẫn nạp, tập tệp và nội dung. Chỉ LICENSE.txt và python314._pth chấp nhận thêm bản LF đã tính sẵn để hỗ trợ Git đổi xuống dòng. Giữ [giấy phép đi kèm](windows-x64/python/LICENSE.txt).

Doctor chạy bằng chính runtime. Trước khi chạy checkout chưa tin cậy, xác minh nguồn và so sánh với [bản phát hành](https://www.python.org/downloads/release/python-31411/) bằng công cụ độc lập. Nếu thiếu DLL, tệp bị cách ly hoặc sai dấu kiểm, dừng và kiểm tra nguồn, không chuyển ngầm sang Python hệ thống.

## Nâng cấp và khôi phục

1. Đọc [lịch sử Core](../CHANGELOG.md), xác định bản cũ, bản đích, điều kiện phân phối và phạm vi được duyệt. Giữ bản khôi phục đã kiểm chứng.
2. Tải đúng ZIP Embeddable Windows x64 từ Python.org. Kiểm tra SHA-256 trước khi giải nén. Đối chiếu từng tệp, giữ giấy phép và cập nhật manifest cùng ràng buộc phiên bản trong doctor.
3. Thử trên bản sao, chạy bốn lệnh trên và kiểm tra lại các Platform đang dùng. Chỉ cập nhật dự án được duyệt. Khi lỗi, trình khôi phục gói Core đồng bộ từ mốc cũ, giữ dữ liệu Project và các tùy chỉnh.
