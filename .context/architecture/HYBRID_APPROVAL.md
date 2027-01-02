---
id: CTX-TPL-HYBRID-APPROVAL
title: "Hybrid Approval · Từ hội thoại đến quyền thực thi"
version: "1.0.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T08:12:45+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Hybrid Approval · Từ hội thoại đến quyền thực thi

1. **Proposal** ghi UID, version, mục đích, Project, công việc, revision, Session, Device, thời hạn và từng bộ item, operation, resource. Thay nội dung phải trình lại với UID mới. SHA-256 của JSON UTF-8 chuẩn hóa ràng buộc nội dung.
2. **Decision** lưu câu duyệt tối thiểu, người duyệt, nguồn và các item được chọn. Ví dụ User duyệt mục 1 trong đề xuất thêm a.c và b.c thì chỉ a.c được xét. Không suy diễn từ câu mơ hồ. Tách quyết định từ chối và duyệt thành các tập không giao nhau.
3. **Check** Host đối chiếu trực tiếp câu trả lời của User, gọi observe rồi check ngay trước thao tác. Kiểm tra scope, revision, Device, Session, Profile và thời gian. OBSERVED chỉ dùng trong phiên đó. Không nạp lại Observation từ tệp. Host chịu trách nhiệm xác nhận đúng người, ngữ nghĩa, dữ liệu thông thường và thời điểm thực. Không dùng dữ liệu do AI tự khai làm VERIFIED. Chưa tích hợp nguồn xác minh độc lập.
4. **Result** DECIDED mở chuỗi. PERFORMED tiêu thụ mục. FAILED, REVOKED hoặc COMPLETED kết thúc chuỗi. Ghi thêm bằng record_event chỉ sau duyệt tệp sự kiện và nội dung. Có lỗi ghi, thiếu mắt xích hoặc xung đột thì dừng, kiểm tra lại trước khi tiếp tục.

DESIGN chỉ duyệt thiết kế. EXECUTION xét từng thao tác. DELEGATION cần DELEGATED và đúng mục. EXCEPTION không vượt LOCKED. T1–T4 kết thúc theo [thời hạn](../../.core/rules/permissions/GUIDE.md) hoặc khi đổi máy, phiên, hết hạn hay thu hồi, tùy mốc sớm hơn. T5 giữ quy tắc đọc mặc định. Không tái sử dụng quyền ghi.

Cổng tự động chỉ xét READ, ADD, UPDATE trên tệp thông thường trong BASIC. Tệp quản trị, Git, SDK, firmware, thông tin nhạy cảm, lệnh và xóa cần quy trình riêng. UNVERIFIED, CONFLICT, INVALID đều không cho thực thi. Xem [CLI](../../README.md#hybrid-approval).
