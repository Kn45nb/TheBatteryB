---
id: CTX-TBB-INDEX-001
title: "Chỉ mục Context của Template_Project_Kn45nb"
version: "3.9.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T20:44:38+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
document_mode: HYBRID
report: INDEX
---

# Chỉ mục Context của Template_Project_Kn45nb

## Adaptive Context

Đọc AGENTS, INDEX và các chính sách bắt buộc. Chạy `core.cmd context --load` và đọc đủ L0–L1. Khi đã xác định công việc, thêm L2 theo UID hoặc Code và L3–L4 khi cần. Đọc cả hai phần quy ước liên quan trước khi viết mã hoặc tài liệu. Xem [hướng dẫn](architecture/ADAPTIVE_CONTEXT.md) và [STD-Q36](decisions/ADR-0032.md). Nếu Resolver lỗi, dùng đủ sáu bước dưới đây. Dừng phần thiếu dữ liệu bắt buộc.

## Extended Core

1. [AGENTS](../AGENTS.md) quy định cách làm việc.
2. [INDEX](INDEX.md) và ba chính sách về [quyền thao tác](governance/PERMISSIONS.md), [phạm vi truy cập](governance/ACCESS_POLICY.md) và [bảo mật](governance/SECURITY.md) là tài liệu bắt buộc.
3. [PROJECT](PROJECT.md) ghi mục tiêu Template và phạm vi Platform. Đối chiếu [PROJECT.yaml](PROJECT.yaml) để nhận diện Project và cấu hình đã chọn.
4. [WORKFLOW](conventions/WORKFLOW.md) quy định Q&A, phê duyệt và kiểm chứng.
5. [PROGRESS](management/PROGRESS.md) ghi bằng chứng hiện có.
6. [HANDOFF](HANDOFF.md) xác định điểm tiếp tục.

Sau đó đọc [cách trao đổi](knowledge/MEMORY.md#cách-trao-đổi) và [Device](devices/INDEX.md). Khi tài liệu khác mốc, đối chiếu nhánh, yêu cầu mới nhất và bằng chứng. Báo bất đồng trước khi ghi.

Kiểm tra gốc checkout, branch, HEAD và diff local. Nếu thiếu chính sách, tra nhánh và lịch sử trước khi đề xuất khôi phục. Không tự tạo lại tệp hoặc suy đoán quyền ghi.

## Nguồn Core và Platform

Trong bước 2 và bước 4, đọc đầy đủ hướng dẫn Core tương ứng ngay khi mở chính sách hoặc quy trình Project. Khi viết tài liệu hoặc mã, mở cả hai phần của quy ước liên quan. Giữ thứ tự Extended Core khi đọc thủ công. Nếu thiếu một nguồn bắt buộc, dừng phần phụ thuộc. Không tự suy ra quyền thay thế.

| Project | Core |
| --- | --- |
| [ACCESS_POLICY](governance/ACCESS_POLICY.md) | [Phạm vi truy cập](../.core/rules/access/GUIDE.md) |
| [PERMISSIONS](governance/PERMISSIONS.md) | [Quyền và phê duyệt](../.core/rules/permissions/GUIDE.md) |
| [SECURITY](governance/SECURITY.md) | [Bảo vệ dữ liệu](../.core/rules/security/GUIDE.md) |
| [WORKFLOW](conventions/WORKFLOW.md) | [Quy trình làm việc](../.core/rules/workflow/GUIDE.md) |
| [DOCUMENTATION](conventions/DOCUMENTATION.md) | [Quản lý tài liệu](../.core/rules/documentation/GUIDE.md) |
| [CODING](conventions/CODING.md) | [Quy ước lập trình](../.core/rules/coding/GUIDE.md) |

Đối chiếu [VERSION](../.core/VERSION), [CHANGELOG](../.core/CHANGELOG.md) và [kiểm kê Pico (W)](../.platform/raspberry-pi-pico/PLATFORM.yaml).

## Hồ sơ công việc

Đối chiếu [STD-Q23](decisions/ADR-0019.md) và [cách tra cứu](../README.md#tra-cứu-hồ-sơ-công-việc). Dùng UID để nối [Branch](records/branches/), [Task](records/tasks/), [Subtask](records/subtasks/), [Session](records/sessions/) và [Device](records/devices/). Kiểm tra [hồ sơ kỹ thuật](devices/INDEX.md) trước khi tiếp tục trên máy khác. Nếu thiếu hồ sơ hoặc sai UID, dừng phần phụ thuộc, không tự sinh lại UID.

## Đối chiếu Code

Xem [STD-Q24](decisions/ADR-0020.md), [sự kiện theo UID](events/codes/) và [lệnh kiểm tra](../README.md#lịch-sử-code). Khi trùng mã, giữ đủ hồ sơ, nạp lịch sử trước khi đề xuất đổi số hoặc chuyển phạm vi. Phương án và phê duyệt phải dùng UID cụ thể.

## Lifecycle và Q&A

Sau khi nhận diện đúng Project và Device, đối chiếu [STD-Q25](decisions/ADR-0021.md), [sự kiện vòng đời](events/lifecycle/), [câu hỏi](records/questions/), [lịch sử kết luận](events/qa/) và [baseline](qa/baselines/). Dùng [CLI](../README.md#lifecycle-và-qa) khi có quyền chạy. Không có hồ sơ Approval hoặc Verification không đồng nghĩa với được phép làm hoặc đã đạt.

## Nghiệm thu P5

Đọc [tổng quan Template](architecture/TEMPLATE_OVERVIEW.md), [STD-Q26](decisions/ADR-0022.md), [ma trận](verification/P5_ACCEPTANCE.md) và [kết quả](verification/P5_RESULTS.md). V05.09 đã đạt. SUB-003 còn thiếu hồ sơ Approval để đóng.

## P5.8.3 · Hybrid SSOT

<!-- CORE:BEGIN INDEX sha256=d84f3d3ac1d9a61133456c789f314f2d1ef8122e28c913a88557380fae719950 -->
37 hồ sơ · 8 Task/Subtask · 10 phạm vi Q&A
<!-- CORE:END INDEX -->

[STD-Q35](decisions/ADR-0031.md) · [Hướng dẫn](architecture/HYBRID_SSOT.md) · [Kết quả](verification/P5_8_3_RESULTS.md)

## P5.8.2 · Hybrid Approval

[STD-Q34](decisions/ADR-0030.md) · [Quy trình](architecture/HYBRID_APPROVAL.md) · [Kết quả](verification/P5_8_2_RESULTS.md). Tại P5.8.2, Project có 34 câu.

## P5.8.1 · Profile

Xem [STD-Q33](decisions/ADR-0029.md), [Profile Engine](architecture/PROFILE_SYSTEM.md), [CLI](../.core/profiles/README.md) và [kết quả](verification/P5_8_1_RESULTS.md). Project 0.9.0, ADVANCED + ASSISTED + BASIC, 33 câu. Mở `core.cmd profiles --explain` để kiểm tra giới hạn.

## P5.7 và bước tiếp theo

- Xem [STD-Q27–Q32](decisions/INDEX.md), [Checkpoint 30](verification/STD_Q30_REVIEW.md) và [bàn giao](HANDOFF.md). Project có 32 câu tại mốc P5.7.
- Đọc [bảng chuyển đổi](architecture/P5_8_MIGRATION.md) và [tiêu chí nghiệm thu](architecture/P5_9_ACCEPTANCE.md) trước khi trình duyệt P5.8.5. Giữ nguyên giới hạn quyền.

## Điều hướng theo nhiệm vụ

| Nhiệm vụ | Nguồn chính |
| --- | --- |
| Chọn giữa Template và dự án con | [Mục đích phiên](conventions/WORKFLOW.md#mục-đích-phiên) |
| Clone hoặc đổi Platform | [Manifest](../PLATFORM_MANIFEST.md) |
| Thiết kế Template | [Core](decisions/ADR-0012.md), [phối hợp Device](decisions/ADR-0013.md) và [backlog](management/BACKLOG.md) |
| Tra lựa chọn đã chốt | [Chỉ mục ADR](decisions/INDEX.md) |
| Kế hoạch hiện tại | [Lộ trình](PROJECT.md#lộ-trình) và [việc còn mở](management/BACKLOG.md) |
| Viết mã hoặc tài liệu | [CODING](conventions/CODING.md) và [DOCUMENTATION](conventions/DOCUMENTATION.md) |
| Đối chiếu firmware cũ và build | [USB HID](knowledge/MEMORY.md#firmware-tham-khảo-và-usb-hid) và [môi trường B550](knowledge/MEMORY.md#môi-trường-build-trên-b550) |
| Tiếp tục phiên | [Bàn giao](HANDOFF.md) và [tiến độ](management/PROGRESS.md) |

## Lịch sử TheBatteryB

Bốn tài liệu `Archived` giữ nguyên đường dẫn để tra cứu. Không dùng chúng để chọn công việc hoặc đặt tiêu chí nghiệm thu cho Template.

- [Kiến trúc pin](architecture/SYSTEM.md) và [module](modules/INDEX.md)
- [Quyết định Q6](decisions/ADR-0011.md) và [ca kiểm chứng pin](verification/BATTERY.md)

Tài liệu RBP_PicoW trên nhánh khác chỉ dùng để tham khảo. Không nhập kết quả build, lịch sử kỹ thuật, số câu hoặc quyền cũ vào dự án con.
