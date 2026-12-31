---
id: CTX-GOV-PERMISSIONS-001
title: "AI Permissions & Authorization"
version: "2.0.1"
status: Active
owner: Kn45nb
language: vi
category: Governance
updated_at: "2026-12-16T20:52:14+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Quyền thao tác của AI

**Phê duyệt 003 + B. Mọi Device trong cùng dự án dùng chung một chính sách quyền.** Tên máy trong metadata cho biết nơi cập nhật tài liệu. Hồ sơ máy phục vụ nhận diện môi trường, không tạo ngoại lệ cấp quyền.

Đọc cùng [AGENTS.md](../../AGENTS.md#quyền-và-phạm-vi) và [INDEX.md](../INDEX.md#điều-hướng-theo-nhiệm-vụ). Tài liệu này quy định quyền hành động. Tra [phạm vi truy cập](ACCESS_POLICY.md) và [bảo vệ dữ liệu](SECURITY.md) trước khi thao tác.

## Nguyên tắc và phạm vi

Kn45nb quyết định phạm vi thực thi. Ưu tiên quyền tối thiểu, phê duyệt rõ ràng, khả năng truy vết, thu hồi và dừng an toàn. Khi chưa xác định được quyền, tạm dừng phần liên quan và làm rõ. Quyền dự án luôn chịu giới hạn của nền tảng, sandbox, hệ điều hành và dịch vụ.

Trước mỗi hành động, xác định trợ lý thực hiện, dự án, tài nguyên hoặc đường dẫn tương đối, mục đích, tác động, thời hạn, giới hạn và phê duyệt tương ứng. Dùng Device để truy vết và kiểm tra khả năng thực thi. Chỉ thao tác trong checkout đã xác định. Muốn truy cập bên ngoài, trình mục đích và đích cụ thể để xin phép.

## Quyền cơ bản

| ID | Quyền | Áp dụng |
| --- | --- | --- |
| PER-001 | READ (R) | Tự đọc, tìm kiếm và phân tích dữ liệu liên quan trong phạm vi dự án. Dữ liệu nhạy cảm cần xin phép riêng. |
| PER-002 | ADD (A) | Duyệt trước khi tạo tệp, thư mục, module, tài liệu, branch hoặc tài nguyên mới. |
| PER-003 | UPDATE (U) | Duyệt trước khi sửa nội dung, cấu hình, trạng thái Git hoặc ghi đè dữ liệu. |
| PER-004 | DELETE (D) | Nêu rõ tài nguyên bị xóa và xin duyệt trước khi xóa tệp, thư mục, branch hoặc dữ liệu. |

Xóa đoạn mã trong tệp hiện hữu thuộc UPDATE của tệp. Nêu rõ chức năng hay dữ liệu có thể mất. Đánh giá riêng mọi tài nguyên mà mã hoặc công cụ sẽ tác động khi chạy.

## Quyền phức hợp và Terminal

Xét toàn bộ lệnh, tham số, chuyển hướng, script, tiến trình con và tác dụng phụ. Kiểm tra nội dung script trước khi chạy. Nếu có nhiều tác động, phải có đủ quyền tương ứng.

| Thao tác | Quyền cần xét |
| --- | --- |
| Tìm kiếm, phân tích, đọc log có sẵn | R. Nếu xuất báo cáo ra tệp, thêm A hoặc U. |
| Sao chép, sao lưu | R nguồn, A đích mới hoặc U đích có sẵn. |
| Đổi tên, di chuyển | R nguồn, A hoặc U đích, D đường dẫn cũ. |
| Tách, gộp, refactor | R và U tệp sửa, A tệp tạo, D tệp bỏ. |
| Build, test | R đầu vào, A/U sản phẩm và log, D nếu quy trình dọn dữ liệu. |
| Cài, gỡ, phục hồi, đồng bộ | Kiểm kê R/A/U/D theo tác động ở cả nguồn và đích. |

Ví dụ `Get-Content`, `rg` tìm kiếm và `git diff` thường chỉ đọc. `Set-Content` có thể tạo mới hoặc ghi đè. Với `python`, `.cmd`, `.ps1` hoặc công cụ tích hợp, xác định tác động của nội dung được thực thi.

## Trình duyệt và thực thi

1. Dùng [Q&A và phê duyệt](../../AGENTS.md#qa-và-phê-duyệt) để xác định mục tiêu. Tách quyết định thiết kế khỏi quyền thực thi.
2. Trình mã đề xuất, hành động, tài nguyên, mục đích, ảnh hưởng và kết quả dự kiến. Tóm tắt mặc định. Trình chi tiết khi quan trọng, phức tạp hoặc được yêu cầu.
3. Với mã nguồn, duyệt từng nhóm cùng chức năng, liệt kê tệp và quyền. Với `AGENTS.md`, từng tệp trong `.context/` và tài liệu quản trị, duyệt **riêng từng tệp**, kể cả metadata và nhật ký. Duyệt một tệp chỉ bao gồm thay đổi đã trình cho tệp đó.
4. Chấp nhận xác nhận rõ ràng như “Duyệt 003” cho đúng đề xuất. Yêu cầu xem chi tiết, yêu cầu sửa hoặc im lặng giữ đề xuất ở trạng thái chờ. Khi sửa phạm vi, trình lại phần thay đổi.
5. Đọc lại trước khi ghi. Nếu có thay đổi đồng thời, bảo toàn cả hai phiên bản, nêu điểm khác biệt và xin quyết định cho phần xung đột. Tiếp tục phần độc lập đã duyệt.
6. Kiểm chứng, báo kết quả, giới hạn và việc còn mở. Đề xuất cập nhật riêng PROGRESS, [TODO](../management/BACKLOG.md) và HANDOFF khi trạng thái thay đổi. Ghi lịch sử vào tệp cũng cần duyệt.

## Thời hạn và chuyển máy

| ID | Thời hạn | Ví dụ và điểm kết thúc |
| --- | --- | --- |
| T1 | One-time | Một lần cập nhật một tệp Context, xóa tệp, commit, push, cài công cụ hoặc nạp firmware. Hết khi hành động hoàn tất. |
| T2 | Group | Nhóm module, vòng build, test và sửa lỗi trong nhóm. Hết khi nhóm hoàn tất. |
| T3 | Task | Tham khảo dự án khác theo nhiệm vụ cụ thể. Hết khi nhiệm vụ kết thúc. |
| T4 | Session | Quyền được cấp rõ cho phiên hiện tại. Hết khi kết thúc phiên. |
| T5 | Persistent | Quyền thường trực được Kn45nb phê duyệt và ghi nhận rõ trong chính sách dự án, như READ thông thường. Có hiệu lực đến khi bị sửa hoặc thu hồi. |

Áp dụng giới hạn kết thúc sớm nhất. Khi mở phiên mới hoặc đổi máy, T1–T4 hết hiệu lực. Chỉ kế thừa T5 đã ghi nhận cho đúng dự án. Xác minh gốc checkout, branch, bản chính sách, thay đổi cục bộ và khả năng thực thi của môi trường. Mọi máy áp dụng cùng điều kiện T5. Không suy ra quyền từ hostname, tài khoản đăng nhập hay việc công cụ chạy được.

Khi đổi dự án, đọc chính sách của dự án đích. Khi đổi branch, tệp, phạm vi hoặc có chỉ dẫn mới, đánh giá lại phần bị ảnh hưởng. Nếu hai bản chính sách mâu thuẫn, giữ cả hai để đối chiếu và áp dụng giới hạn chặt hơn cho phần còn tranh chấp trong lúc chờ Kn45nb làm rõ.

## Mã nguồn, build và test

- Duyệt nhóm trước khi tạo, sửa hoặc refactor source, library, test và cấu hình build liên quan. Nêu ảnh hưởng tới caller nếu đổi API. Thay đổi kiến trúc cần Q&A và duyệt thiết kế. Lỗi ngoài phạm vi được báo riêng và đề xuất ghi nhận.
- Phê duyệt T2 bao gồm biên dịch, liên kết, tạo và cập nhật sản phẩm trung gian trong thư mục build được phép, chạy test liên quan, đọc log và lặp lại sửa lỗi trong đúng danh sách tệp, chức năng đã duyệt.
- Xin duyệt bổ sung khi cần sửa ngoài nhóm, thay đổi thiết kế, cài dependency, đổi SDK, xóa cây build chưa được phép, ghi ngoài phạm vi hoặc truy cập phần cứng. Giữ nguyên tiêu chí kiểm thử đã thống nhất trừ khi được duyệt lại.

## Môi trường và phần cứng

| Hành động | Điều kiện |
| --- | --- |
| Kiểm tra cấu hình dự án, phiên bản công cụ trong phạm vi | READ |
| Cài đặt, cập nhật hoặc gỡ SDK, compiler, dependency, extension, driver | Duyệt riêng từng thay đổi |
| Đổi cấu hình IDE, biến môi trường hệ thống | Duyệt riêng từng thay đổi |
| Phát hiện USB, liệt kê COM | Cần quyền truy cập thiết bị |
| Serial Monitor | Duyệt mở kết nối. Đọc log thường đã lưu trong repo theo READ. |
| Reset MCU, vào bootloader, nạp firmware | Duyệt riêng từng thao tác và xác định bo đích |
| Ghi Flash, EEPROM, SD hoặc xóa bộ nhớ thiết bị | Duyệt riêng, nêu vùng tác động và rủi ro mất dữ liệu |

## Git và GitHub

| Hành động | Điều kiện |
| --- | --- |
| `status`, `log`, `diff`, `show`, `blame` | READ trong repo |
| Stage và commit | Duyệt từng commit với danh sách tệp, thay đổi và thông điệp. Bảo toàn phần đã stage của người dùng. |
| Tạo và chuyển branch | Duyệt theo kế hoạch branch cụ thể |
| Amend, merge, rebase, xóa branch | Duyệt riêng từng hành động |
| Restore, reset, clean | Đánh giá nguy cơ mất dữ liệu và duyệt riêng |
| Đọc repository hoặc trạng thái remote | READ khi có quyền truy cập và mạng |
| Fetch, pull, push | Duyệt từng thao tác, xác định remote và branch. Fetch cập nhật dữ liệu Git local. |
| Issue, comment, review, pull request | Duyệt riêng trước mỗi lần tạo hoặc thay đổi trên dịch vụ |
| Merge pull request, release, quản trị repository hoặc cộng tác viên | Duyệt riêng từng hành động |

Trước thao tác có nguy cơ mất dữ liệu hoặc viết lại lịch sử, kể cả force push, trình lý do, lệnh cụ thể, tệp và branch bị ảnh hưởng, dữ liệu chưa commit có thể mất, phương án bảo toàn và khả năng phục hồi. Chờ duyệt riêng.

## Dự án khác và dịch vụ bên ngoài

Sau khi được cấp quyền tham khảo dự án khác, tập trung vào API công khai, Input/Output, kiểu dữ liệu, lỗi, dependency, vòng đời, giới hạn tài nguyên và phần `.context/` phục vụ tái sử dụng. Nếu cần đọc logic nội bộ, giải thích lý do và xin mở rộng phạm vi.

Khi được phép tra cứu Internet, ưu tiên nguồn chính thức đúng phiên bản và kiểm chứng chéo kết luận quan trọng. Đánh giá xuất xứ, giấy phép, tương thích và rủi ro trước khi đề xuất tái sử dụng. Xét riêng quyền tải về, lưu tệp, tích hợp, cài đặt và chạy. Trước khi gửi dữ liệu dự án ra ngoài, nêu dữ liệu, đích, mục đích, mức nhạy cảm và phần đã làm sạch để duyệt. Che thông tin xác thực và loại khỏi bộ nhớ dùng chung.

## Vòng đời và thu hồi

- `Proposed → Pending → Approved → Active` khi đã xác định phạm vi, trình duyệt, được chấp thuận rồi bắt đầu. Từ chối dẫn tới `Rejected`. Yêu cầu sửa đưa đề xuất về `Proposed`.
- `Active → Blocked` khi phát sinh xung đột hoặc vượt quyền. Chỉ tiếp tục phần bị chặn sau khi giải quyết nguyên nhân và có đủ quyền. Khi hoàn thành, chuyển sang `Completed` và hết hạn theo T1–T5.
- Thu hồi trước khi chạy dẫn tới `Revoked`. Nếu đang thực hiện, đi theo `StopRequested → Stopped → Revoked`. Ngừng mở thao tác mới trong phạm vi thu hồi và dừng việc đang chạy tại điểm an toàn gần nhất có thể kiểm soát.
- Báo từng tài nguyên đã hoàn thành, đã sửa nhưng chưa kiểm chứng, đang dở hoặc chưa bắt đầu. Nêu thao tác chưa thể dừng nếu có. Bảo toàn dữ liệu và đề xuất tiếp tục hoặc hoàn tác. Mỗi thao tác hoàn tác cần quyền tương ứng.

## Permission Commands

Các lệnh dưới đây là yêu cầu hội thoại. Hiểu cả cách diễn đạt tiếng Việt tương đương và áp dụng cùng quy trình xác định phạm vi.

| Lệnh | Tác dụng |
| --- | --- |
| `Permission Status` | Liệt kê quyền còn hiệu lực, phạm vi và thời hạn. |
| `Permission Grant` | Cấp quyền được chỉ định theo tài nguyên, mục đích và thời hạn. |
| `Permission Approve` | Duyệt đề xuất xác định. |
| `Permission Reject` | Từ chối đề xuất đang chờ. |
| `Permission Revoke` | Thu hồi quyền được chọn. |
| `Permission Revoke All` | Thu hồi toàn bộ quyền thao tác trong phạm vi đã xác định. |
| `Permission Review` | Rà soát quyền dư thừa, hết hạn hoặc xung đột. |
| `Permission History` | Tra các phê duyệt và thu hồi có bằng chứng trong ngữ cảnh truy cập được. |
| `Permission Lock` | Chuyển sang chỉ đọc trong phạm vi được phép. |
| `Permission Unlock` | Mở lại khả năng nhận cấp quyền mới. Quyền đã thu hồi vẫn hết hiệu lực. |
