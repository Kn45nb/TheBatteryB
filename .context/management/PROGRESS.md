---
id: CTX-MGMT-PROGRESS-001
title: "RBP_PicoW — Progress & Verification"
version: "2.6.0"
status: Active
owner: Kn45nb
language: vi
category: Management
updated_at: "2026-12-29T05:42:56+07:00"
updated_by: Codex
device: "KN45N-B550-ARP"
---

# Tiến độ và kiểm chứng

Bước 5 của [Extended Core](../INDEX.md#extended-core). Sau khi đọc, mở [HANDOFF](../HANDOFF.md) và đối chiếu mốc bàn giao với Git. [Bản tiến độ ngày 13/12](../PROGRESS.md) còn ở đường dẫn cũ để bảo toàn lịch sử và liên kết ban đầu.

## Phiên 29/12/2026 · KN45N-B550-ARP

Đầu phiên, nhánh `Menu-task-🤯` sạch tại `cde01ee`. Commit này đã ghi 11 tài liệu 041–051. Không có thay đổi ở `main.c`, `.mod/`, `.lib/` và `CMakeLists.txt` so với `0221dba`. Chưa xác minh trực tiếp GitHub. Duyệt 052–061 chỉ áp dụng cho 10 tệp Context local. Chưa sửa firmware, build, nạp hoặc đo trên bo.

Rà soát tiếp ngày 29/12 trên cùng máy. Đợt 052–061 đã có đủ 10 tệp trong `8dcd08d` (7 tệp) và `6e0363f` (3 tệp). Trước khi cập nhật lần này, checkout sạch, HEAD trùng upstream lưu tại máy. Kiểm tra `git diff --check cde01ee HEAD` không báo lỗi. Đối chiếu 29 tài liệu Active kể cả AGENTS, có 29 ID riêng biệt, 465 liên kết nội bộ gồm 207 liên kết đến mục, không phát hiện thiếu đích. Đây là kết quả tại `6e0363f`.

| Đợt | Kết quả thiết kế | Nguồn chính |
| --- | --- | --- |
| 01–10 | Giữ 1B, FS2. Chọn Stack riêng, reset lần hai, giới hạn quyền phục hồi và phân cấp lỗi. | [ADR-0008](../decisions/ADR-0008.md), [ADR-0009](../decisions/ADR-0009.md) |
| 11–20 | H1 báo 3 giây, Footer cố định 12/8 theo 14D thay 14C, Core 0 giữ lỗi module. | [ADR-0009](../decisions/ADR-0009.md) |
| 21–30 | Hai vùng SRAM, MPU, Sequence Counter theo nhóm, lỗi theo module và hai Heartbeat. | [Giao tiếp](../architecture/SYSTEM.md#hai-vùng-giao-tiếp), [ADR-0010](../decisions/ADR-0010.md) |
| 31–40 | IRQ timeout 200 ms, chỉ cảnh báo, IDLE ngưng giám sát. Start hết hạn sau 50 ms nếu chưa nhận. | [ADR-0010](../decisions/ADR-0010.md) |
| 41–49 | ACK trước khi chạy, NACK có lý do, IPC 1 ms. Menu 30 FPS, 45F tạm chốt, kiểm thử từng bước bằng Task0 theo yêu cầu. | [Start](../architecture/SYSTEM.md#start-và-phản-hồi), [Menu và Task0](../verification/CORE0.md#menu-và-task0) |

Đợt 062–067 cập nhật bàn giao, tiến độ, việc còn mở, tổng quan và hai chỉ mục. Đã ghi quyết định đến câu 49. [Câu 50](BACKLOG.md#câu-50--task0) chỉ ghi đề xuất, chưa chốt. Khi hoàn tất, trình cập nhật mốc 41–50 theo [quy trình](../conventions/WORKFLOW.md#cập-nhật-sau-mỗi-10-câu-thảo-luận). Các mục bên dưới là lịch sử.

## Phiên 28/12/2026 · KN45N-RC14-UD

- Đầu phiên nhánh `Menu-task-🤯` sạch tại `48d1cda`. So với `9098908`, commit này ghi đúng 13 tài liệu 028–040. Chưa xác minh trực tiếp GitHub hoặc máy khác.
- Cập nhật [H1](../decisions/ADR-0007.md) và tạm dừng UX/UI để thảo luận [Force Stop](../decisions/ADR-0008.md). Kn45nb chọn 1B để Core 0 có thể mở rộng tính năng. Chưa chọn Stack.
- Đã đối chiếu mã SDK, scheduler và đường truyền DMA. Rủi ro khởi động lại là phân tích từ mã, chưa thử trên bo. Duyệt 041–051 chỉ lưu 11 tài liệu local. Chưa viết firmware, build, nạp hoặc chạy ca thử.

## Phiên 26/12/2026 · KN45N-RC14-UD

- Đầu phiên, nhánh `Menu-task-🤯` sạch tại `9098908`. So với `0221dba`, commit này ghi đúng 13 tệp Context 015–027. Chưa kiểm tra trực tiếp GitHub hoặc checkout khác.
- Chốt [animation và chuyển mục](../decisions/ADR-0006.md), [phản hồi B và H1](../decisions/ADR-0007.md) cùng [phạm vi Task0 và TaskTemplate](../modules/INDEX.md#tasktemplate). Quy tắc giữ B ép hủy từ mọi mục không đổi.
- Kn45nb duyệt 028–040 cho 13 tệp tài liệu tại local. Chưa thay firmware, build, chạy ca thử hay đo trên bo. Tiếp theo [xác nhận Busy và ưu tiên H1](../HANDOFF.md#tiếp-tục-uxui-core-0), rồi thảo luận Footer.

## Phiên 24/12/2026 · KN45N-RC14-UD

- Mở đủ 6/6 Extended Core tại nhánh `Menu-task-🤯`, working tree đầu phiên sạch. Commit `0221dba` đã ghi Context v2 và AGENTS. So với `9591329`, không có thay đổi trong main.c, .mod, .lib và CMakeLists.txt. Tham chiếu upstream local cùng mốc, chưa xác minh GitHub hay máy khác.
- Đối chiếu mã quét GPIO, scheduler, Task1, Task2 và SSD1308. Đầu phiên kiểm tra 329 lượt đường dẫn nội bộ trong 22 tài liệu Active gồm AGENTS, không thấy thiếu đích. Đây là kết quả trước đợt ghi 015–027.
- Q&A chốt [bố cục, icon, text](../decisions/ADR-0004.md) và [Runtime Data, ép hủy](../decisions/ADR-0005.md). Bước tiếp theo là animation icon, viền và cách tích hợp TaskTemplate. Xem [bàn giao](../HANDOFF.md).
- Kn45nb duyệt 015–027 cho 13 tài liệu local. Phiên này không viết firmware, build, nạp hay đo trên bo. Các mục bên dưới ghi lại trạng thái lịch sử tại thời điểm tương ứng.

## Tổng quan ngày 16/12/2026

**Shared Project Context v2 đã hoàn tất trong checkout** `Menu-task-🤯` tại HEAD `9591329`. Đủ 6/6 tài liệu Extended Core. Các thay đổi v2 chưa commit.

**Công việc firmware** đang ở bước thảo luận UX/UI menu Core 0. Mã vẫn chạy theo thiết kế thử hai OLED. Xem [hiện trạng và mục tiêu](../PROJECT.md) cùng [các lựa chọn còn mở](../management/BACKLOG.md).

| Milestone | Phase | Trạng thái và điều kiện tiếp theo |
| --- | --- | --- |
| Firmware thử hai OLED | Tích hợp mã | Hoàn thành hợp nhất PR #3. Còn thiếu số đo thực tế trên Pico. |
| Menu Core 0 | Thiết kế | Đang thảo luận. Cần chốt bố cục, chuyển động, font và cách báo trạng thái. |
| Shared Project Context v1 | Bàn giao | Đã ghi vào Git tại `9591329`. |
| Shared Project Context v2 | Hoàn tất local | Đã chuyển nguồn theo [INDEX](../INDEX.md#ánh-xạ-khi-chuyển-đổi). |
| Đồng bộ v2 giữa các Device | Phát hành | Chưa xác minh trên máy khác. Cần duyệt commit và đồng bộ nhánh theo [quyền Git](../governance/PERMISSIONS.md#git-và-github). |

**Bị chặn** chỉ dùng khi có trở ngại cụ thể khiến phần việc đã duyệt không thể tiếp tục. Ghi rõ nguyên nhân, phần bị ảnh hưởng và điều kiện gỡ chặn. Tại mốc 010, các tệp tiếp theo đang chờ duyệt riêng.

## Trạng thái module

Bảng dưới ghi nhận ngày 16/12. Mã ứng dụng vẫn giữ nguyên tại `0221dba`. Phần thiết kế mới theo hai ADR ngày 24/12.

| Thành phần | Đã có trong mã | Phần còn lại |
| --- | --- | --- |
| [Core 0](../../main.c) | Quét nút theo lịch 1 ms, A/B gọi Task1/2, ButtonC yêu cầu dừng, LED báo trạng thái. | Triển khai PIO + DMA và menu OLED riêng sau khi chốt thiết kế. |
| [Bộ điều phối Core 1](../../.mod/Task/task.c) | Chạy từng bước của một task, đồng bộ bàn giao và dừng. | Xác định phản hồi trạng thái cho menu và yêu cầu ép dừng đúng lượt. |
| [Task1](../../.mod/Task1/task1.c) và [Task2](../../.mod/Task2/task2.c) | Task1 thử hai màn DMA. Task2 thử thời gian tối đa 1.000 ms. | Chốt nội dung mới cho Task1–3 và điểm dừng an toàn từng task. Task3 chưa có trong mã. |
| [SSD1308](../../.lib/SSD1308/ssd1308.c) | Truyền bất đồng bộ, theo dõi DMA và I²C, vẽ số giây. | Chốt cách dựng chữ và icon, xử lý lỗi từng màn, kiểm chứng trên bo. |

Đã chốt menu vòng tròn, cuộn cố định 300 ms/mục, quy tắc nút và năm hiệu ứng. Xem [quyết định Core 0](../decisions/INDEX.md#đã-xác-nhận) và [ngưỡng Input](../decisions/ADR-0002.md#input-và-điều-hướng). Các thông số còn đề xuất cần được xác nhận trước khi triển khai.

## Mốc trước khi tạo bộ nhớ

| Ngày | Commit | Kết quả |
| --- | --- | --- |
| 08/12/2026 | `74acc57` | Thêm bộ điều phối vòng đời liên core. |
| 08/12/2026 | `7ade33e`, `12f7b32` | Chuyển Task1 và Task2 sang vòng đời chung. |
| 08/12/2026 | `f39f3a1`, `948989e` | Bổ sung DMA, vẽ giây và làm rõ hành vi hiển thị thử. |
| 13/12/2026 | `44abe6e`, `5b8092b` | Hợp nhất PR #3 từ `2OLED` và thêm [tài liệu bàn giao](../../PROJECT_CONTEXT.md). |

## Phiên thiết lập bộ nhớ · 2026-12-13 · KN45N-RC14-UD

Lúc bắt đầu, checkout `Menu-task-🤯` sạch tại `5b8092b`. Các tham chiếu local `main`, `origin/main` và `origin/Menu-task-🤯` cùng mốc. Phiên này đã rà mã ứng dụng, driver, build, quy ước, tài liệu, lịch sử Git và hội thoại có sẵn. Kết quả gồm AGENTS và tám tài liệu gốc trong `.context/`, phân biệt firmware hiện có, yêu cầu menu và các phương án đề xuất. Commit `9591329` ghi nhận bộ nhớ dùng chung.

## Chuyển đổi v2 · 2026-12-16 · KN45N-RC14-UD

| Phê duyệt | Nhóm | Kết quả trong checkout |
| --- | --- | --- |
| 001–002 | Điều phối | [AGENTS](../../AGENTS.md) và [INDEX](../INDEX.md) quy định cách mở phiên, đọc tài liệu và phê duyệt. |
| 003–005 | Governance | [Quyền](../governance/PERMISSIONS.md), [bảo mật](../governance/SECURITY.md) và [phạm vi truy cập](../governance/ACCESS_POLICY.md) dùng chung trên mọi Device. |
| 006–008 | Conventions | [Quy trình](../conventions/WORKFLOW.md), [lập trình](../conventions/CODING.md) và [tài liệu](../conventions/DOCUMENTATION.md). Bảy quy ước C gốc đã được đối chiếu ở lượt 007. |
| 009–010 | Extended Core | [PROJECT](../PROJECT.md) ghi kiến trúc và mục tiêu. Bản PROGRESS này chuyển lịch sử sang `management/`. |
| 011–013 | Khởi động | HANDOFF hoàn tất 6/6, INDEX và AGENTS đồng bộ đường dẫn và chính sách đa Device. |
| 014 và phần còn lại theo quyền một lần | Hoàn tất kiến trúc | Sửa liên kết PROJECT, chuyển nguồn theo [ánh xạ](../INDEX.md#ánh-xạ-khi-chuyển-đổi), thêm [luồng hệ thống](../architecture/SYSTEM.md), [module](../modules/INDEX.md), [ca kiểm thử](../verification/CORE0.md) và cập nhật bàn giao. |

Giữ nguyên nội dung sáu bản lịch sử và bảy quy ước C. Kiểm tra metadata, ID, liên kết, heading và phạm vi thay đổi ở local. Quyền tự duyệt chỉ áp dụng cho đợt hoàn tất kiến trúc này.

## Bằng chứng và giới hạn kiểm chứng

- **Lịch sử build.** Bàn giao trước đây ghi nhận build thành công và thử một số ca vòng đời trên máy. Chưa xác nhận Device thực hiện và log từng ca. Xem [ghi nhớ kỹ thuật](../knowledge/MEMORY.md#sự-cố-và-bằng-chứng).
- **Phiên tài liệu.** Ngày 13/12 và toàn bộ đợt chuyển đổi v2 tập trung vào tài liệu, trạng thái Git và đối chiếu mã. Chưa build lại, nạp hoặc đo trên Pico trong các lượt này.
- **Sau triển khai.** Cần đo FPS và độ trễ nút, thử tràn bộ đệm, kiểm tra các ngưỡng nhấn, hủy B và xác minh hành vi dừng. Ghi kèm firmware, môi trường, điều kiện và kết quả từng phép thử theo [quy trình kiểm chứng](../conventions/WORKFLOW.md#thực-thi-và-kiểm-chứng).
- **Khi đổi máy.** Xác minh branch, HEAD, thay đổi cục bộ và commit thực sự chứa tài liệu trên nhánh chia sẻ. Các tham chiếu remote trong checkout phản ánh lần cập nhật local gần nhất.
