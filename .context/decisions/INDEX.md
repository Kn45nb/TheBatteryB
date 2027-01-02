---
id: CTX-TBB-ADR-INDEX-001
title: "Quyết định của Template_Project_Kn45nb"
version: "1.14.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T20:44:38+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Quyết định của Template_Project_Kn45nb

## Quyết định hiện hành

| ADR | Mốc xác nhận | Phạm vi |
| --- | --- | --- |
| [0012](ADR-0012.md) | STD-Q01–Q05 | Core, Platform, kế thừa và định dạng quy tắc |
| [0013](ADR-0013.md) | STD-Q06–Q10 | Phân công, đồng bộ, vòng đời và Q&A |
| [0014](ADR-0014.md) | STD-Q11–Q14 | Hybrid ID, UUIDv7, Scoped Code và xử lý trùng mã |
| [0015](ADR-0015.md) | STD-Q15–Q17 | Cấu trúc lưu trữ, vòng đời và Rule Policy |
| [0016](ADR-0016.md) | STD-Q18–Q20 | Phân công, Claim/Release và bàn giao Session |
| [0017](ADR-0017.md) | STD-Q21 | Python Embeddable trong Core |
| [0018](ADR-0018.md) | STD-Q22 | Hybrid ID cho Rule Policy và phạm vi RuleSet |
| [0019](ADR-0019.md) | STD-Q23 | Khởi tạo sáu loại hồ sơ từ P5.3 |
| [0020](ADR-0020.md) | STD-Q24 | Scoped Code, sự kiện offline và chuyển phạm vi |
| [0021](ADR-0021.md) | STD-Q25 | Lifecycle, hiệu lực và Q&A theo phạm vi |
| [0022](ADR-0022.md) | STD-Q26 | Kiểm chứng tích hợp và [tổng quan trước P6](../architecture/TEMPLATE_OVERVIEW.md) |
| [0023](ADR-0023.md) | STD-Q27 | Management Profile |
| [0024](ADR-0024.md) | STD-Q28 | Hybrid Approval |
| [0025](ADR-0025.md) | STD-Q29 | Hybrid SSOT |
| [0026](ADR-0026.md) | STD-Q30 | Hybrid Adaptive Context |
| [0027](ADR-0027.md) | STD-Q31 | Hybrid Automation |
| [0028](ADR-0028.md) | STD-Q32 | Hybrid Responsibility |
| [0029](ADR-0029.md) | STD-Q33 | Profile Engine, tương thích và cấu hình Template gốc |
| [0030](ADR-0030.md) | STD-Q34 | Hybrid Approval và bằng chứng hội thoại |
| [0031](ADR-0031.md) | STD-Q35 | Phân loại tài liệu và bảo vệ nội dung khi sinh lại |
| [0032](ADR-0032.md) | STD-Q36 | Adaptive Context L0–L4, phạm vi và Cache |

STD-Q27–Q32 bổ sung cho 0012–0022. Q27–Q28 điều chỉnh mức quản trị và ủy quyền của Q06–Q10, Q16–Q18. Q29–Q30 làm rõ nguồn dữ liệu và thứ tự nạp của Q05, Q15 và Q20. Q31–Q32 phân việc cho các nghiệp vụ Q19 và Q23–Q26. Xem [kế hoạch chuyển đổi](../architecture/P5_8_MIGRATION.md) trước khi áp dụng.

P2 đã chốt thiết kế. Theo dõi [tiến độ](../management/PROGRESS.md) và [phạm vi P3](../management/BACKLOG.md#p3--tách-core-platform-và-project) để phân biệt quyết định với kết quả triển khai.

## Lịch sử TheBatteryB

[ADR-0011](ADR-0011.md) · `Archived` · Q6 đã chọn thử BMS trước, đo trực tiếp sau.

Giữ số 0011 theo danh sách đã duyệt để tránh trùng số 0001–0010 của dự án mẫu. ADR-0011 chỉ áp dụng cho bài toán pin cũ. Ghi đề xuất chưa chốt vào [backlog](../management/BACKLOG.md).
