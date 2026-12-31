---
id: CTX-INDEX-001
title: "Shared Project Context Index — RBP_PicoW"
version: "2.6.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2026-12-29T05:42:56+07:00"
updated_by: Codex
device: "KN45N-B550-ARP"
---

# Bản đồ ngữ cảnh RBP_PicoW

Dùng bảng đầu khi mở phiên, sau đó tra theo nhiệm vụ. Đường dẫn tính từ thư mục `.context/`. Các nguồn hiện hành được phân theo nhiệm vụ. Xem [ánh xạ](#ánh-xạ-khi-chuyển-đổi) khi gặp đường dẫn cũ.

## Extended Core

Đọc đủ sáu mục theo thứ tự mỗi phiên. Nếu đã đọc AGENTS và đang ở INDEX, tiếp tục từ bước 3.

| Bước | Nguồn cần đọc | Nội dung cần nắm |
| --- | --- | --- |
| 1 | [AGENTS.md](../AGENTS.md) | Quy tắc vận hành, quyền, Q&A và phê duyệt |
| 2 | [INDEX.md](INDEX.md) | Vị trí tài liệu, quan hệ giữa các nguồn và cách chuyển đổi |
| 3 | [PROJECT.md](PROJECT.md) | Mục tiêu, phần cứng và cấu trúc firmware tại mốc đối chiếu |
| 4 | [WORKFLOW.md](conventions/WORKFLOW.md) | Quy trình Q&A, duyệt phạm vi, thực thi và kiểm chứng |
| 5 | [PROGRESS.md](management/PROGRESS.md) | Tiến độ, trạng thái module và bằng chứng kiểm chứng |
| 6 | [HANDOFF.md](HANDOFF.md) | Điểm dừng, phạm vi đang làm và bước tiếp theo |

Sau sáu bước, đối chiếu [cách trao đổi](knowledge/MEMORY.md#cách-trao-đổi) và [Device](devices/INDEX.md). Đọc phần chuyên môn theo [nhiệm vụ](#điều-hướng-theo-nhiệm-vụ). Những tệp có trạng thái Archived phục vụ truy vết.

## Governance

Khi xác định một thao tác có thể thực hiện hay cần duyệt, đối chiếu cả phạm vi, quyền và loại dữ liệu.

| Tài liệu | Câu hỏi cần trả lời |
| --- | --- |
| [ACCESS_POLICY.md](governance/ACCESS_POLICY.md) | [Tài nguyên nào thuộc checkout?](governance/ACCESS_POLICY.md#tài-nguyên-trong-checkout) · [Đường dẫn có vượt phạm vi?](governance/ACCESS_POLICY.md#kiểm-tra-đường-dẫn-và-liên-kết) |
| [PERMISSIONS.md](governance/PERMISSIONS.md) | [Cần quyền nào?](governance/PERMISSIONS.md#quyền-cơ-bản) · [Duyệt và thực thi ra sao?](governance/PERMISSIONS.md#trình-duyệt-và-thực-thi) |
| [SECURITY.md](governance/SECURITY.md) | [Dữ liệu thuộc mức nào?](governance/SECURITY.md#phân-loại-d0d3) · [Xử lý sự cố thế nào?](governance/SECURITY.md#xử-lý-sự-cố) |

## Conventions

| Tài liệu | Khi cần tra cứu |
| --- | --- |
| [WORKFLOW.md](conventions/WORKFLOW.md) | [Xác định kết quả](conventions/WORKFLOW.md#qa-và-xác-định-kết-quả), [thay đổi yêu cầu hoặc tạm dừng](conventions/WORKFLOW.md#thay-đổi-yêu-cầu-lỗi-và-tạm-dừng) |
| [CODING.md](conventions/CODING.md) | [Thiết kế API](conventions/CODING.md#module-api-và-dependency), [quản lý tài nguyên và lỗi](conventions/CODING.md#tài-nguyên-đồng-bộ-và-lỗi), quy ước theo ngôn ngữ |
| [DOCUMENTATION.md](conventions/DOCUMENTATION.md) | [Định danh](conventions/DOCUMENTATION.md#tên-và-định-danh), [YAML](conventions/DOCUMENTATION.md#yaml-front-matter), [phiên bản và trạng thái](conventions/DOCUMENTATION.md#phiên-bản-và-trạng-thái) |

## Điều hướng theo nhiệm vụ

Sau Extended Core, đọc các mục ở cả hai cột của từng hàng liên quan. Kết hợp các hàng nếu nhiệm vụ có nhiều loại tác động. Khi cần thao tác với tài nguyên, áp dụng thêm [Governance](#governance).

| Nhiệm vụ | Điểm bắt đầu | Đối chiếu |
| --- | --- | --- |
| Phân tích liên core | [Luồng và tài nguyên](architecture/SYSTEM.md) → [API module](modules/INDEX.md) | [ADR](decisions/INDEX.md) và [giới hạn triển khai](PROJECT.md#giới-hạn-và-vấn-đề-đang-thảo-luận) |
| Lập kế hoạch thử | [Ca kiểm tra logic](verification/CORE0.md#kiểm-tra-logic) → [Đo trên bo](verification/CORE0.md#đo-trên-bo) | [Backlog](management/BACKLOG.md) và [bằng chứng](management/PROGRESS.md#bằng-chứng-và-giới-hạn-kiểm-chứng) |
| Khôi phục phiên | [Mở checkout](HANDOFF.md#mở-checkout) → [Điểm dừng](HANDOFF.md#điểm-dừng) | [Trạng thái module](management/PROGRESS.md#trạng-thái-module), HEAD và diff cục bộ |
| Đổi máy | [Nhận diện máy](devices/INDEX.md#nhận-diện-khi-chuyển-máy) → [Gốc dự án](governance/ACCESS_POLICY.md#gốc-dự-án-và-chuyển-máy) | [Thời hạn quyền](governance/PERMISSIONS.md#thời-hạn-và-chuyển-máy) và [việc cần xác minh](management/BACKLOG.md#đồng-bộ-và-thiết-bị) |
| Xem kiến trúc hoặc thêm module | [Firmware tại mốc đối chiếu](PROJECT.md#firmware-tại-mốc-đối-chiếu) → [Đích phát triển](PROJECT.md#đích-phát-triển) | [Nguyên tắc kỹ thuật](../AGENTS.md#nguyên-tắc-kỹ-thuật), mã module và [CMakeLists.txt](../CMakeLists.txt) |
| Thảo luận UX/UI | [Bố cục và text](decisions/ADR-0004.md) → [Animation](decisions/ADR-0006.md) → [H1 và xác nhận](decisions/ADR-0007.md) | [Việc tiếp theo](management/BACKLOG.md#tiếp-tục-ngay--thảo-luận-uxui-core-0) · [Kiểm thử](verification/CORE0.md#animation-và-h1-ngày-26122026) |
| Task0 và TaskTemplate | [Phạm vi đợt đầu](modules/INDEX.md#tasktemplate) → [Kiểm thử Menu và Task0](verification/CORE0.md#menu-và-task0) | [Runtime Data và ép hủy](decisions/ADR-0005.md) · [Câu 50](management/BACKLOG.md#câu-50--task0) |
| Footer và lỗi module | [H1 và Footer](decisions/ADR-0009.md#h1-và-footer) | [Vòng đời lỗi](decisions/ADR-0009.md#vòng-đời-lỗi) |
| Giao tiếp, Heartbeat và Start | [Hai vùng giao tiếp](architecture/SYSTEM.md#hai-vùng-giao-tiếp) → [Start và phản hồi](architecture/SYSTEM.md#start-và-phản-hồi) | [Heartbeat và timeout](decisions/ADR-0010.md) |
| Force Stop và Emergency Recovery | [Phân công](decisions/ADR-0008.md) → [Stack và Recovery Context](architecture/SYSTEM.md#stack-và-recovery-context) → [Câu hỏi tiếp theo](management/BACKLOG.md#emergency-stack) | [Hàm riêng của task](modules/INDEX.md#emergency-recovery) · [H1](decisions/ADR-0007.md#ưu-tiên-hiển-thị) · [Ma trận kiểm thử](verification/CORE0.md#force-stop-và-restart) |
| Xử lý nút, chạy và dừng task | [Input và điều hướng](decisions/ADR-0002.md#input-và-điều-hướng) | [Cần làm rõ trước triển khai](management/BACKLOG.md#cần-làm-rõ-trước-triển-khai), [main.c](../main.c) và [task.c](../.mod/Task/task.c) |
| Viết hoặc sửa C | [Quy ước C đầy đủ](conventions/CODING.md#quy-ước-trình-bày-c-của-kn45nb) → [Ngoại lệ RBP_PicoW](conventions/CODING.md#áp-dụng-cho-rbp_picow) | [Quy định riêng](../AGENTS.md#quy-định-riêng-của-rbp_picow) và [kiểm chứng thay đổi](conventions/CODING.md#kiểm-chứng-thay-đổi) |
| Build, debug hoặc kiểm thử | [Môi trường build](devices/KN45N-RC14-UD.md#môi-trường-build) → [Sự cố và bằng chứng](knowledge/MEMORY.md#sự-cố-và-bằng-chứng) | [Quyền build và test](governance/PERMISSIONS.md#mã-nguồn-build-và-test), [script build](../build-offline.cmd) và [giới hạn kiểm chứng](management/PROGRESS.md#bằng-chứng-và-giới-hạn-kiểm-chứng) |
| Thao tác trên bo | [Quyền phần cứng](governance/PERMISSIONS.md#môi-trường-và-phần-cứng) | [Kết nối](PROJECT.md#phần-cứng-và-tín-hiệu) và [tiêu chí kiểm chứng](conventions/WORKFLOW.md#thực-thi-và-kiểm-chứng) |
| Kiểm tra quyết định cũ | [Đề xuất đã được thay thế](decisions/INDEX.md#đề-xuất-đã-được-thay-thế) | [Bàn giao lịch sử](../PROJECT_CONTEXT.md) và lịch sử Git |
| Git và GitHub | [Quyền Git](governance/PERMISSIONS.md#git-và-github) | [Bảo mật khi đồng bộ](governance/SECURITY.md#github-và-đồng-bộ-đa-thiết-bị) |
| Tham khảo dự án khác hoặc chia sẻ dữ liệu | [Black-box Reuse](governance/ACCESS_POLICY.md#dự-án-khác-và-black-box-reuse) → [Quyền dịch vụ ngoài](governance/PERMISSIONS.md#dự-án-khác-và-dịch-vụ-bên-ngoài) | [Internet, API và plugin](governance/SECURITY.md#internet-api-và-plugin) |
| Viết hoặc chuyển đổi tài liệu | [Nguồn chính](conventions/DOCUMENTATION.md#nguồn-chính-và-bằng-chứng) → [Markdown và liên kết](conventions/DOCUMENTATION.md#markdown-và-liên-kết) | [Ánh xạ](#ánh-xạ-khi-chuyển-đổi) và [xử lý xung đột](conventions/DOCUMENTATION.md#cập-nhật-xung-đột-và-lưu-trữ) |
| Cập nhật hoặc bàn giao | [Lệnh hội thoại](../AGENTS.md#lệnh-hội-thoại) → [Hoàn thành và bàn giao](conventions/WORKFLOW.md#hoàn-thành-và-bàn-giao) | [Cập nhật từng tệp](../AGENTS.md#cập-nhật-và-bàn-giao) và [quyền khi tiếp tục](HANDOFF.md#quyền-khi-tiếp-tục) |

Nếu HANDOFF và PROGRESS khác mốc, kiểm tra thời gian, Device, Git và yêu cầu gần nhất. Xác minh hành vi đang chạy bằng mã và kết quả thử. Dùng DECISIONS để xác định yêu cầu đã duyệt. Khi có mâu thuẫn chưa giải quyết, giữ cả hai bản và nêu điểm cần xác nhận.

## Ánh xạ khi chuyển đổi

Từ ngày 16/12/2026, dùng cột bên phải để đọc và đề xuất cập nhật. AGENTS, INDEX, PROJECT và HANDOFF giữ đường dẫn. Sáu bản gốc còn lại lưu tại chỗ để giữ liên kết và nội dung cũ. Cụm từ TODO trong quy trình chỉ [BACKLOG](management/BACKLOG.md).

| Nguồn lịch sử | Nguồn hiện hành |
| --- | --- |
| [CONVENTIONS](CONVENTIONS.md) | [Governance](#governance), [Conventions](#conventions) và [quy ước C gốc](../AGENTS.md#quy-ước-trình-bày-c-của-kn45nb) |
| [PROGRESS](PROGRESS.md) | [Tiến độ](management/PROGRESS.md) |
| [TODO](TODO.md) | [Backlog](management/BACKLOG.md) và [kiểm thử](verification/CORE0.md) |
| [DECISIONS](DECISIONS.md) | [Chỉ mục ADR](decisions/INDEX.md) |
| [DEVICES](DEVICES.md) | [Danh sách máy](devices/INDEX.md) và [hồ sơ máy đã xác minh](devices/KN45N-RC14-UD.md) |
| [MEMORY](MEMORY.md) | [Kinh nghiệm và sự cố](knowledge/MEMORY.md) |
| [PROJECT_CONTEXT](../PROJECT_CONTEXT.md) | [Tổng quan](PROJECT.md), [kiến trúc](architecture/SYSTEM.md) và [module](modules/INDEX.md) |

## Mở rộng

1. Khi có module hoặc loại dự án mới, xác định nguồn chính, giao diện, phụ thuộc và cách kiểm chứng. Chỉ đề xuất tài liệu có nội dung thực tế.
2. Trong đề xuất cập nhật INDEX, thêm hàng điều hướng với nhiệm vụ, đường dẫn tương đối, heading và nguồn đối chiếu. Giữ sáu bước khởi động ổn định trừ khi người dùng duyệt thay đổi.
3. Khi đổi tên, tách hoặc chuyển tệp, kiểm tra cả liên kết đến và đi, cập nhật ánh xạ và trình duyệt riêng từng tệp bị ảnh hưởng. Nếu cả hai phiên bản còn tồn tại, đối chiếu nội dung trước khi đổi nguồn chính.
4. Kiểm tra đường dẫn và anchor theo đúng chữ hoa, chữ thường trên GitHub. Đề xuất tinh gọn khi chỉ mục lặp lại nội dung chuyên môn.
