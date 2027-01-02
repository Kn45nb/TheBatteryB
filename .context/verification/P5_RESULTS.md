---
id: CTX-TPL-P5-RESULTS-001
title: "P5.6 · Kết quả kiểm chứng V04–V07"
version: "1.1.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T06:57:01+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# P5.6 · Kết quả kiểm chứng V04–V07

## Kết luận

**Đạt nghiệm thu kỹ thuật V04–V07.** Mục 452–453 đã sửa MOVE và thêm năm ca hồi quy. Kiểm tra lại ở 483 trên main sạch tại `6fca9cbc6f164b6861404b3e75b6318904ce8c4c`, Core 0.7.0, trước khi nâng phiên bản. Chạy `core.cmd test --all` bằng runtime đi kèm, PATH chỉ có System32, PYTHONHOME và PYTHONPATH không khả dụng. Kết quả 93/93 hồi quy, V04 10/10, V05 10/10, V06 12/12, V07 14/14. Nguồn và Baseline khớp SHA-256. Đây là bằng chứng cho VER-002. Trạng thái đóng công việc còn phụ thuộc Approval.

| Lượt | Hồi quy | Tích hợp | V05.09 |
| --- | --- | --- | --- |
| 1 · trước sửa | 88/88 | 43/46 | FAILED |
| 2 · sửa dữ liệu thử | 88/88 | 45/46 | FAILED |
| 3 · sửa MOVE | 93/93 | 46/46 | PASSED |
| 483 · kiểm tra lại commit | 93/93 | 46/46 | PASSED |

### SHA-256 sau sửa

- Lượt 3, report.json — 3f5e6902374e9801398d4a08f7c493cdf9609eb5e755d301999e0a962ec9db26
- Lượt 3, tests.txt — 293c27bb54b450ed04bb335774044a3faa9014aedb3d851965a6a49b0cfb02a4
- Mục 483, đối chiếu lúc 2027-01-02T06:50:04+07:00. Cây thử 3821 tệp đã dọn theo 484.
- report.json — 3f5e6902374e9801398d4a08f7c493cdf9609eb5e755d301999e0a962ec9db26
- tests.txt — eb99e91b5060f7872cdcdc0cdeb535ca97f57f82972c96dd2cad71acb98c14a3
- Cây thử — dd7b630173e76585ffc1eb98129235187c0452cfd083fe4e458208a902cea53b
- moves.py — 5a3d904ec093de4756d213f727af7967b836dee636c33d53bef4a150bb4a16fa
- test_moves.py — 2ec2632182a26554ebfd05c0dba5e58abc1025192155373390a64524a417fb42

## Mục 534 · Core 0.8.0 tại local

Đối chiếu lúc 2027-01-02T06:56:26+07:00 trên KN45N-RC14-UD, main 6fca9cb kèm thay đổi P5.7 chưa commit. Runtime Python 3.14.11 kèm repo, PATH chỉ có System32 và hai biến Python trỏ tới đường dẫn không khả dụng. Lệnh `core.cmd test --all` trả 0. Đạt 93/93 hồi quy và 46/46 tích hợp, gồm V04 10/10, V05 10/10, V06 12/12, V07 14/14. Tất cả đầu vào kiểm thử khớp Baseline sau chạy. VER-002 vẫn phản ánh riêng lần kiểm chứng 483.

- SHA-256 report.json — 6207a3af55e1b1af870a91348bae39161b1e07fc423c7b017bfe3a58073e948d
- SHA-256 tests.txt — c54bdba803c0b0711739d27a0538ba0d1e8eb81be7bd47da7f3cecd98152c0d3
- SHA-256 cây thử 3917 tệp — ab757cbc0a4411d0e299de538cc15b84f2c0b59131858cb3c1716387bb109b8a

Doctor xác nhận 37 tệp runtime, 27 Rule và 21 hồ sơ. Kiểm tra Rule với Platform Pico, Code, Lifecycle, Approval, Verification và Q&A đều hợp lệ. Không có xung đột Code. Kiểm tra cấu trúc Approval thành công với danh sách rỗng không cấp quyền đóng công việc. Dữ liệu thử trên một máy, chưa thử đồng bộ nhiều máy thật.

## Lịch sử hai lượt đầu

**Kết luận tại thời điểm đó chưa đạt.** Core 0.7.0, main tại 1937a9e kèm thay đổi local P5.4–P5.6. Trên KN45N-RC14-UD, Windows x64, chạy core.cmd test --all với PATH chỉ có System32, PYTHONHOME và PYTHONPATH trỏ tới ổ không có runtime dự án. Python Embeddable đi kèm chạy được. Hồi quy đạt 88/88 cả hai lượt. Tích hợp từ 43/46 lên 45/46. SHA-256 đầu vào khớp Baseline cả hai lượt.

## Phát hiện trước khi sửa

- V04.06 lần đầu đổi cha hồ sơ đã có lịch sử nên Core từ chối. Tạo hồ sơ con mới ở đúng cha trước khi thử đổi số. Đọc lại xác nhận UID và quan hệ còn nguyên.
- V07.11 đã chặn chu kỳ 0 ngay lượt đầu. Đã sửa kỳ vọng thông báo lỗi schema của override thay cho từ invalid.
- **V05.09 · mức cao**. Trên dữ liệu giả lập, Task có Approval cho UPDATE trên src/a.c, revision r1. Khi MOVE sang Branch khác, UID giữ nguyên và Approval vẫn liên kết. approvals.covers vẫn trả True dù chưa rà phạm vi mới. Chưa có bằng chứng quyền thật bị dùng sai. Tạm dừng MOVE có quyền liên quan. Đề xuất 452–453 chặn MOVE khi Task hoặc Subtask liên quan còn quyền cần rà, kiểm thử lại cả hai cấp rồi chạy toàn bộ.

## Ma trận hai lượt đầu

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
