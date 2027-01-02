---
id: CTX-TBB-CONV-WORKFLOW-001
title: "Quy trình chuyển tiếp cho Template_Project_Kn45nb"
version: "3.3.0"
status: Active
owner: Kn45nb
language: vi
category: Conventions
updated_at: "2027-01-02T20:44:38+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Quy trình làm việc

Đây là bước 4 của [Extended Core](../INDEX.md#extended-core). Áp dụng cho mọi nhiệm vụ trên mọi Device. AI chủ động phân tích và đề xuất. Kn45nb quyết định các lựa chọn quan trọng và duyệt phạm vi thực thi.

Đọc đầy đủ [Core · Quy trình làm việc](../../.core/rules/workflow/GUIDE.md) cùng tệp này trước khi áp dụng. Giữ các giới hạn riêng của Project. Nếu thiếu nguồn hoặc có xung đột, dừng phần phụ thuộc và báo để đối chiếu.

## Mục đích phiên

Đọc đủ [Adaptive Context](../architecture/ADAPTIVE_CONTEXT.md) trước khi thao tác. Dùng Extended Core khi Resolver lỗi. Xác định mục tiêu từ yêu cầu của người dùng và checkout. Tên thư mục hoặc việc vừa clone chưa đủ để quyết định đặt lại Context.

| Trường hợp | Hành động |
| --- | --- |
| Tiếp tục phát triển Template gốc | Đối chiếu [bàn giao](../HANDOFF.md) và lịch STD của Template. Giữ lịch sử và quyền theo phạm vi hiện hành. |
| Khởi tạo dự án con | Xác nhận tên, mục tiêu, thư mục đích và Platform. Phân loại theo [Manifest](../../PLATFORM_MANIFEST.md), liệt kê từng tệp cần thay và trình duyệt trước khi ghi. |
| Mở lại dự án con đã có Context riêng | Dùng mục tiêu, quyền, bộ đếm và bàn giao của dự án đó. Giữ phần người dùng đã thay đổi. |

Nếu thiếu thông tin làm thay đổi phạm vi, hỏi trước khi ghi. Sau khi khởi tạo được duyệt, kiểm tra mục tiêu, liên kết, công việc đầu tiên và quyền của dự án con. Không mang theo phiên, số câu, phân công, lịch sử phê duyệt hoặc kết quả build của bản gốc. Quy trình hiện tại thực hiện thủ công.

## Khởi động phiên

Áp dụng [Khởi động phiên](../../.core/rules/workflow/GUIDE.md#khởi-động-phiên). Khi cần dự phòng, đọc [Extended Core](../INDEX.md#extended-core), đối chiếu [phạm vi](../governance/ACCESS_POLICY.md) và tiếp tục từ [tiến độ](../management/PROGRESS.md) đến [bàn giao](../HANDOFF.md).

## Q&A và xác định kết quả

Áp dụng [Q&A và xác định kết quả](../../.core/rules/workflow/GUIDE.md#qa-và-xác-định-kết-quả).

## Cập nhật sau mỗi 10 câu thảo luận

Áp dụng [Cập nhật sau mỗi 10 câu thảo luận](../../.core/rules/workflow/GUIDE.md#cập-nhật-sau-mỗi-10-câu-thảo-luận) theo [ADR-0013](../decisions/ADR-0013.md) và [ADR-0014](../decisions/ADR-0014.md).

Đọc [STD-Q25](../decisions/ADR-0021.md) và [cách tra cứu](../../README.md#lifecycle-và-qa). Với Template gốc, giữ STD-Q01–Q24 qua baseline có nguồn. Từ STD-Q25, trình từng tệp Question, ALLOCATE và QA_EVENT. Khi đổi câu trả lời, giữ UID và thêm sự kiện REVISE. Câu đổi Code, đổi Session hoặc đồng bộ lại cùng UID chỉ tính một lần. Giữ Q1–Q6 của TheBatteryB làm lịch sử riêng.

Khi phát hiện câu có khả năng trùng, đánh dấu REVIEW và trình xác nhận. Ghi MERGE kèm UID đích nếu gộp hoặc CONCLUDE nếu giữ riêng. Đối chiếu các mã tạm theo [STD-Q24](../decisions/ADR-0020.md). Với từng mốc đến hạn, nêu phạm vi, số đã chốt và điểm còn thiếu. Trình duyệt riêng tài liệu và hồ sơ CHECKPOINT có bằng chứng trước khi ghi COMPLETED. Cập nhật sớm không đổi chu kỳ. Không tiếp tục qua mốc chưa rà.

## Phân tích và phê duyệt

Thực hiện theo [Phân tích và phê duyệt](../../.core/rules/workflow/GUIDE.md#phân-tích-và-phê-duyệt). Đối chiếu [12 nguyên tắc](../../AGENTS.md#nguyên-tắc-kỹ-thuật) và [quyền](../governance/PERMISSIONS.md).

## Thực thi và kiểm chứng

Áp dụng [Thực thi và kiểm chứng](../../.core/rules/workflow/GUIDE.md#thực-thi-và-kiểm-chứng). Phân biệt kiểm tra tĩnh, build, thử trên máy và đo trên bo. Rà [bảo mật](../governance/SECURITY.md) trước khi ghi bằng chứng.

## Thay đổi yêu cầu, lỗi và tạm dừng

Áp dụng [Thay đổi yêu cầu, lỗi và tạm dừng](../../.core/rules/workflow/GUIDE.md#thay-đổi-yêu-cầu-lỗi-và-tạm-dừng).

## Hoàn thành và bàn giao

Áp dụng [Hoàn thành và bàn giao](../../.core/rules/workflow/GUIDE.md#hoàn-thành-và-bàn-giao). Trình riêng [PROGRESS](../management/PROGRESS.md), [BACKLOG](../management/BACKLOG.md) và [HANDOFF](../HANDOFF.md) theo [AGENTS](../../AGENTS.md#cập-nhật-và-bàn-giao).

## Đối chiếu phê duyệt

Theo [Hybrid Approval](../architecture/HYBRID_APPROVAL.md), tách đề xuất, quyết định, kiểm tra và kết quả. Đọc lại nguồn trước ghi. Dừng phần bị đổi hoặc thiếu bằng chứng.
