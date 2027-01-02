---
id: CTX-TPL-INTEGRATION-001
title: "Kiểm thử tích hợp V04–V07"
version: "1.3.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T20:40:42+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Kiểm thử tích hợp V04–V07

Từ gốc repo trên Windows x64, chọn một lệnh cho mỗi lượt. Lệnh đầu chỉ chạy hồi quy.

```powershell
.\core.cmd test
.\core.cmd test --integration V05
.\core.cmd test --integration
.\core.cmd test --all
```

Runner cần quyền tạo thư mục bên cạnh repo với hậu tố `-P5-verify`. Nếu đường dẫn đã tồn tại, dừng và kiểm tra nguồn gốc. Không ghi đè. Baseline chứa đầu vào chọn lọc. Device-A, Device-B và Integrated dành cho bản sao và ca thử. Dữ liệu tổng hợp không được nhập vào hồ sơ chính thức. Không sao chép .git, SDK hoặc firmware.

Đọc Results/report.json để kiểm tra expected, passed, cases, intact và SHA-256 đầu vào. Tra Results/tests.txt khi lỗi. Lệnh trả mã khác 0 khi thất bại. Lưu bằng chứng và kiểm tra lại đường dẫn, nội dung phát sinh và liên kết trước khi dọn thư mục thử đã được phép. Runner không tự xóa dữ liệu. Lượt mới cần đường dẫn trống chưa tồn tại.

Xem [ma trận](../../../../.context/verification/P5_ACCEPTANCE.md). Mô phỏng trên một máy chưa kiểm tra đồng thời hai Git client.

`core.cmd test --integration ApprovalFlow` chạy 4 ca về quyền trực tiếp, ghi dở, thay đổi tài nguyên và thu hồi. `--all` gồm 46 ca V04–V07 và 4 ca này.

`core.cmd test --integration SSOT` kiểm tra sinh lại, từ chối ghi, gián đoạn, thay đổi đồng thời và sửa tay trong bốn ca độc lập. Tổng cộng 54 ca khi chạy `--all`.

`core.cmd test --integration Context` chạy 5 ca trên bản sao, mô phỏng Git và Device ngoại tuyến. `--all` gồm 59 ca tích hợp. Không sao chép .git hoặc Cache của checkout chính.
