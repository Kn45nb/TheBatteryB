---
id: CTX-TPL-P5-ACCEPTANCE-001
title: "Ma trận nghiệm thu P5.6"
version: "1.1.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T06:57:01+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Ma trận nghiệm thu P5.6

Theo [STD-Q26](../decisions/ADR-0022.md), mỗi dòng tương ứng một phương thức test_NN trong test_vXX.py. Xem [cách chạy](../../.core/scripts/tests/integration/README.md). V04 có 10 ca, V05 có 10, V06 có 12 và V07 có 14. Ca bị bỏ qua hoặc lỗi đều không đạt.

| Ca | Điều kiện cần kiểm tra |
| --- | --- |
| V04.01 | Giữ hai UID khi trùng Code offline |
| V04.02 | Hai hồ sơ provisional có UID riêng |
| V04.03 | Confirmed giữ Code trước provisional |
| V04.04 | Hai confirmed cần phân xử |
| V04.05 | Cùng UID khác nội dung cần rà soát |
| V04.06 | Đổi số trên đĩa giữ liên kết con và lịch sử |
| V04.07 | Từ chối đề xuất cũ khi dữ liệu đổi |
| V04.08 | Phát hiện ghi dở và kiểm tra sau phục hồi từ bản sao |
| V04.09 | Không cấp lại Code đã dùng |
| V04.10 | Đảo thứ tự đầu vào vẫn cùng kết quả |
| V05.01 | Đổi tên Git trong hồ sơ giữ UID |
| V05.02 | Chuyển Task giữ Code còn trống |
| V05.03 | Chuyển Task trùng Code phải đổi số |
| V05.04 | Chuyển Subtask giữ Session |
| V05.05 | Chặn tài nguyên bị loại trừ |
| V05.06 | Chặn Device sai |
| V05.07 | Chặn tự phụ thuộc |
| V05.08 | Chặn vòng gián tiếp |
| V05.09 | Không cho dùng lại Approval qua MOVE khi chưa rà phạm vi |
| V05.10 | Đọc lại đường dẫn từ UID sau ghi |
| V06.01 | Chặn Subtask cấp hai |
| V06.02 | Chặn cha Session sai |
| V06.03 | Chặn Device chưa được giao |
| V06.04 | Từ chối quyền hết hạn |
| V06.05 | Từ chối quyền đã thu hồi |
| V06.06 | Từ chối quyền sai Device |
| V06.07 | Từ chối quyền sai tài nguyên |
| V06.08 | Duyệt thiết kế không cấp quyền thực thi |
| V06.09 | Loại bằng chứng khác revision |
| V06.10 | Chặn đóng thiếu điều kiện |
| V06.11 | Mở lại cần lý do, lịch sử và đánh giá lại |
| V06.12 | Chặn giá trị ngoài Policy |
| V07.01 | Tách bốn phạm vi Q&A |
| V07.02 | Session quy về phạm vi công việc |
| V07.03 | Device không có bộ đếm riêng |
| V07.04 | Từ 9 lên 11 vẫn nhắc mốc 10 và theo dõi xử lý |
| V07.05 | Bảo toàn nhiều mốc bị vượt |
| V07.06 | Sửa câu trả lời không tăng đếm |
| V07.07 | Đổi Code giữ UID và số đếm |
| V07.08 | Trùng tiêu đề cần rà soát |
| V07.09 | Gộp câu không đếm hai lần |
| V07.10 | Đổi chu kỳ xuống 5 |
| V07.11 | Từ chối chu kỳ 0 |
| V07.12 | Cập nhật sớm không làm lệch mốc |
| V07.13 | Chặn hoàn thành thiếu bằng chứng |
| V07.14 | Đối chiếu hồ sơ và bộ đếm nguồn với Baseline |

Đối chiếu [kết quả từng lượt](P5_RESULTS.md). V04.08 kiểm tra phục hồi chủ động. V05.01 chỉ đổi metadata. V06 kiểm tra trong phạm vi API của Core.

## Kết quả sau sửa

Mục 483 tại `6fca9cb` đạt 93/93 hồi quy và đủ 46/46 dòng trên, kể cả V05.09. MOVE bị chặn khi có Approval hiệu lực APPROVED hoặc PENDING trên phạm vi chuyển. Xem [các lượt chạy và SHA-256](P5_RESULTS.md). V08–V12 nằm ngoài bộ này.

Mục 534 trên Core 0.8.0 tại local đạt lại 93/93 hồi quy và 46/46 tích hợp. Cả 46 ca trong bảng đều PASSED. Không thay đổi tiêu chí giữa hai lần kiểm chứng.
