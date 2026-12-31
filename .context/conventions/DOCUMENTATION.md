---
id: CTX-CONV-DOCUMENTATION-001
title: "Documentation Conventions"
version: "2.0.1"
status: Active
owner: Kn45nb
language: vi
category: Conventions
updated_at: "2026-12-16T20:52:14+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Quy ước tài liệu

Áp dụng cho `AGENTS.md` và Shared Project Context của Kn45nb. Khi tạo hoặc chuyển đổi một tài liệu, dùng phần đầu của tệp này làm mẫu. Với tài liệu cũ, giữ nguồn hiện hành cho đến khi bản thay thế được duyệt và kiểm chứng theo [ánh xạ chuyển đổi](../INDEX.md#ánh-xạ-khi-chuyển-đổi).

## Tên và định danh

- Viết Markdown UTF-8. Dùng tiếng Việt để giải thích, tiếng Anh cho tên tệp, thư mục và thuật ngữ kỹ thuật. Giữ nguyên tên API, ký hiệu và tên máy đã xác minh.
- Dùng tên thư mục chữ thường theo chức năng như `conventions/`. Đặt tên tài liệu chung bằng chữ hoa, ngăn cách từ bằng dấu gạch dưới, ví dụ `ACCESS_POLICY.md`. Với hồ sơ Device, giữ bí danh đã xác nhận. Với Architecture Decision Record (ADR), dùng số tuần tự như `ADR-0001.md`.
- Mỗi tài liệu có một Document ID ổn định, duy nhất trong dự án. Dùng `CTX-<NHÓM>-<TÊN>-<SỐ>` hoặc `CTX-<TÊN>-<SỐ>` cho tài liệu gốc. Dùng chữ hoa ASCII, chữ số và gạch nối. Ví dụ `CTX-GOV-ACCESS-POLICY-001` và `CTX-INDEX-001`. Kiểm tra trùng ID trước khi ghi.
- Giữ ID khi đổi tên, chuyển thư mục hoặc tăng phiên bản. Khi tách thành tài liệu độc lập, cấp ID mới cho từng tài liệu mới và dẫn chiếu nguồn. Giữ riêng mã duyệt, Document ID và mã commit.

## YAML Front Matter

Đặt một khối YAML đầu tệp, mở và đóng bằng dòng `---`. Mỗi khóa xuất hiện một lần. Dùng dấu nháy cho chuỗi phiên bản, thời gian và giá trị có ký tự đặc biệt.

| Trường | Cách ghi |
| --- | --- |
| `id`, `title` | Document ID và tên mô tả ngắn gọn chức năng |
| `version`, `status` | Phiên bản và trạng thái theo quy tắc bên dưới |
| `owner`, `language` | Chủ sở hữu tài liệu và mã ngôn ngữ chính, ví dụ `Kn45nb`, `vi` |
| `category` | Nhóm chức năng như `Governance` hoặc `Conventions`. Có thể bỏ ở tài liệu gốc. |
| `updated_at` | Thời gian thực hiện lần ghi đã duyệt, ISO 8601 có múi giờ, ví dụ `2026-12-16T20:21:12+07:00` |
| `updated_by`, `device` | Người hoặc trợ lý thực hiện và tên máy quan sát được. Khi thiếu dữ liệu, ghi “Chưa xác định”. |

Đánh giá cả metadata theo [quy định bảo vệ dữ liệu](../governance/SECURITY.md#phân-loại-d0d3). Tránh chép thông tin xác thực, dữ liệu nhạy cảm và đường dẫn cá nhân vào ví dụ.

## Phiên bản và trạng thái

Dùng `MAJOR.MINOR.PATCH` cho từng tài liệu. Giữ phiên bản khởi điểm đã được duyệt. Chọn mức tăng cao nhất phù hợp với thay đổi và đặt các thành phần thấp hơn về 0.

| Mức | Khi áp dụng | Ví dụ từ 2.0.0 |
| --- | --- | --- |
| MAJOR | Đổi quy trình hoặc cấu trúc buộc bên sử dụng phải thay đổi theo | `3.0.0` |
| MINOR | Thêm nội dung hoặc quy tắc tương thích với cách dùng hiện tại | `2.1.0` |
| PATCH | Sửa lỗi chữ, liên kết, metadata hoặc làm rõ câu mà vẫn giữ nghĩa | `2.0.1` |

| Trạng thái | Cách sử dụng |
| --- | --- |
| `Draft` | Bản thảo đang lấy ý kiến. Ghi bản thảo vào repo cũng cần duyệt. |
| `Active` | Nguồn đang áp dụng trong phạm vi đã duyệt. Gắn nhãn riêng cho các ý tưởng chưa chốt bên trong. |
| `Deprecated` | Nguồn đang được thay thế. Nêu lý do, phần còn hiệu lực, mốc chuyển tiếp và liên kết tới nguồn kế nhiệm nếu có. |
| `Archived` | Chỉ dùng để truy vết. Giữ ID, nguồn gốc, thời điểm và lý do kết thúc hiệu lực. |

Có thể duyệt thẳng bản đề xuất trong hội thoại thành `Active`. Khi thay thế tài liệu, xác định nguồn chính trước khi chuyển trạng thái. Việc đổi trạng thái, di chuyển tệp hoặc chỉnh liên kết ở tệp khác đều tuân theo quyền tương ứng.

## Markdown và liên kết

- Dùng một H1 mô tả mục đích chính cho tài liệu mới. Tổ chức H2 theo nhiệm vụ, H3 cho chi tiết. Giữ heading ổn định, dễ phân biệt và tránh nhảy cấp. Chừa dòng trống quanh heading, danh sách, bảng và khối mã.
- Dùng bảng cho ánh xạ, trạng thái và so sánh. Ghi đơn vị ở tiêu đề cột hoặc ngay cạnh giá trị. Ghi cả hai đầu khoảng và điều kiện bao gồm hay loại trừ khi mô tả ngưỡng.
- Dùng khối mã có tên ngôn ngữ cho lệnh và ví dụ. Dùng Mermaid cho luồng, trạng thái hoặc trình tự khi sơ đồ giúp làm rõ hành vi. Đặt nhãn ngắn, thể hiện điều kiện chuyển bước và tóm tắt kết quả bằng văn bản để đọc được trên trình xem Markdown đơn giản.
- Tính liên kết tương đối từ tệp đang đọc, dùng `/` và đúng chữ hoa thường trên Git. Dẫn tới heading cụ thể khi tài liệu có nhiều mục. Kiểm tra cả liên kết đến và đi khi đổi tên, chuyển tệp hoặc sửa heading. Với đường dẫn dự kiến, ghi dưới dạng mã kèm trạng thái và nguồn hiện có.
- Trong hướng dẫn thao tác, mặc định đường dẫn tính từ gốc checkout. Ghi rõ thư mục bắt đầu nếu khác. Đối chiếu [ranh giới truy cập](../governance/ACCESS_POLICY.md#kiểm-tra-đường-dẫn-và-liên-kết).

## Nguồn chính và bằng chứng

Mỗi thông tin có một nơi quản lý chính. Các tài liệu khác chỉ tóm tắt đủ để điều hướng và dẫn về nguồn đó. Dùng [INDEX](../INDEX.md#điều-hướng-theo-nhiệm-vụ) để xác định tệp và heading hiện hành.

| Loại thông tin | Cách ghi và nguồn đối chiếu |
| --- | --- |
| Quyết định | Ghi lựa chọn đã được xác nhận, phạm vi, lý do và hệ quả. Lưu quyết định quan trọng trong ADR, dẫn tới quyết định bị thay thế. |
| Đề xuất | Nêu phương án, lợi ích, chi phí và điểm chờ duyệt. Giữ riêng với yêu cầu đã chốt. |
| Giả định | Nêu căn cứ tạm thời, ảnh hưởng nếu sai và cách xác minh. |
| Hiện trạng | Dẫn tới mã, cấu hình hoặc commit đã đọc. Phân biệt firmware ở HEAD với thay đổi local và firmware đã nạp. |
| Kết quả kiểm chứng | Ghi đối tượng, phương pháp, môi trường, kết quả thực tế và phần còn thiếu. Phân biệt tính toán, build, kiểm thử trên máy và đo trên bo. |

Ví dụ, `30 FPS` là mục tiêu menu Core 0. Khoảng `33,33 ms` là chu kỳ tính từ mục tiêu đó. Muốn ghi tốc độ thực tế, cần kết quả đo kèm điều kiện đo. Xem [quyết định Core 0](../decisions/INDEX.md#đã-xác-nhận).

## Dung lượng Context

Giữ đủ sáu bước [Extended Core](../INDEX.md#extended-core) mỗi phiên. Dùng giới hạn mềm theo mức độ trùng lặp và khả năng tìm thông tin. Khi phần lịch sử chiếm chỗ của trạng thái hiện tại hoặc cùng một quy tắc xuất hiện ở nhiều nơi, báo các mục bị ảnh hưởng và đề xuất tách phần chuyên sâu, dẫn chiếu hoặc lưu trữ. Giữ lại quyết định, lý do, nguồn và việc chưa hoàn tất. Nếu báo dung lượng, ghi rõ đơn vị và phương pháp ước tính.

## Cập nhật, xung đột và lưu trữ

1. Xác định nguồn chính, nội dung cần thay đổi, phiên bản dự kiến, trạng thái và các liên kết bị ảnh hưởng. Theo [WORKFLOW](WORKFLOW.md#phân-tích-và-phê-duyệt), trình duyệt riêng từng tệp, kể cả thay đổi metadata hoặc chỉ mục.
2. Trước khi ghi, đọc lại tệp và so với bản đầu phiên. Nếu có sửa đổi đồng thời, giữ cả hai phiên bản tại chỗ, đối chiếu Git, nguồn, Device và thời gian nếu biết. Khi có bất đồng, tạm dừng phần đó, trình điểm khác biệt đã làm sạch và chờ quyết định. Thời gian mới hơn chỉ là một dữ kiện đối chiếu.
3. Khi chuyển tài liệu sang lưu trữ, kiểm tra nguồn kế nhiệm, các nội dung còn hiệu lực và mọi nơi dẫn tới tệp cũ. Trình duyệt riêng thao tác di chuyển, cập nhật INDEX và từng tệp tham chiếu. Giữ đường dẫn đang dùng cho đến khi có phương án chuyển tiếp hợp lệ.
4. Ghi đúng phạm vi đã duyệt. Kiểm tra YAML, ID, trạng thái, đường dẫn, anchor, định dạng, diff và tệp mới. Với Mermaid, ghi rõ mức kiểm chứng nếu chưa xem bản render.
5. Theo [quy trình bàn giao](WORKFLOW.md#hoàn-thành-và-bàn-giao), báo kết quả, mục còn chờ và trạng thái đồng bộ. Đề xuất riêng các cập nhật PROGRESS, [TODO](../management/BACKLOG.md) và HANDOFF. Khi đổi máy, kiểm tra lại [thời hạn quyền](../governance/PERMISSIONS.md#thời-hạn-và-chuyển-máy).
