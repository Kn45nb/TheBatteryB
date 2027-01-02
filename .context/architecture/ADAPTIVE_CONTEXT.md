---
id: CTX-TPL-ADAPTIVE-CONTEXT
title: "Nạp Context theo phạm vi"
version: "1.0.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T20:44:38+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Nạp Context theo phạm vi

Từ gốc checkout, chạy `core.cmd context --status` để kiểm tra và `--load` để lấy nội dung. `--explain` liệt kê đường dẫn, ID, dấu vết SHA-256 và lý do chọn. `--validate` kiểm tra gói hiện hành. Các lệnh cần Git trong PATH, chạy offline và không chuyển nhánh.

| Lớp | Cách nạp |
| --- | --- |
| L0 | Luôn đọc AGENTS, INDEX, ba chính sách và GUIDE tương ứng. |
| L1 | Đọc Project, Workflow, Profile, Rule, Git, Device, HANDOFF, tiến độ gần nhất và phần Cách trao đổi. |
| L2 | Thêm `--task TSK-001`, `--subtask SUB-007` hoặc `--session <UID>`. Đối chiếu phân công, phụ thuộc, bằng chứng và trạng thái. |
| L3 | Thêm `--reference coding`, `documentation`, `platform` hoặc `ADR-0026`. Lặp tùy chọn khi cần. Mở mã nguồn theo quyền riêng. |
| L4 | Thêm `--history progress` hoặc tên báo cáo như `--history P5_8_3_RESULTS`. |

Ưu tiên UID hoặc Code do User chọn. AI truyền phạm vi đã xác nhận từ phiên hoặc bàn giao sau khi đối chiếu checkout. `--resume` chỉ suy ra công việc ACTIVE duy nhất phù hợp, `--resource <đường-dẫn>` lọc phân công. Mục trùng hoặc thiếu phải hỏi. Session gần nhất chỉ dùng tham khảo. Không kế thừa quyền hoặc tạo Session. Mở lại nguồn thật trước khi ghi.

Chỉ dùng gói VALID. Với STALE, nạp lại. PARTIAL thiếu nguồn yêu cầu, CONFLICT có xung đột, INVALID là dữ liệu hoặc môi trường không hợp lệ. Nếu lệnh lỗi, đọc [Extended Core](../INDEX.md#extended-core) thủ công. Dừng phần thiếu căn cứ. Khi đổi máy, Task, nhánh, HEAD, dữ liệu, Rule hay thời hạn quyền, chạy lại. Không dùng gói cũ làm giấy phép.

`--budget 65536` là mục tiêu byte mỗi trang. Dùng `--load --page 1` rồi đọc đủ các trang. Một nguồn lớn có thể vượt mục tiêu. Nếu dấu vết thay đổi giữa các trang thì nạp lại từ đầu. `--measure` so cùng phạm vi với bản giữ toàn văn tiến độ và MEMORY. Xem [số đo](../verification/P5_8_4_RESULTS.md).

`--rebuild-cache` chỉ cập nhật `.local/context/index.json` khi được duyệt. Cache không đồng bộ qua Git. Core kiểm tra lại chỉ mục với nguồn thật. Cache MISSING, STALE hoặc INVALID thì dùng nguồn trực tiếp, không tự ghi. Không lưu nội dung, quyền hoặc thông tin xác thực.
