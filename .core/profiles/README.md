---
id: CTX-TPL-PROFILES-001
title: "Profile · Hướng dẫn sử dụng"
version: "1.0.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T07:35:52+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Profile · Hướng dẫn sử dụng

Chạy từ gốc checkout bằng runtime Windows x64 đi kèm. Mọi lệnh dưới đây chỉ đọc. Chọn đúng một tùy chọn chính.

```powershell
.\core.cmd profiles --list
.\core.cmd profiles --status
.\core.cmd profiles --validate
.\core.cmd profiles --effective
.\core.cmd profiles --explain
.\core.cmd profiles --matrix
.\core.cmd profiles --plan-migration --management ADVANCED --autonomy ASSISTED
```

| Lệnh | Cách đọc kết quả |
| --- | --- |
| --list | Tra Code, UID và Capability của sáu Profile |
| --status | Xem Project Schema, LEGACY hoặc CURRENT, cấu hình yêu cầu và giới hạn |
| --validate | Kiểm tra dữ liệu, tham chiếu, Rule và UID. Mã thoát khác 0 khi có lỗi |
| --effective | Xem kiểm tra đang áp dụng và chức năng chưa hỗ trợ |
| --explain | So sánh requested, resolved và effective. Tra restrictions với rule_sources để tìm UID, nguồn và giá trị Rule |
| --matrix | So sánh 18 tổ hợp. COORDINATED được nhận diện nhưng chưa có Claim thực tế |
| --plan-migration | Xem trước before, after và analysis. Giữ UID Project. Chưa thay thời gian cập nhật, không ghi tệp |

Nếu không chỉ định tùy chọn trục khi lập kế hoạch, giữ lựa chọn hiện tại hoặc dùng mặc định cho 0.5.0. Kế hoạch không cấp quyền. Không sửa UID để đổi tên. Khi có lỗi, kiểm tra [danh mục](CAPABILITIES.yaml), loại Profile, đường dẫn, UID và schema. Dữ liệu YAML dùng tập con JSON. Đối chiếu [kiến trúc](../../.context/architecture/PROFILE_SYSTEM.md) trước khi tùy chỉnh.

### Giá trị mặc định và giới hạn

Mẫu mới chọn [STANDARD](management/STANDARD.yaml) và [ASSISTED](autonomy/ASSISTED.yaml). Các lựa chọn khác gồm [ESSENTIAL](management/ESSENTIAL.yaml), [ADVANCED](management/ADVANCED.yaml), [MANUAL](autonomy/MANUAL.yaml) và [DELEGATED](autonomy/DELEGATED.yaml). BASIC là chế độ đồng bộ mặc định. Không tự đổi cấu hình Project cũ khi nâng Core. Kiểm tra phiên bản và quyền trước khi ghi.
