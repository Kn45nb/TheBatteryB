---
id: CTX-CORE-CODING-001
title: "Quy ước lập trình"
version: "1.1.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-01T22:26:13+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Quy ước lập trình

## Module, API và dependency

- Mỗi module có trách nhiệm xác định được qua giao diện công khai. Giữ chi tiết triển khai và trạng thái nội bộ trong module sở hữu chúng. Dùng lại logic hiện có khi phù hợp với hành vi và vòng đời cần thiết.
- Mô tả hợp đồng API tại nơi khai báo. Nêu đầu vào, đầu ra, đơn vị, giới hạn, lỗi, tác dụng phụ và quyền sở hữu dữ liệu khi có liên quan. Với thao tác bất đồng bộ, chỉ rõ lúc nào yêu cầu được tiếp nhận, khi nào hoàn tất và khi nào caller được dùng lại bộ đệm.
- Trước khi thay đổi giao diện, tìm caller, dữ liệu đã lưu và cấu hình phụ thuộc. Giữ hành vi hiện có ngoài phần được duyệt. Nếu phải thay đổi tương thích, trình ảnh hưởng, cách chuyển đổi và phép kiểm tra cho cả dữ liệu cũ lẫn mới.
- Khi thêm dependency, đánh giá nguồn gốc, phiên bản, giấy phép, tài nguyên, khả năng thay thế và tác động lên build. Tuân thủ quyền môi trường và phạm vi tái sử dụng.

## Đặt tên và tổ chức mã

- Theo thuật ngữ nghiệp vụ và cách đặt tên nhất quán trong module. Phân biệt trạng thái, sự kiện và yêu cầu. Khi đơn vị dễ nhầm, thể hiện trong tên như `timeout_us`, `duration_ms` hoặc `frame_bytes`.
- Giữ phạm vi biến nhỏ nhất phù hợp với thời gian sống. Gom cấu hình có cùng ý nghĩa tại một nơi. Phân biệt giá trị cấu hình, giá trị tính toán và số đo thực tế.
- Tách hàm khi có nhiệm vụ riêng, điểm tái sử dụng hoặc điều kiện cần kiểm thử độc lập. Giữ luồng xử lý chính dễ theo dõi. Chú thích lý do, ràng buộc và trường hợp biên khó suy ra từ mã.
- Khi lựa chọn điểm mở rộng làm tăng đáng kể chi phí hoặc độ phức tạp, đối chiếu các phương án theo nguyên tắc kỹ thuật và trình quyết định trước khi triển khai.

## Tài nguyên, đồng bộ và lỗi

| Tình huống | Quy tắc |
| --- | --- |
| Cấp phát hoặc mượn tài nguyên | Xác định chủ sở hữu, thời điểm nhận và trả. Khi khởi tạo lỗi giữa chừng, chỉ thu hồi các tài nguyên đã nhận thành công. |
| Bộ nhớ và dữ liệu đầu vào | Kiểm tra độ dài, chỉ số, phạm vi số và phép tính kích thước trước khi truy cập. Duy trì thời gian sống của dữ liệu trong suốt thao tác bất đồng bộ. |
| Truy cập đồng thời | Xác định bên đọc, bên ghi và điểm bàn giao. Bảo vệ cập nhật liên quan trong cùng bước đồng bộ. Giữ thời gian khóa ngắn và đưa thao tác chờ dài ra ngoài khóa. |
| Hủy, lỗi hoặc thử lại | Xác định điểm dừng an toàn, trạng thái sau lỗi và điều kiện thử lại. Ngăn lặp tác dụng phụ khi kết quả lần trước chưa rõ. |
| Báo lỗi | Cho caller đủ thông tin để quyết định phục hồi hoặc dừng. Áp dụng quy tắc báo cáo dữ liệu cho log và chẩn đoán. |

## Kiểm chứng thay đổi

Kiểm tra qua điểm vào mà caller thực sự sử dụng. Chọn trường hợp theo rủi ro, gồm đường đi bình thường, biên, lỗi từng phần, hủy, chạy lại và cạnh tranh tài nguyên nếu có. Với lỗi đã tái hiện, so sánh kết quả trước và sau khi sửa. Dùng test hiện có và bổ sung ca kiểm tra khi cần bắt lỗi còn bỏ sót trong phạm vi được duyệt.

Đối chiếu diff, các tệp mới, API và cấu hình build. Báo bằng chứng đã thu được và phần chưa xác minh theo quy trình kiểm chứng.

## Mở rộng theo ngôn ngữ

Áp dụng quy ước chuyên biệt theo ngôn ngữ và phạm vi do Project xác định. Giữ quy ước của SDK, thư viện bên thứ ba và mã sinh tự động.

## Hybrid ID

| Code | Key | Policy |
| --- | --- | --- |
| [RUL-015](RULES.yaml) | coding.naming | OVERRIDABLE |
| [RUL-016](RULES.yaml) | coding.review_dependencies | LOCKED |
| [RUL-017](RULES.yaml) | coding.checks | EXTEND_ONLY |
