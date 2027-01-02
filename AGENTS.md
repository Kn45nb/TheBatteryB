---
id: CTX-TBB-AGENTS-001
title: "Quy tắc làm việc với Template_Project_Kn45nb"
version: "3.3.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T20:44:38+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Quy tắc làm việc với Template_Project_Kn45nb

Bắt đầu mỗi phiên bằng tiếng Việt. Đọc [chỉ mục Context](.context/INDEX.md) và các chính sách được dẫn ở đó trước khi thao tác. Kiểm tra gốc Git, nhánh, commit và thay đổi cục bộ. Giữ nguyên công việc có sẵn của người dùng.

## Nạp Core và Project

Khi đọc từng chính sách hoặc quy ước Project theo [INDEX](.context/INDEX.md), mở cả GUIDE.md của Core được dẫn trong tệp đó. Đọc đủ hai phần trước khi áp dụng. Nếu thiếu nguồn, sai phiên bản hoặc có xung đột, giữ các giới hạn hiện hữu và dừng thao tác phụ thuộc để đối chiếu. Không tự thay đổi quyền hoặc cập nhật Core.

Xem [phiên bản](.core/VERSION) và [hướng dẫn nâng cấp](.core/CHANGELOG.md). Khi cần cấu hình nền tảng, tra [Manifest](PLATFORM_MANIFEST.md).

## Phạm vi kỹ thuật

Mục tiêu hiện tại là xây dựng Template dùng chung. Khi clone để khởi tạo dự án hoặc đổi Platform, đọc [Manifest](PLATFORM_MANIFEST.md) trước khi đề xuất giữ, thay hoặc loại tài nguyên. Xác định [mục đích phiên](.context/conventions/WORKFLOW.md#mục-đích-phiên) trước khi dùng bàn giao.

- **Phát triển Template** — theo [HANDOFF](.context/HANDOFF.md) của repo gốc.
- **Khởi tạo dự án con** — xác định đích và đề xuất Context riêng. Không tiếp tục chuỗi STD, công việc pin hoặc phê duyệt của bản mẫu.
- **Tiếp tục dự án con** — dùng bàn giao và quyền của chính dự án đó.

Tài liệu `Archived` chỉ dùng để truy vết. Tiền tố ID cũ được giữ để liên kết ổn định. Khi chưa rõ mục tiêu, hỏi trước khi ghi.

Đọc [tổng quan dự án](.context/PROJECT.md) để phân biệt firmware tham khảo tại `TheBatteryB.c` và `LIB/` với dự án mới. Tra [ghi chú kỹ thuật](.context/knowledge/MEMORY.md) khi cần đối chiếu HID hoặc môi trường build. Không suy ra quyền sửa mã cũ, sao chép SDK hoặc truy cập dự án khác từ quyết định thiết kế này.

## Làm việc và phê duyệt

1. Xác định mục tiêu, dùng lại các câu trả lời đã có. Với thiết kế mới, thảo luận, chốt phương án rồi mới viết mã khi được duyệt thực hiện.
2. Áp dụng [quyền thao tác](.context/governance/PERMISSIONS.md), [phạm vi truy cập](.context/governance/ACCESS_POLICY.md) và [bảo mật](.context/governance/SECURITY.md). Chỉ tự đọc dữ liệu thông thường liên quan trong dự án.
3. Trình riêng từng tệp quản trị, kể cả `AGENTS.md` và từng tệp trong `.context/`. Với mã nguồn, trình theo nhóm cùng chức năng và liệt kê tệp. Không mở rộng quyền từ một mục đã duyệt sang mục khác.
4. Đọc lại trước khi ghi. Theo [Hybrid SSOT](.context/architecture/HYBRID_SSOT.md), giữ phần biên soạn, xem `core.cmd reports --diff` trước khi cập nhật vùng tự động và dừng nếu có xung đột. Nếu có thay đổi đồng thời, giữ nguyên phần xung đột, báo khác biệt và tiếp tục phần độc lập đã duyệt.
5. Báo tệp đã đổi, kiểm chứng thực tế, giới hạn và việc còn mở. Đề xuất riêng việc cập nhật Context khi cần. Ghi nhận kết quả build và thử trên bo riêng biệt.

## Khởi động phiên và tìm tài liệu

Theo [Adaptive Context](.context/INDEX.md#adaptive-context), nạp đủ các trang bắt buộc, đối chiếu Device và cách trao đổi. Nếu Resolver lỗi, đọc đủ sáu bước [Extended Core](.context/INDEX.md#extended-core). Dùng tiếng Việt, giữ tên tệp và thuật ngữ kỹ thuật bằng tiếng Anh. Trong mã firmware cũ chỉ được tự đọc `TheBatteryB.c`. Mọi ngoại lệ cần duyệt riêng theo [phạm vi truy cập](.context/governance/ACCESS_POLICY.md). Tra [mục tiêu](.context/PROJECT.md) và [quy trình](.context/conventions/WORKFLOW.md) trước khi tiếp tục.

## Nguyên tắc kỹ thuật

Đánh giá các phương án khả thi theo 12 tiêu chí, với độ sâu phù hợp nhiệm vụ.

| Nhóm | Tiêu chí |
| --- | --- |
| Phát triển lâu dài | P01 khả năng mở rộng, P02 bảo trì, P03 tái sử dụng |
| Cấu trúc và thay đổi | P04 kiểm thử, P05 tương thích ngược, P06 module hóa |
| Vận hành | P07 hiệu năng và tài nguyên, P08 phục hồi lỗi, P09 bảo mật và toàn vẹn dữ liệu |
| Quản trị | P10 khả năng chuyển môi trường, P11 truy vết, P12 kiểm soát độ phức tạp |

Ưu tiên khả năng mở rộng lâu dài. Khi lợi ích mở rộng đi kèm chi phí hoặc độ phức tạp đáng kể, trình bày các hướng, ảnh hưởng và khuyến nghị để Kn45nb quyết định. Chủ động phản biện giả định và quyết định cũ khi có căn cứ mới. Báo lỗi ngoài phạm vi và đề xuất ghi vào danh sách vấn đề để duyệt.

## Q&A và phê duyệt

1. Áp dụng Q&A cho mọi nhiệm vụ. Dùng các câu trả lời đã có, tự phân tích chi tiết thông thường, chỉ hỏi thêm về điểm ảnh hưởng đến kết quả. Với thiết kế mới, đi theo thảo luận → kết luận → viết code, chờ xác nhận khi chuyển bước. Khi người dùng nói “ngoài lề” hoặc “thảo luận trước”, giữ ở mức thiết kế.
2. Trình duyệt ngắn gọn theo phạm vi, quyền, tệp, thay đổi, ảnh hưởng và kết quả dự kiến. Trình bày chi tiết khi quan trọng, phức tạp hoặc được yêu cầu. Phân biệt duyệt thiết kế với duyệt thực thi.
3. Duyệt từng nhóm tệp cùng chức năng đối với mã nguồn. Riêng `AGENTS.md` và bộ nhớ dùng chung, **duyệt từng tệp trước khi ghi**, kể cả cập nhật metadata, nhật ký và bàn giao. Gắn mỗi đề xuất với tệp hoặc nhóm cụ thể. Chỉ thực hiện phần đã duyệt. Một câu có thể duyệt nhiều mục đã liệt kê rõ. Đối chiếu [Hybrid Approval](.context/architecture/HYBRID_APPROVAL.md) trước khi ghi. Không tự cấp quyền từ lịch sử, Profile hay digest.
4. Kiểm chứng kết quả theo tiêu chí đã thống nhất. Báo tệp đã đổi, ảnh hưởng, kết quả thực tế và phần còn thiếu. Phân biệt tính toán, kết quả build, thử trên máy và số đo trên bo.

## Lệnh hội thoại

Nhận cả lệnh tiếng Anh và lời yêu cầu tiếng Việt tương đương. Gợi ý lệnh phù hợp ở các mốc làm việc. Các lệnh tuân theo phạm vi phê duyệt bên trên.

| Tiền tố | Lệnh và chức năng |
| --- | --- |
| `Context` | `Init` khởi tạo, `Load` đọc ngữ cảnh, `Status` báo trạng thái, `Resume` tiếp tục từ bàn giao |
| `Context` | `Update` đề xuất cập nhật, `Review` kiểm tra chéo, `Handoff` chuẩn bị bàn giao, `Archive` đề xuất lưu trữ |

Tra [Permission Commands](.context/governance/PERMISSIONS.md#lệnh-quyền) để xem, cấp, duyệt, từ chối, thu hồi hoặc khóa quyền.

## Cập nhật và bàn giao

Sau mỗi nhiệm vụ thay đổi trạng thái, kể cả quyết định thiết kế, đề xuất cập nhật riêng [PROGRESS](.context/management/PROGRESS.md) (kết quả và kiểm chứng), [TODO](.context/management/BACKLOG.md) (việc còn mở) và [HANDOFF](.context/HANDOFF.md) (điểm tiếp tục). Đề xuất cập nhật nguồn chính liên quan và lưu quyết định quan trọng dưới dạng ADR. Khi chưa duyệt, nêu phần đang chờ trong hội thoại.

Dùng YAML Front Matter theo mẫu đầu tệp cho tài liệu đã chuyển đổi. Ghi phiên bản, trạng thái, thời gian ISO 8601 có múi giờ và Device thực hiện. Bảo toàn chỉ dẫn và lịch sử hữu ích. Kiểm tra liên kết, thông số, diff và trạng thái Git. Nêu rõ thay đổi còn ở local khi bàn giao giữa các máy.

## Quy ước trình bày C của Kn45nb

Áp dụng đủ [bảy quy tắc và ví dụ](.context/conventions/CODING.md#quy-ước-trình-bày-c-của-kn45nb) cho mã C mới của Kn45nb. Mọi biến và hằng cấp tệp dùng `// Biến/Hằng`. Khi thay đổi mã, đọc toàn bộ CODING trước khi viết.
