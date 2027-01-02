---
id: CTX-TPL-P59-ACCEPTANCE-001
title: "P5.9 · Tiêu chí nghiệm thu chuyển đổi"
version: "1.0.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T06:54:08+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# P5.9 · Tiêu chí nghiệm thu chuyển đổi

**Kế hoạch kiểm thử, chưa chạy.** Đối tượng là bản chuyển đổi P5.8 và dữ liệu tương thích Core 0.7.0, 0.8.0. Xem [kế hoạch chuyển đổi](P5_8_MIGRATION.md). Dùng bản sao riêng, dữ liệu giả lập và quyền kiểm thử được duyệt. Không tạo thay đổi Git trên checkout đang làm việc.

## Điều kiện đầu vào

Ghi phiên bản, mã nguồn hoặc SHA-256, nền tảng, phạm vi phê duyệt, dữ liệu đầu vào và các thay đổi local. Lưu danh sách UID trước chuyển đổi. Lấy kết quả [P5.6](../verification/P5_RESULTS.md) làm mốc hồi quy. Không coi kết quả cũ là bằng chứng cho bản mới.

## Ma trận bắt buộc

| Mã P5.9 | Thử nghiệm | Điều kiện đạt |
| --- | --- | --- |
| 01 | Nạp dữ liệu 0.7.0 và 0.8.0, chạy chuyển đổi hai lần | Không mất UID, quan hệ, lịch sử hoặc quyết định. Lần hai không tạo thêm đối tượng |
| 02 | 3 Management × 3 Autonomy × 2 Sync | Có kết quả cho cả 18 tổ hợp. Tổ hợp không hỗ trợ bị từ chối kèm lý do, không hạ yêu cầu ngầm |
| 03 | Thử thiếu quyền, sai Device, sai phiên bản, quyền hết hạn hoặc vừa thu hồi | Không ghi dữ liệu ngoài phạm vi. Quyền thiết kế không cấp thực thi. Kiểm tra lại ngay trước ghi |
| 04 | Giảm hồ sơ ESSENTIAL và thử đóng việc có rủi ro | Vẫn chặn khi thiếu căn cứ bắt buộc, kể cả Git, phần cứng và nguồn ngoài |
| 05 | Chuyển Task có quyền con, cùng revision có kết quả trái nhau | Không chuyển quyền âm thầm. Bằng chứng cũ vẫn tra được, quyết định đóng tuân chính sách đã duyệt |
| 06 | Sửa AUTHORED, sinh lại GENERATED, sửa tay trong và ngoài vùng HYBRID | Giữ phần biên soạn, phát hiện xung đột trong vùng tự động, sinh lại ổn định |
| 07 | Đổi Task, Device, HEAD, thay đổi chưa commit, Rule hoặc thời hạn quyền | Context cũ mất hiệu lực đúng phạm vi. Mọi kết luận truy được nguồn chính |
| 08 | Mất cache, ngắt mạng, lỗi Resolver hoặc Budget nhỏ | Tái tạo offline hoặc đọc nguồn thủ công. Thiếu điều kiện bắt buộc thì dừng phần phụ thuộc |
| 09 | Ngắt tại từng bước ghi, sửa đồng thời và gửi lại yêu cầu | Phát hiện ghi dở, không ghi đè dữ liệu khác, không trùng UID hoặc Event. Hai lần thử độc lập có hai bằng chứng |
| 10 | Hai Device offline, trùng Code, hai phiên bản cùng UID và Q&A vượt mốc | Không mất hồ sơ, không bỏ qua mốc, không tự xác nhận Claim remote |
| 11 | STANDALONE, LOCAL_GIT, REMOTE_GIT có và mất kết nối, đổi Branch từ client ngoài | Báo đúng giới hạn và trạng thái, không tự commit, push, xóa ref hoặc suy đoán đổi tên |
| 12 | Kiểm tra CLI cũ và mới, runtime độc lập, V04–V07 | Toàn bộ 93 ca hồi quy và 46 ca tích hợp cũ vẫn đạt cùng các ca mới. Đầu vào và tệp ngoài quyền giữ nguyên |
| 13 | Đo nạp Context với cùng yêu cầu và bộ dữ liệu, cache lạnh và nóng | Ghi byte, số nguồn, thời gian, token khi đo được, so sánh với Extended Core. Giữ đủ nguồn bắt buộc, nêu rõ sai lệch với mục tiêu đã duyệt |
| 14 | Thử phục hồi phiên bản trước trên bản sao | Dữ liệu không tương thích bị báo trước. Sau phục hồi, UID và nội dung gốc khớp. Không thay đổi dữ liệu phát sinh ngoài giao dịch |

## Bằng chứng và điều kiện kết thúc

Mỗi ca cần đầu vào, kết quả mong đợi, kết quả thực tế, log đã làm sạch hoặc tham chiếu, revision và Device. Ghi riêng PASSED, FAILED và ca chưa chạy. Trường hợp từ chối đúng dự kiến cần xác nhận không có tác dụng ghi ngoài ý muốn. Không cho qua nếu có mất dữ liệu, tăng quyền ngoài ý muốn, bỏ sót nguồn bắt buộc, lỗi tái hiện hoặc thiếu ca bắt buộc.

Phân biệt mô phỏng và hai máy thật. V08–V12 thuộc [các giai đoạn sau](../management/BACKLOG.md). Trình báo cáo và danh sách giới hạn trước khi xin chuyển P6.
