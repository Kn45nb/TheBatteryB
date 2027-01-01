---
id: CTX-TBB-PROJECT-001
title: "Template_Project_Kn45nb · Mục tiêu và phạm vi"
version: "2.9.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T00:32:55+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Template_Project_Kn45nb

Kn45nb dùng [main](https://github.com/Kn45nb/Template_Project_Kn45nb/tree/main) để xây dựng mẫu khởi tạo dự án phần mềm. Ưu tiên quy trình có thể dùng lại khi đổi nền tảng, máy làm việc hoặc phiên AI.

## Phạm vi hiện tại

- **Core** quản lý quy tắc chung và cách phối hợp. Mỗi dự án con giữ bản riêng đến khi chủ động nâng cấp. Xem [ADR-0012](decisions/ADR-0012.md).
- **Platform** tập hợp SDK, công cụ và quy tắc đặc thù. Raspberry Pi Pico (W) là ví dụ tùy chọn đầu tiên. Dùng [Manifest](../PLATFORM_MANIFEST.md) khi clone hoặc đổi nền tảng.
- **Project** lưu mục tiêu, dữ liệu và tùy chỉnh riêng. Xác định lại phạm vi, lịch sử và quyền cho dự án mới. Xem [ADR-0013](decisions/ADR-0013.md).

## Lộ trình

Kn45nb chọn hoàn thiện kiến trúc trước khi sử dụng chính thức. Bảng này mô tả mục tiêu từng giai đoạn. Xem [tiến độ](management/PROGRESS.md) để biết phần đã thực hiện và [backlog](management/BACKLOG.md) để biết việc tiếp theo.

| Giai đoạn | Kết quả cần đạt |
| --- | --- |
| P1 | Tách Context hiện hành khỏi tài liệu lịch sử và phân biệt hai cách dùng Template |
| P2 | Chốt thiết kế từ STD-Q11, bắt đầu với định danh khi nhiều Device cùng làm việc |
| P3 | Tách Core, Platform và dữ liệu Project để có thể nâng cấp riêng |
| P4 | Áp dụng Rule Policy cho quy tắc YAML, liên kết với hướng dẫn Markdown |
| P5 | Quản lý Branch, Task, Subtask, Device và Session |
| P6 | Phối hợp bằng Git, bổ sung Claim/Release cho chế độ Coordinated |
| P7 | Đóng gói và kiểm chứng môi trường Pico (W) offline |
| P8 | Khởi tạo dự án con với Context và quyền riêng |
| P9 | Thử trên bản clone mới, kiểm tra khả năng tái sử dụng và các phụ thuộc ngoài |

## Ranh giới sau P5.5

[Core 0.7.0](../.core/VERSION) gồm sáu nhóm quy tắc và [Python 3.14.11 Embeddable](../.core/runtime/README.md) cho Windows x64 theo [STD-Q21](decisions/ADR-0017.md). Nâng cấp theo [CHANGELOG](../.core/CHANGELOG.md) trên từng bản sao được duyệt. [Platform Pico (W)](../.platform/raspberry-pi-pico/PLATFORM.yaml) quản lý kiểm kê kỹ thuật. Project giữ chính sách riêng, lịch sử, công việc và cấu hình đang sử dụng. Từ P3.2, [SDK](../.platform/raspberry-pi-pico/sdk/pico-sdk-master/) nằm trong Platform. Cấu hình dự án và firmware tham khảo vẫn ở gốc repo.

Xem [cách chạy Rule Policy](../README.md#kiểm-tra-rule-policy) và [kết quả V01–V03](management/PROGRESS.md). Từ [P5.2](decisions/ADR-0018.md), một RuleSet và 21 quy tắc có UID chính thức. Schema Rule Policy giữ phiên bản 0.4.0.

Theo [STD-Q23](decisions/ADR-0019.md), [PROJECT.yaml](PROJECT.yaml) khai báo Project gốc, BASIC và Platform Pico. Sáu loại hồ sơ cơ sở dùng schema 0.5.0 và đọc được các trường bổ sung của P5.5. Theo [STD-Q24](decisions/ADR-0020.md), sáu Code đã được xác nhận dựa trên lịch sử local BASIC. Giữ nguyên UID. Sáu [sự kiện BASELINE](events/codes/) dùng schema 0.6.0. PRJ-001 chỉ xác nhận trong Template local. Cây hiển thị được dựng từ UID cha. [Session](records/sessions/) liên kết công việc với [Device](devices/INDEX.md). Lịch sử trước P5.3 vẫn ở Markdown. Xem [phần còn mở](management/BACKLOG.md#p3--tách-core-platform-và-project).

## Lifecycle và Q&A

Theo [STD-Q25](decisions/ADR-0021.md), Core có 27 Rule. RUL-022–027 quy định bốn tập giá trị và hai điều kiện bắt buộc. Hồ sơ công việc giữ trạng thái và giai đoạn. Từng bằng chứng phê duyệt và kiểm chứng có phạm vi riêng. Lịch sử câu hỏi và mốc rà Context dùng UID. [Hướng dẫn CLI](../README.md#lifecycle-và-qa) và [tiến độ](management/PROGRESS.md) giải thích dữ liệu hiện có.

## Nghiệm thu P5.6

Theo [STD-Q26](decisions/ADR-0022.md), dùng kiểm tra trong bộ nhớ và bản sao trên đĩa. [Kết quả](verification/P5_RESULTS.md) còn V05.09. Giữ phiên bản hiện tại và chờ Kn45nb rà [tổng quan](architecture/TEMPLATE_OVERVIEW.md) trước P6.

## Mục tiêu môi trường

Ưu tiên đóng gói các phụ thuộc được phép phân phối để máy mới có thể clone và build offline. Với từng phụ thuộc ngoài, cần ghi phiên bản đã thử, kiến trúc, mục đích, cách cài và cách xác minh. Chỉ xác nhận khả năng build sau khi thử trên checkout sạch. Hiện đang thiết kế, xem [tiến độ](management/PROGRESS.md).

## Nguồn gốc TheBatteryB

Mục tiêu phát triển bo và pin đã dừng. [ADR-0011](decisions/ADR-0011.md), [kiến trúc pin](architecture/SYSTEM.md) và [ghi chú kỹ thuật](knowledge/MEMORY.md) chỉ phục vụ tra cứu. Giữ ID tài liệu để truy vết. Trong mã firmware cũ chỉ đọc [TheBatteryB.c](../TheBatteryB.c) theo chính sách truy cập.
