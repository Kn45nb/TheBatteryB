---
id: CTX-CORE-WORKFLOW-001
title: "Quy trình làm việc"
version: "1.4.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T20:44:38+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Quy trình làm việc

## Mục đích phiên

Xác định mục tiêu từ yêu cầu và checkout. Khi tiếp tục dự án, dùng bàn giao và quyền của chính dự án đó. Khi tạo dự án con, xác nhận tên, thư mục, mục tiêu và Platform. Phân loại tài nguyên và trình duyệt từng tệp. Không sao chép phê duyệt, trạng thái, lịch sử câu hỏi hoặc kết quả build của dự án gốc. Không tự đặt lại Context chỉ vì vừa clone.

## Khởi động phiên

1. Nếu Project đã kích hoạt Adaptive Context, đọc đủ nguồn bắt buộc theo INDEX và phạm vi. Khi chưa kích hoạt hoặc Resolver lỗi, đọc lần lượt AGENTS → INDEX → PROJECT → WORKFLOW → PROGRESS → HANDOFF theo hướng dẫn khởi động. Khi đến đây, tiếp tục từ PROGRESS rồi HANDOFF. Tra nguồn hiện hành theo INDEX.
2. Xác định gốc dự án và Device. Kiểm tra `git status --short --branch`, `git log -1 --oneline` và thay đổi liên quan. Đối chiếu với mốc bàn giao. Ghi rõ bằng chứng nào chỉ có ở local.
3. Theo bảng điều hướng để đọc phần chuyên môn. Đối chiếu yêu cầu mới nhất, quyết định đã duyệt và mã thực tế. Khi các nguồn khác nhau, xác định mốc và phạm vi của từng nguồn trước khi kết luận.

## Q&A và xác định kết quả

Áp dụng Q&A cho mọi nhiệm vụ. Tận dụng câu trả lời và phê duyệt đã có. Xác định mục tiêu, sản phẩm cần giao, phạm vi, ràng buộc và cách kiểm chứng. Tự xử lý chi tiết thông thường trong phạm vi đã duyệt. Chỉ hỏi thêm khi câu trả lời ảnh hưởng tới kết quả, quyền hoặc rủi ro.

| Nhiệm vụ | Cách xử lý | Điểm kết thúc |
| --- | --- | --- |
| Đọc, giải thích, rà soát | Đọc nguồn được phép, trả lời kèm bằng chứng và điều còn chưa rõ | Đã giải đáp yêu cầu hoặc chỉ rõ phần thiếu dữ liệu |
| “Ngoài lề”, “thảo luận trước” | Phân tích ở mức thiết kế, dùng bảng hoặc sơ đồ khi hữu ích | Đã trình phương án và câu hỏi cần chốt |
| Thiết kế mới | Thảo luận → kết luận → viết code. Chờ xác nhận khi chuyển bước | Đã hoàn thành bước được duyệt |
| Thực thi thay đổi | Xác định nhóm chức năng hoặc tệp được duyệt, thực hiện và kiểm chứng | Đã đối chiếu từng kết quả với tiêu chí hoàn thành |

## Cập nhật sau mỗi 10 câu thảo luận

Đếm riêng cho Project, Branch, Task và Subtask. Session tiếp tục đúng phạm vi khi đổi Device. Chu kỳ mặc định 10 câu thuộc `CONFIGURABLE`. Với chu kỳ này, rà và trình cập nhật sau câu 10, 20, 30… trước khi đi tiếp. Dùng quyết định mới nhất. Giải thích, đổi lựa chọn cùng câu hoặc chuyển máy không tăng số.

Ở mỗi mốc, xác định phần còn thiếu, trình riêng từng tệp và ghi phần được duyệt theo [quy trình bàn giao](#hoàn-thành-và-bàn-giao). Ghi rõ phạm vi, câu cuối đã lưu, câu tiếp theo và phần chờ duyệt. Cập nhật sớm không đổi mốc định kỳ. Lịch này không tự cấp quyền ghi hoặc đồng bộ Git.

## Phân tích và phê duyệt

- Đánh giá các phương án khả thi theo 12 nguyên tắc kỹ thuật. Nêu chi phí, hiệu năng, độ phức tạp, rủi ro, khả năng mở rộng và bảo trì ở mức phù hợp. Khi lợi ích dài hạn đòi hỏi thêm chi phí đáng kể, trình các hướng và lý do khuyến nghị để người dùng chọn.
- Khi chốt thiết kế, ghi rõ trong hội thoại hành vi đã thống nhất, trường hợp biên, giả định và điểm còn mở. Phân biệt quyết định về thiết kế với quyền ghi tệp, chạy công cụ hoặc thao tác trên thiết bị.
- Theo quy trình duyệt, trình mã đề xuất, quyền, đích, thay đổi, ảnh hưởng và kết quả dự kiến. Tóm tắt mặc định. Trình chi tiết với quyết định quan trọng, phức tạp hoặc khi được yêu cầu.
- Duyệt từng nhóm mã cùng chức năng, nêu rõ danh sách tệp. Duyệt riêng từng tệp `AGENTS.md` và `.context/`, kể cả metadata, liên kết và nhật ký. “Xem chi tiết” giữ đề xuất ở trạng thái chờ. Khi đã duyệt, thực hiện đúng phần đó.

## Thực thi và kiểm chứng

1. Kiểm tra phạm vi tài nguyên, quyền hành động và mức nhạy cảm. Đọc lại đích ngay trước khi ghi. Khi tạo mới, kiểm tra đường dẫn cha và xác nhận đích vẫn chưa tồn tại.
2. Thực hiện phần đã duyệt. Bảo toàn thay đổi của người dùng và các Device khác. Khi có xung đột, giữ cả hai phiên bản tại chỗ, nêu khác biệt và chờ quyết định cho phần đó.
3. Kiểm tra diff và tệp mới. Đối chiếu hành vi với mục tiêu, trường hợp biên và các thành phần phụ thuộc. Chọn phép kiểm chứng đúng loại sản phẩm.

| Sản phẩm | Bằng chứng cần đối chiếu |
| --- | --- |
| Tài liệu | Nội dung đã duyệt, metadata, đường dẫn, heading, tính nhất quán và phạm vi tệp |
| Mã hoặc module | Luồng gọi thực tế, build, test liên quan, hành vi lỗi và tương thích với caller |
| Firmware | Phân biệt tính toán, lịch dự kiến, bản build và số đo trên bo. Chỉ kiểm thử thiết bị khi có quyền tương ứng. |

4. Nếu kiểm tra thất bại, xác định nguyên nhân, sửa trong phạm vi còn hiệu lực rồi chạy lại phép kiểm tra liên quan. Quyền nhóm mã chỉ bao gồm các vòng sửa, build và test đã duyệt trong nhóm. Giữ tiêu chí đã chốt. Khi thiếu quyền, thiết bị hoặc dữ liệu, ghi rõ phần chưa kiểm chứng và tiếp tục phần độc lập.

## Thay đổi yêu cầu, lỗi và tạm dừng

| Tình huống | Xử lý |
| --- | --- |
| Người dùng bổ sung yêu cầu | Đối chiếu với mục tiêu đang làm. Nêu ảnh hưởng tới thiết kế, tệp và tiêu chí. Trình lại phần thay đổi cần duyệt. |
| Lỗi ngoài phạm vi | Báo bằng chứng, ảnh hưởng và đề xuất ghi nhận. Chờ duyệt trước khi sửa hoặc ghi tài liệu. |
| Có dấu hiệu lộ dữ liệu | Dừng phần có nguy cơ phát tán và theo quy trình sự cố. |
| Người dùng tạm dừng hoặc thu hồi quyền | Dừng tại điểm an toàn gần nhất theo vòng đời quyền. Báo phần đã làm, đang dở, chưa làm và thao tác còn chạy. Hoàn tác cần quyền tương ứng. |
| Tiếp tục sau gián đoạn | Đọc lại trạng thái thực tế, kiểm tra phần đã ghi và kết quả trước đó. Xác định bước tiếp theo để tránh lặp thao tác có tác dụng phụ. |

Khi mở phiên mới hoặc chuyển máy, áp dụng lại thời hạn quyền. T1–T4 hết hiệu lực. Chỉ kế thừa T5 đã được ghi nhận cho dự án. Chính sách chung áp dụng trên mọi Device.

## Hoàn thành và bàn giao

Đối chiếu từng sản phẩm với yêu cầu, định dạng, phạm vi và tiêu chí đã duyệt. Báo kết quả chính trước, tiếp đến là bằng chứng, giả định, phần chưa đạt hoặc chưa kiểm chứng và lý do. Phân biệt thay đổi local, commit và trạng thái remote đã xác minh. Mỗi bước Git tuân theo quyền Git và GitHub.

Sau mỗi nhiệm vụ thay đổi trạng thái, kể cả khi chỉ chốt quyết định, trình duyệt **riêng từng tệp** liên quan theo quy trình bàn giao.

| Nguồn | Nội dung đề xuất cập nhật |
| --- | --- |
| PROGRESS | Kết quả, phạm vi kiểm chứng, thời điểm và Device |
| TODO | Việc đã xong, việc còn mở, phụ thuộc và câu hỏi cần quyết định |
| HANDOFF | Điểm dừng, bước tiếp theo, tệp cần đọc và giới hạn cần giữ |
| Tài liệu chuyên môn hoặc ADR | Quyết định quan trọng, căn cứ, hệ quả và liên kết tới nội dung bị thay thế |

Trong lúc chờ duyệt, nêu các cập nhật còn thiếu trong hội thoại. Gợi ý `Context Update` khi chốt quyết định, `Context Handoff` khi chuyển phiên và `Context Resume` khi tiếp tục. Dùng INDEX để xác định đường dẫn hiện hành trước mỗi lần cập nhật.

## Hybrid ID

| Code | Key | Policy |
| --- | --- | --- |
| [RUL-011](RULES.yaml) | workflow.qa_interval | CONFIGURABLE |
| [RUL-012](RULES.yaml) | workflow.qa_scopes | EXTEND_ONLY |
| [RUL-013](RULES.yaml) | workflow.design_before_implementation | LOCKED |
| [RUL-014](RULES.yaml) | workflow.subtask_nesting | LOCKED |

## Lifecycle

| Code | Key | Policy |
| --- | --- | --- |
| [RUL-022](RULES.yaml) | workflow.status_values | EXTEND_ONLY |
| [RUL-023](RULES.yaml) | workflow.phase_values | EXTEND_ONLY |
| [RUL-024](RULES.yaml) | workflow.verification_values | EXTEND_ONLY |
| [RUL-027](RULES.yaml) | workflow.require_completion_checks | LOCKED |

Status và Phase độc lập. PAUSED và BLOCKED giữ Phase, ghi lý do và điều kiện tiếp tục. Khi mở lại phải ghi lý do, rà quyền và đánh dấu kết quả bị ảnh hưởng. Chỉ đóng khi đạt tiêu chí, đã xử lý công việc con bắt buộc, phụ thuộc, bằng chứng phê duyệt và kiểm chứng cần thiết, xung đột và bàn giao. Giá trị mở rộng không tự có nghĩa PASSED hay COMPLETED.

Bộ đếm dùng RUL-011 và RUL-012. Cộng baseline đã đối chiếu với số UID câu hỏi đã kết luận của đúng phạm vi. Mỗi UID được tính một lần. Đổi Code, sửa đáp án hoặc đổi Session không làm tăng tổng. Nếu còn nghi trùng, chờ xác nhận gộp. Khi tổng vượt mốc sau đồng bộ, trình mọi mốc còn thiếu theo thứ tự. Cập nhật sớm không dịch chu kỳ.

## Đối chiếu lịch sử

| Code | Key | Policy |
| --- | --- | --- |
| [RUL-030](RULES.yaml) | workflow.separate_historical_acceptance | LOCKED |

Tách xác nhận kết quả cũ khỏi quyền thực thi. Không dựng lại Approval, bỏ kiểm chứng thất bại hoặc tự đóng công việc.

## Adaptive Context

| Code | Key | Policy |
| --- | --- | --- |
| [RUL-033](RULES.yaml) | workflow.context_mandatory | LOCKED |
| [RUL-034](RULES.yaml) | workflow.context_provenance | LOCKED |
| [RUL-035](RULES.yaml) | workflow.cache_no_authority | LOCKED |

Giữ nguồn bắt buộc khi chia trang. Truy được nguồn và revision. Cache không cấp quyền. Nếu thiếu dữ liệu, dừng phần phụ thuộc và đối chiếu thủ công.
