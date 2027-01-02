---
id: CTX-TPL-P584-RESULTS
title: "P5.8.4 · Kiểm chứng Adaptive Context"
version: "1.0.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T20:44:38+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# P5.8.4 · Kiểm chứng Adaptive Context

Đầu vào main aec55fb. [STD-Q36](../decisions/ADR-0032.md) · [SUB-007](../records/subtasks/01a2d6a4-d066-763b-bb05-f77552763518.yaml) · [VER-001](../records/verifications/01a2d6a4-d067-712a-ba03-748078c895ed.yaml).

`core.cmd test --all` đạt 180/180 hồi quy và 59/59 tích hợp. Mô phỏng nhánh, Device và đổi HEAD trên một máy. Đã thử thay đổi chưa commit, thiếu nguồn, Cache mất hoặc hỏng và ngân sách rất nhỏ. Đầu vào khớp bản sao. SHA-256 báo cáo trước chuyển đổi là `2b7678a9599183a0f3aeb0ab63f404e89c159dbca1713af548cf7340612df371`.

## So sánh cùng phạm vi

Bản thử Device-A trước khi ghi Q-036, SUB-006, Git mô phỏng từ trạng thái checkout. Cả ba lượt trả 26 nguồn. Extended giữ toàn văn PROGRESS và MEMORY. Cột đọc tính các lượt đọc của rules.read và sources.read, kể cả lặp. Không gồm Git, Python và các thao tác hệ thống khác.

| Chế độ | Tệp đọc | Byte đọc | Byte JSON gửi AI | ms |
| --- | ---: | ---: | ---: | ---: |
| Extended | 138 | 385132 | 107706 | 2887,07 |
| Adaptive lạnh | 138 | 385132 | 80732 | 2184,73 |
| Adaptive có Cache | 139 | 388331 | 80732 | 2198,32 |

Gói nhỏ hơn 25,0%. Chưa đo token. Cache thêm một lần đọc và chưa chứng minh tăng tốc vì Core vẫn xác thực nguồn chính. Mỗi chế độ đo một lượt, thời gian chỉ để tham khảo. Không dùng số byte này làm giới hạn cứng.

## Checkout chính sau chuyển đổi

`core.cmd context --measure --subtask SUB-007` trả 26 nguồn mỗi lượt, Git đọc trực tiếp. Extended 109706 byte JSON, 3446,58 ms. Adaptive lạnh 82496 byte, 3560,06 ms. Adaptive có Cache 82496 byte, 3039,02 ms. Mức giảm gói là 24,8%. Hai lượt đầu đọc 398121 byte từ 148 tệp, lượt có Cache đọc 405283 byte từ 149 tệp.

Nạp thêm ADR-0026, Platform và lịch sử P5.8.3 trả đủ năm lớp. Khi nhiều Subtask phù hợp, `--resume` báo CONFLICT để User chọn rõ phạm vi.
