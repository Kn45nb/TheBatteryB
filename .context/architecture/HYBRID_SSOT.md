---
id: CTX-TPL-HYBRID-SSOT
title: "Hybrid SSOT · Nguồn và báo cáo"
version: "1.0.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T20:24:47+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Hybrid SSOT · Nguồn và báo cáo

YAML và Event giữ trạng thái, UID, quan hệ và chính sách. Markdown giữ mục tiêu, lý do, quyết định và phân tích. Git giữ lịch sử phiên bản và trạng thái checkout. Core tính Code đầy đủ, số câu và trạng thái phê duyệt từ nguồn đã kiểm tra. Không lấy bản hiển thị cũ làm đầu vào.

| Tài liệu | Chế độ | Phần tự động |
| --- | --- | --- |
| AGENTS, PROJECT.md, ADR, GUIDE, MEMORY và tài liệu cũ | AUTHORED | Không |
| README gốc | HYBRID | PROFILE |
| INDEX của Context | HYBRID | INDEX |
| HANDOFF | HYBRID | CHECKPOINT |
| PROGRESS | HYBRID | PROGRESS |
| BACKLOG | HYBRID | BACKLOG |
| Báo cáo CLI | GENERATED | TASKS, QA, APPROVALS |

Chạy `core.cmd reports --status` để xem từng tệp, `--validate` để kiểm tra và `--diff` để xem vùng cần cập nhật. Mã trả về 0 khi khớp, 1 khi nguồn đã thay đổi, 2 khi dữ liệu lỗi hoặc xung đột. Tra `--tasks`, `--qa`, `--approvals` khi cần. Không lưu báo cáo mặc định. SUB-001 chưa có Lifecycle nên không tính vào tiến độ và danh sách đang mở.

Mỗi tệp được quản lý có một trường document_mode và một trường report trong Front Matter phẳng. Với GENERATED lưu thành tệp, toàn bộ thân bài nằm trong một vùng. HYBRID giữ nguyên mọi byte ngoài vùng. Khi tạo mới, dùng regions.block sau duyệt. Không tự khôi phục dấu bị mất. SHA-256 tính trên tên vùng và nội dung chuẩn hóa LF để nhận biết sửa tay, không chứng minh danh tính.

CLI chỉ đọc. Host gọi commands.refresh với hàm đối chiếu phê duyệt cho đúng đường dẫn, bản gốc và bản xem trước. Core đọc lại nguồn và tệp trước khi thay thế. Khi báo CONFLICT, giữ bản hiện tại, đối chiếu khác biệt rồi trình lại. Không chạy hai lượt ghi đồng thời. Xem [kiểm chứng](../verification/P5_8_3_RESULTS.md).
