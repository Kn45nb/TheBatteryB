---
id: CTX-CONV-WORKFLOW-001
title: "Project Workflow"
version: "2.1.0"
status: Active
owner: Kn45nb
language: vi
category: Conventions
updated_at: "2026-12-29T05:28:57+07:00"
updated_by: Codex
device: "KN45N-B550-ARP"
---

# Quy trình làm việc

Đây là bước 4 của [Extended Core](../INDEX.md#extended-core). Áp dụng cho mọi nhiệm vụ trên mọi Device. AI chủ động phân tích và đề xuất. Kn45nb quyết định các lựa chọn quan trọng và duyệt phạm vi thực thi.

## Khởi động phiên

1. Đọc lần lượt AGENTS → INDEX → PROJECT → WORKFLOW → PROGRESS → HANDOFF theo [hướng dẫn khởi động](../../AGENTS.md#khởi-động-phiên-và-tìm-tài-liệu). Khi đến đây, tiếp tục từ PROGRESS rồi HANDOFF. Tra nguồn hiện hành theo [INDEX](../INDEX.md#ánh-xạ-khi-chuyển-đổi).
2. Xác định [gốc dự án và Device](../governance/ACCESS_POLICY.md#gốc-dự-án-và-chuyển-máy). Kiểm tra `git status --short --branch`, `git log -1 --oneline` và thay đổi liên quan. Đối chiếu với mốc bàn giao. Ghi rõ bằng chứng nào chỉ có ở local.
3. Theo [bảng điều hướng](../INDEX.md#điều-hướng-theo-nhiệm-vụ) để đọc phần chuyên môn. Đối chiếu yêu cầu mới nhất, quyết định đã duyệt và mã thực tế. Khi các nguồn khác nhau, xác định mốc và phạm vi của từng nguồn trước khi kết luận.

## Q&A và xác định kết quả

Áp dụng Q&A cho mọi nhiệm vụ. Tận dụng câu trả lời và phê duyệt đã có. Xác định mục tiêu, sản phẩm cần giao, phạm vi, ràng buộc và cách kiểm chứng. Tự xử lý chi tiết thông thường trong phạm vi đã duyệt. Chỉ hỏi thêm khi câu trả lời ảnh hưởng tới kết quả, quyền hoặc rủi ro.

| Nhiệm vụ | Cách xử lý | Điểm kết thúc |
| --- | --- | --- |
| Đọc, giải thích, rà soát | Đọc nguồn được phép, trả lời kèm bằng chứng và điều còn chưa rõ | Đã giải đáp yêu cầu hoặc chỉ rõ phần thiếu dữ liệu |
| “Ngoài lề”, “thảo luận trước” | Phân tích ở mức thiết kế, dùng bảng hoặc sơ đồ khi hữu ích | Đã trình phương án và câu hỏi cần chốt |
| Thiết kế mới | Thảo luận → kết luận → viết code. Chờ xác nhận khi chuyển bước | Đã hoàn thành bước được duyệt |
| Thực thi thay đổi | Xác định nhóm chức năng hoặc tệp được duyệt, thực hiện và kiểm chứng | Đã đối chiếu từng kết quả với tiêu chí hoàn thành |

## Cập nhật sau mỗi 10 câu thảo luận

Theo yêu cầu của Kn45nb ngày 29/12/2026, cứ hoàn tất 10 câu đánh số thì rà và trình cập nhật Context trước khi đi tiếp (01–10, 11–20, …, 41–50, 51–60). Giữ số câu qua các phiên. Lời giải thích hoặc sửa lựa chọn cùng câu không tăng bộ đếm. Dùng quyết định mới nhất, phân biệt lựa chọn tạm thời và điểm chưa chốt.

Ở mỗi mốc, đối chiếu [tiến độ](../management/PROGRESS.md) với [bàn giao](../HANDOFF.md), bổ sung phần chưa lưu, đề xuất riêng từng tệp và ghi phần được duyệt theo [quy trình bàn giao](#hoàn-thành-và-bàn-giao). Ghi rõ câu cuối đã lưu, câu tiếp theo và phần chờ duyệt. Cập nhật sớm giữa đợt vẫn giữ mốc tròn tiếp theo. Lịch này không tự cấp quyền ghi hoặc đồng bộ Git.

## Phân tích và phê duyệt

- Đánh giá các phương án khả thi theo [12 nguyên tắc kỹ thuật](../../AGENTS.md#nguyên-tắc-kỹ-thuật). Nêu chi phí, hiệu năng, độ phức tạp, rủi ro, khả năng mở rộng và bảo trì ở mức phù hợp. Khi lợi ích dài hạn đòi hỏi thêm chi phí đáng kể, trình các hướng và lý do khuyến nghị để người dùng chọn.
- Khi chốt thiết kế, ghi rõ trong hội thoại hành vi đã thống nhất, trường hợp biên, giả định và điểm còn mở. Phân biệt quyết định về thiết kế với quyền ghi tệp, chạy công cụ hoặc thao tác trên thiết bị.
- Theo [quy trình duyệt](../governance/PERMISSIONS.md#trình-duyệt-và-thực-thi), trình mã đề xuất, quyền, đích, thay đổi, ảnh hưởng và kết quả dự kiến. Tóm tắt mặc định. Trình chi tiết với quyết định quan trọng, phức tạp hoặc khi được yêu cầu.
- Duyệt từng nhóm mã cùng chức năng, nêu rõ danh sách tệp. Duyệt riêng từng tệp `AGENTS.md` và `.context/`, kể cả metadata, liên kết và nhật ký. “Xem chi tiết” giữ đề xuất ở trạng thái chờ. Khi đã duyệt, thực hiện đúng phần đó.

## Thực thi và kiểm chứng

1. Kiểm tra [phạm vi tài nguyên](../governance/ACCESS_POLICY.md#tài-nguyên-trong-checkout), [quyền hành động](../governance/PERMISSIONS.md#quyền-cơ-bản) và [mức nhạy cảm](../governance/SECURITY.md#phân-loại-d0d3). Đọc lại đích ngay trước khi ghi. Khi tạo mới, kiểm tra đường dẫn cha và xác nhận đích vẫn chưa tồn tại.
2. Thực hiện phần đã duyệt. Bảo toàn thay đổi của người dùng và các Device khác. Khi có xung đột, giữ cả hai phiên bản tại chỗ, nêu khác biệt và chờ quyết định cho phần đó.
3. Kiểm tra diff và tệp mới. Đối chiếu hành vi với mục tiêu, trường hợp biên và các thành phần phụ thuộc. Chọn phép kiểm chứng đúng loại sản phẩm.

| Sản phẩm | Bằng chứng cần đối chiếu |
| --- | --- |
| Tài liệu | Nội dung đã duyệt, metadata, đường dẫn, heading, tính nhất quán và phạm vi tệp |
| Mã hoặc module | Luồng gọi thực tế, build, test liên quan, hành vi lỗi và tương thích với caller |
| Firmware | Phân biệt tính toán, lịch dự kiến, bản build và số đo trên bo. Chỉ kiểm thử thiết bị khi có quyền tương ứng. |

4. Nếu kiểm tra thất bại, xác định nguyên nhân, sửa trong phạm vi còn hiệu lực rồi chạy lại phép kiểm tra liên quan. [Quyền nhóm mã](../governance/PERMISSIONS.md#mã-nguồn-build-và-test) bao gồm các vòng sửa, build và test trong nhóm. Giữ tiêu chí đã chốt. Khi thiếu quyền, thiết bị hoặc dữ liệu, ghi rõ phần chưa kiểm chứng và tiếp tục phần độc lập.

## Thay đổi yêu cầu, lỗi và tạm dừng

| Tình huống | Xử lý |
| --- | --- |
| Người dùng bổ sung yêu cầu | Đối chiếu với mục tiêu đang làm. Nêu ảnh hưởng tới thiết kế, tệp và tiêu chí. Trình lại phần thay đổi cần duyệt. |
| Lỗi ngoài phạm vi | Báo bằng chứng, ảnh hưởng và đề xuất ghi nhận. Chờ duyệt trước khi sửa hoặc ghi tài liệu. |
| Có dấu hiệu lộ dữ liệu | Dừng phần có nguy cơ phát tán và theo [quy trình sự cố](../governance/SECURITY.md#xử-lý-sự-cố). |
| Người dùng tạm dừng hoặc thu hồi quyền | Dừng tại điểm an toàn gần nhất theo [vòng đời quyền](../governance/PERMISSIONS.md#vòng-đời-và-thu-hồi). Báo phần đã làm, đang dở, chưa làm và thao tác còn chạy. Hoàn tác cần quyền tương ứng. |
| Tiếp tục sau gián đoạn | Đọc lại trạng thái thực tế, kiểm tra phần đã ghi và kết quả trước đó. Xác định bước tiếp theo để tránh lặp thao tác có tác dụng phụ. |

Khi mở phiên mới hoặc chuyển máy, áp dụng lại [thời hạn quyền](../governance/PERMISSIONS.md#thời-hạn-và-chuyển-máy). T1–T4 hết hiệu lực. Chỉ kế thừa T5 đã được ghi nhận cho dự án. Chính sách chung áp dụng trên mọi Device.

## Hoàn thành và bàn giao

Đối chiếu từng sản phẩm với yêu cầu, định dạng, phạm vi và tiêu chí đã duyệt. Báo kết quả chính trước, tiếp đến là bằng chứng, giả định, phần chưa đạt hoặc chưa kiểm chứng và lý do. Phân biệt thay đổi local, commit và trạng thái remote đã xác minh. Mỗi bước Git tuân theo [quyền Git và GitHub](../governance/PERMISSIONS.md#git-và-github).

Sau mỗi nhiệm vụ thay đổi trạng thái, kể cả khi chỉ chốt quyết định, trình duyệt **riêng từng tệp** liên quan theo [quy trình bàn giao](../../AGENTS.md#cập-nhật-và-bàn-giao).

| Nguồn | Nội dung đề xuất cập nhật |
| --- | --- |
| PROGRESS | Kết quả, phạm vi kiểm chứng, thời điểm và Device |
| [TODO](../management/BACKLOG.md) | Việc đã xong, việc còn mở, phụ thuộc và câu hỏi cần quyết định |
| HANDOFF | Điểm dừng, bước tiếp theo, tệp cần đọc và giới hạn cần giữ |
| Tài liệu chuyên môn hoặc ADR | Quyết định quan trọng, căn cứ, hệ quả và liên kết tới nội dung bị thay thế |

Trong lúc chờ duyệt, nêu các cập nhật còn thiếu trong hội thoại. Gợi ý `Context Update` khi chốt quyết định, `Context Handoff` khi chuyển phiên và `Context Resume` khi tiếp tục. Dùng INDEX để xác định đường dẫn hiện hành trước mỗi lần cập nhật.
