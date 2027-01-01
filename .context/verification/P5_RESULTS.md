---
id: CTX-TPL-P5-RESULTS-001
title: "P5.6 · Kết quả kiểm chứng V04–V07"
version: "1.0.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T00:31:52+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# P5.6 · Kết quả kiểm chứng V04–V07

## Kết luận

**Chưa nghiệm thu.** Core 0.7.0, main tại 1937a9e kèm thay đổi local P5.4–P5.6. Trên KN45N-RC14-UD, Windows x64, chạy core.cmd test --all với PATH chỉ có System32, PYTHONHOME và PYTHONPATH trỏ tới ổ không có runtime dự án. Python Embeddable đi kèm chạy được. Hồi quy đạt 88/88 cả hai lượt. Tích hợp từ 43/46 lên 45/46. SHA-256 đầu vào khớp Baseline cả hai lượt.

## Phát hiện

- V04.06 lần đầu đổi cha hồ sơ đã có lịch sử nên Core từ chối. Tạo hồ sơ con mới ở đúng cha trước khi thử đổi số. Đọc lại xác nhận UID và quan hệ còn nguyên.
- V07.11 đã chặn chu kỳ 0 ngay lượt đầu. Đã sửa kỳ vọng thông báo lỗi schema của override thay cho từ invalid.
- **V05.09 · mức cao**. Trên dữ liệu giả lập, Task có Approval cho UPDATE trên src/a.c, revision r1. Khi MOVE sang Branch khác, UID giữ nguyên và Approval vẫn liên kết. approvals.covers vẫn trả True dù chưa rà phạm vi mới. Chưa có bằng chứng quyền thật bị dùng sai. Tạm dừng MOVE có quyền liên quan. Đề xuất 452–453 chặn MOVE khi Task hoặc Subtask liên quan còn quyền cần rà, kiểm thử lại cả hai cấp rồi chạy toàn bộ.

## Ma trận thực chạy

Theo [tiêu chí](P5_ACCEPTANCE.md). PASSED là đạt, ERROR là lỗi khi thiết lập hoặc chạy ca, FAILED là sai kỳ vọng.

| Ca | Lượt 1 | Lượt 2 |
| --- | --- | --- |
| V04.01 | PASSED | PASSED |
| V04.02 | PASSED | PASSED |
| V04.03 | PASSED | PASSED |
| V04.04 | PASSED | PASSED |
| V04.05 | PASSED | PASSED |
| V04.06 | ERROR | PASSED |
| V04.07 | PASSED | PASSED |
| V04.08 | PASSED | PASSED |
| V04.09 | PASSED | PASSED |
| V04.10 | PASSED | PASSED |
| V05.01 | PASSED | PASSED |
| V05.02 | PASSED | PASSED |
| V05.03 | PASSED | PASSED |
| V05.04 | PASSED | PASSED |
| V05.05 | PASSED | PASSED |
| V05.06 | PASSED | PASSED |
| V05.07 | PASSED | PASSED |
| V05.08 | PASSED | PASSED |
| V05.09 | FAILED | FAILED |
| V05.10 | PASSED | PASSED |
| V06.01 | PASSED | PASSED |
| V06.02 | PASSED | PASSED |
| V06.03 | PASSED | PASSED |
| V06.04 | PASSED | PASSED |
| V06.05 | PASSED | PASSED |
| V06.06 | PASSED | PASSED |
| V06.07 | PASSED | PASSED |
| V06.08 | PASSED | PASSED |
| V06.09 | PASSED | PASSED |
| V06.10 | PASSED | PASSED |
| V06.11 | PASSED | PASSED |
| V06.12 | PASSED | PASSED |
| V07.01 | PASSED | PASSED |
| V07.02 | PASSED | PASSED |
| V07.03 | PASSED | PASSED |
| V07.04 | PASSED | PASSED |
| V07.05 | PASSED | PASSED |
| V07.06 | PASSED | PASSED |
| V07.07 | PASSED | PASSED |
| V07.08 | PASSED | PASSED |
| V07.09 | PASSED | PASSED |
| V07.10 | PASSED | PASSED |
| V07.11 | FAILED | PASSED |
| V07.12 | PASSED | PASSED |
| V07.13 | PASSED | PASSED |
| V07.14 | PASSED | PASSED |

## Dấu vết

Lưu lại kết quả và SHA-256 tại đây. Các bản sao và log tạm đã dọn sau đối chiếu. Các mã băm nhận diện lần chạy cũ, dữ liệu sinh mới có thể khác.

### Lượt 1

- Cây thử — f2fd322149956866dbbfdaf6fa1b5b2217a71d18707e409e67c447a594bc63c2
- report.json — ac71f5119e894833af9485f73a5174e47ba74cdccb7f3fd4e9993006a3032723
- tests.txt — a9d322eaf5fb29514eb9c22d8f92ca50e2c461fc6324e48935907c6f4cc1f114

### Lượt 2

- Cây thử — 6ef982253c454d125a401e6dbc8ea33fba333b135e2c49a72d078c94ec0b7ca1
- report.json — ed813344799701fea00b405d58fcb2100427ad1b1d0837a7ba2aef9a3db93657
- tests.txt — b4dfbe7b784621c4d3553d2c10557000891bfbc2f9b1537abb8f02f8cd37cd12

## Giới hạn

Mô phỏng hai Device trên cùng máy. Kiểm tra qua API và đọc ghi bản sao, không kiểm soát mọi thao tác ngoài Core. V04.08 phục hồi chủ động. Không chạy Git sync, build, thử bo hoặc V08–V12. Dữ liệu chính thức P5.6 được ghi sau khi thử. Xem [hướng dẫn chạy lại](../../.core/scripts/tests/integration/README.md) và [tổng quan](../architecture/TEMPLATE_OVERVIEW.md).
