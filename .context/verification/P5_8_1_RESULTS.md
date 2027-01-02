---
id: CTX-TPL-P581-RESULTS-001
title: "P5.8.1 · Kết quả Profile Engine"
version: "1.0.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T07:40:40+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# P5.8.1 · Kết quả Profile Engine

## Kết luận

[STD-Q33](../decisions/ADR-0029.md) chọn C/C, duyệt 536–592. Trên main tại 204bb42 kèm thay đổi local, KN45N-RC14-UD chạy `core.cmd test --all` với PATH chỉ có System32, PYTHONHOME và PYTHONPATH trỏ đến đường dẫn không khả dụng. Core 0.8.0 dùng Python 3.14.11 trong repo. Tất cả lượt dưới đây đều khớp SHA-256 đầu vào với Baseline.

| Kiểm tra | Kết quả |
| --- | --- |
| Hồi quy trên cả hai schema | 93 ca trước P5.8.1 và 36 ca mới đều đạt trên bản cuối |
| Tích hợp | V04 10/10, V05 10/10, V06 12/12, V07 14/14 |
| [Profile](../architecture/PROFILE_SYSTEM.md) | 6 UUIDv7, 12 khóa Management và 13 khóa Autonomy |
| Ma trận | ESSENTIAL, STANDARD, ADVANCED × MANUAL, ASSISTED, DELEGATED × BASIC, COORDINATED. Đạt 18/18 ca phân giải, đã tính trong hồi quy |
| Phân quyền | Ghi Context EXPLICIT do RUL-005, Git riêng theo RUL-007, không tự cấp Approval. Cả 9 cấu hình COORDINATED báo chưa hỗ trợ Claim |
| Chuyển đổi | 0.5.0 đọc LEGACY. Lập kế hoạch không ghi. 0.9.0 chọn ADVANCED và ASSISTED, giữ BASIC. Mẫu khởi tạo dùng STANDARD và ASSISTED |
| Liên kết | [SUB-004](../records/subtasks/01a2d3d4-e9c5-712b-909c-c30bc35abdcb.yaml) · [SES-001](../records/sessions/01a2d3d4-e9c5-712b-909c-c30da55e2779.yaml) · [VER-001](../records/verifications/01a2d3d4-e9c5-712b-909c-c31296d35f57.yaml) |

## Nhận diện dữ liệu

- PROJECT.yaml trước chuyển đổi — 12e448015ca25b4e084f8836aa95cafb41309cbdca7cdcd1b74434d2f8324c2f
- PROJECT.yaml sau chuyển đổi — 43bbd2416021d0d56e3b8f669f685ab1dac9c1993b9025da0520cf541c210d69
- Giữ UID, Code, Platform, created_at và Q&A. Thay schema_version, updated_at và thêm hai tham chiếu. Chỉ chuyển Template gốc.
- Lượt đầu có 128 ca hồi quy. Bổ sung kiểm tra chặn UID Profile trùng Event và hồ sơ phụ trợ rồi chạy lại cả hai schema. VER-001 của SUB-004 tham chiếu cặp lượt 129 + 46 dưới đây.

### Thử ban đầu trên 0.5.0

- Đối chiếu lúc 2027-01-02T07:34:06+07:00. Đạt 128/128 hồi quy, 46/46 tích hợp. Mã thoát 0.
- report.json — 43337e48c3768a999fedf5de9f8586568538ecca9d01ca1c0e63725d277bfd7b
- tests.txt — 4bfdde7193c5c3a85410849706283c64ae22732001298417d26daebee5d6201b
- Cây thử 4573 tệp — 896dd2677b8f2ab14eea118ca2cfab72bd3962e17c7624d2f6b5e9797e8dc2da
- profiles.py — bb3e93f4f0a7ebc8375228ea72d2263bf531b5ce770bed77a69d6ebbece5af62

### Bản cuối trên 0.5.0

- Đối chiếu lúc 2027-01-02T07:35:19+07:00. Đạt 129/129 hồi quy, 46/46 tích hợp. Mã thoát 0.
- report.json — f0eb6a6b7de9023ee657473c2468ddae3c858b32398d217d3bf39fc6aca50a59
- tests.txt — c519b8e077b04c5a38a379d1390f6767073562a7b511505e40d22a50ed0b5d5c
- Cây thử 4573 tệp — 8a6577c59774473f57917e7f1d00ff2d60bdd75b336bda53e3be3727acc4bfac
- profiles.py — b9b3892a0c57daf13eb9ef23f9ad6cbde218d8cbb907008fe645c033b46b3fc6

### Bản cuối trên 0.9.0

- Đối chiếu lúc 2027-01-02T07:37:03+07:00. Đạt 129/129 hồi quy, 46/46 tích hợp. Mã thoát 0.
- report.json — 0ddf8c0cbc6d70751666acab4969c3ec8cb33e750f4835c7731dd5e33527ee9a
- tests.txt — b9b462c3ef74679ad3836d3ca9ec3f3991e6080bf955265db6b3ed1da2f297bc
- Cây thử 4637 tệp — 7d1c40006ba05d9ec4b551c60a2b5be01970a11dc2bff7e7bd33e7df55aa7543
- profiles.py — b9b3892a0c57daf13eb9ef23f9ad6cbde218d8cbb907008fe645c033b46b3fc6

### Lượt cuối cùng sau khi ghi hồ sơ và bàn giao

- Đối chiếu lúc 2027-01-02T07:40:09+07:00. Đạt 129/129 hồi quy, 46/46 tích hợp. Mã thoát 0.
- report.json — 654bba42b61fecbc1a156a66cff3709370d50c2c851897e13f69ad54c42efdfe
- tests.txt — c9732a03823a7f6654c02f1bde3b0c04c181684dd2d5ceb67341cfadd687e95a
- Cây thử 4677 tệp — db8ae84d3b7a5eea64d45c1f0777cb4eb3a9b4394ac56133bf47f536d84b8353
- profiles.py — b9b3892a0c57daf13eb9ef23f9ad6cbde218d8cbb907008fe645c033b46b3fc6

## Đối chiếu mục 592

- Đã kiểm tra bảy chế độ CLI trước và sau chuyển đổi. Chạy lại kế hoạch ADVANCED + ASSISTED cho Project đã chuyển cho kết quả before bằng after.
- 84 UID cũ giữ nguyên, thêm 6 Profile và 10 UID nghiệp vụ. Tổng 100 UID riêng biệt. Có 25 hồ sơ, 25 Code Event, không có xung đột Code. Project 33 câu, đã rà mốc 30, còn 7 đến 40.
- Rule với Pico, Record, Code, Lifecycle, Approval, Verification và Checkpoint hợp lệ. SUB-004 còn chờ Approval để đóng. Không cấp quyền do chọn Profile.
- Kiểm tra 60 tài liệu và 684 liên kết, git diff --check đạt. 50 tệp gồm 28 mới và 22 cập nhật. Đối chiếu SHA-256 phần ngoài phạm vi duyệt khớp mốc đầu vào. Chưa stage, commit hoặc push.

## Giới hạn

Các lượt tích hợp mô phỏng hai Device trên một máy, không đồng bộ Git thật, không thử bo. P5.8.1 kiểm tra lựa chọn và giới hạn, chưa triển khai ủy quyền mới, automation, Claim hoặc toàn bộ [P5.9](../architecture/P5_9_ACCEPTANCE.md). Giữ bằng chứng thất bại cũ của SUB-003. Không tạo Approval hồi tố.
