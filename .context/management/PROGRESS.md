---
id: CTX-TBB-PROGRESS-001
title: "Tiến độ và bằng chứng"
version: "1.18.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2027-01-02T20:44:38+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
document_mode: HYBRID
report: PROGRESS
---

# Tiến độ và bằng chứng

## P5.8.4 · Adaptive Context

<!-- CORE:BEGIN PROGRESS sha256=ba91e5033cd19b82bd3e15d0b42fc8e453dd27c43a8104d25a0395f190ccfd5c -->
Đã hoàn thành 0/7 Task/Subtask có Lifecycle.
<!-- CORE:END PROGRESS -->

[Q-036](../records/questions/01a2d6a4-d067-712a-ba03-747d0a9798f6.yaml) chọn C/C/C. Xem [kết quả và số đo](../verification/P5_8_4_RESULTS.md).

## P5.8.3 · Hybrid SSOT

[Q-035](../records/questions/01a2d691-fafe-772c-a58f-fc7f1d70490a.yaml) chọn C/C. [Kết quả kỹ thuật](../verification/P5_8_3_RESULTS.md) và trạng thái đóng việc được theo dõi riêng.

## P5.8.2 · Hybrid Approval

- [Q-034](../records/questions/01a2d3f5-f2a3-7287-aa05-a139b37683a2.yaml) chọn C/C. [SUB-005](../records/subtasks/01a2d3f5-f2a3-7287-aa05-a135df038723.yaml) ACTIVE / CLOSURE. [Kiểm thử](../verification/P5_8_2_RESULTS.md) đạt 150 + 50. Giữ RUL-005.

## P5.8.1 · Profile Engine

- Mốc đầu main sạch 204bb42. Kn45nb chọn C/C và duyệt 536–592. [STD-Q33](../decisions/ADR-0029.md) và [Q-033](../records/questions/01a2d3d4-e9c5-712b-909c-c30f9a33e968.yaml) thuộc Project. 33 câu, mốc tiếp theo 40.
- [SUB-004](../records/subtasks/01a2d3d4-e9c5-712b-909c-c30bc35abdcb.yaml) thuộc TSK-001, ACTIVE / CLOSURE, chưa có Approval Record. [Kết quả](../verification/P5_8_1_RESULTS.md) đạt 129 hồi quy và 46 tích hợp trước và sau chuyển đổi. Giữ 84 UID cũ, thêm 6 Profile và 10 UID hồ sơ, sự kiện. Có 25 Record, 25 Code Event, 27 Rule.
- Core 0.8.0 đang phát triển cho 0.9.0. Project schema 0.9.0. Không triển khai P5.8.2, không tự cấp quyền hoặc thay đổi Git.

## P5.7 · Chuẩn hóa kiến trúc

- Kn45nb duyệt 482–535 thay 454–481. Mốc đầu vào main sạch tại 6fca9cb. Mục 483 xác minh sửa MOVE 452–453 đạt 93/93 hồi quy và 46/46 tích hợp. [Core 0.8.0](../../.core/CHANGELOG.md) giữ schema và 27 Rule. Xem [bằng chứng](../verification/P5_RESULTS.md).
- [SES-002](../records/sessions/01a2d3ab-b411-77ae-a0b1-cf43b81799d5.yaml) và [VER-002](../records/verifications/01a2d3ab-b411-77ae-a0b1-cf45f213a3b6.yaml) thuộc SUB-003. Giữ VER-001 FAILED. SUB-003 ACTIVE / CLOSURE, còn thiếu Approval. TSK-001 chưa đóng.
- Bổ sung sáu [ADR](../decisions/INDEX.md), Q-027–Q-032 ở Project và [Checkpoint 30](../qa/checkpoints/01a2d3ab-b411-77ae-a0b1-cf5aee65e737.yaml) với [bằng chứng rà soát](../verification/STD_Q30_REVIEW.md). Python đi kèm sinh 24 UUIDv7. Tổng 84 UID, 21 Record, 21 Code Event. Không sửa baseline 24. Project 32 câu, mốc tiếp theo 40.
- [Tổng quan](../architecture/TEMPLATE_OVERVIEW.md), [kế hoạch chuyển đổi](../architecture/P5_8_MIGRATION.md) và [ma trận nghiệm thu](../architecture/P5_9_ACCEPTANCE.md) là tài liệu thiết kế. Chưa triển khai P5.8. Kn45nb tự kiểm tra và đồng bộ qua GitHub Desktop.

Mục 534 xác nhận Core 0.8.0 đạt 139/139, 21 sự kiện Code và 0 xung đột. Đối chiếu đủ 60 UID cũ và 24 UID mới, 56 tài liệu, 638 liên kết. Git diff check đạt. Phạm vi 49 tệp gồm 16 cập nhật và 33 tệp mới, chưa stage. Chưa chạy P5.9, Git sync hay thử phần cứng.

## P5.6 · Kiểm chứng tổng hợp

- Kn45nb chốt [STD-Q26 C](../decisions/ADR-0022.md), duyệt 396–451. Trên main tại 1937a9e với 91 tệp local có trước, chạy hồi quy 88/88 và [tích hợp](../verification/P5_RESULTS.md) hai lượt 43/46 rồi 45/46. V05.09 còn lỗi quyền sau MOVE. Giữ Core 0.7.0. Dừng trước P6.
- Giữ 50 UID, thêm 10 UUIDv7 cho SUB-003, Session, Verification, Q-026 và sáu sự kiện. VER-001 FAILED. Chưa đóng TSK-001. Sau ghi, kiểm tra CLI đạt, 13 hồ sơ, 13 sự kiện Code, không xung đột, 88/88 hồi quy. Project có 26 câu, còn 4 tới mốc 30.
- Đã lập [tổng quan](../architecture/TEMPLATE_OVERVIEW.md). Chưa kiểm thử hai máy thật hoặc firmware. Kn45nb tự commit và push.

## P5.5 · Lifecycle và Q&A

Kn45nb xác nhận [STD-Q25](../decisions/ADR-0021.md) phương án C và duyệt 309–395. Bắt đầu trên [RC14](../devices/KN45N-RC14-UD.md), main tại `1937a9e`, với 41 tệp P5.4 chưa commit. Kn45nb tự commit và push.

- [Core 0.7.0](../../.core/CHANGELOG.md) có 27 Rule. Giữ 34 UID hiện hữu. Python 3.14.11 trong repo cấp 6 UID Rule, 3 UID hồ sơ, 1 UID baseline và 6 UID sự kiện. Tổng 50 UID. Chưa tạo hồ sơ Approval hay Verification chính thức.
- [SUB-002](../records/subtasks/01a2d22c-827d-707c-9a8a-a48b1b6247f4.yaml) và [phiên P5.5](../records/sessions/01a2d22c-827d-707c-9a8a-a48cf35c7a43.yaml) dùng Code provisional. BR-001, TSK-001 và SUB-002 có Lifecycle. SUB-001 giữ lịch sử P5.3 và thông tin bàn giao tại SES-001 thuộc SUB-001. Không hồi tố kết quả hoặc quyền. Chưa đánh dấu COMPLETED cho P5.
- Đối chiếu [baseline 24](../qa/baselines/01a2d22c-827d-707c-9a8a-a48efb96fc80.yaml) với lịch sử STD-Q10, STD-Q20 và ADR đến STD-Q24. [Q-025](../records/questions/01a2d22c-827d-707c-9a8a-a48df12ac2a4.yaml) gắn STD-Q25 đã chốt. Project đạt 25, mốc 10 và 20 đã lưu, mốc tiếp theo STD-Q30, không tồn đọng. Câu tiếp theo STD-Q26. Các phạm vi còn lại chưa có kết luận riêng.
- 380–389. 88 kiểm thử đạt, gồm chặn đóng thiếu bằng chứng, giữ Phase, kiểm tra thời hạn và thu hồi, sai Device, sai tài nguyên, kiểm tra lại phiên bản, đếm riêng và mô phỏng đồng bộ 9 lên 11. Doctor và các CLI chạy được với PATH chỉ có System32, PYTHONHOME và PYTHONPATH trỏ tới đường dẫn không tồn tại. Chưa nghiệm thu tổng hợp V04–V07 hoặc thử đồng bộ máy thật.

## P5.4 · Scoped Code và chuyển phạm vi

Kn45nb chốt [STD-Q24](../decisions/ADR-0020.md) phương án C, duyệt 257–308. Bắt đầu trên [RC14](../devices/KN45N-RC14-UD.md), main sạch tại `1937a9e`. [Core 0.6.0](../../.core/CHANGELOG.md) giữ nguyên schema Records 0.5.0 và Rule Policy 0.4.0.

- Đối chiếu sáu hồ sơ với commit local và lịch sử đường dẫn. BASIC có một Device đăng ký. Giữ nguyên 28 UID cũ và các Code. Python 3.14.11 trong repo cấp sáu UID [BASELINE](../events/codes/), tổng 34 UID. Xác nhận sáu Code tại phạm vi local, riêng PRJ-001 không xác nhận liên dự án.
- 294–302. 62 kiểm thử đạt. Mô phỏng cấp qua 999, mã ngừng dùng, trùng Code giữa hai Device, khác nội dung cùng UID, hai bên đã công bố, lịch sử thiếu, phân nhánh, cập nhật dở dang và phương án đã cũ. Thử chuyển Task và Subtask trong bộ nhớ, giữ UID, tính lại đường dẫn, kiểm tra Device và giới hạn tài nguyên.
- Doctor, Identity, Rules, Records và Codes hoạt động với Python đóng gói. Sáu hồ sơ và sáu sự kiện khớp. Không có xung đột. Số Task tiếp theo tại BR-001 được đề xuất là TSK-002, chưa cấp.
- Chỉ ghi dữ liệu BASELINE và xác nhận được duyệt. Apply cho đổi số và chuyển phạm vi được thử bằng bộ ghi trong bộ nhớ. Chưa chạy Apply trên dữ liệu thật hay đồng bộ hai máy. Chưa nghiệm thu tổng hợp V04–V07. Kn45nb tự commit và push.

## P5.3 · Hồ sơ công việc

Kn45nb xác nhận [STD-Q23](../decisions/ADR-0019.md) phương án C và duyệt 212–256. Bắt đầu trên [RC14](../devices/KN45N-RC14-UD.md), main tại `38e144f`, với 72 tệp P5.1–P5.2 thay đổi local. Kn45nb tự commit và push.

- 212–234. [Core 0.5.0](../../.core/CHANGELOG.md) có sáu schema và mẫu, [CLI chỉ đọc](../../README.md#tra-cứu-hồ-sơ-công-việc) và kiểm tra quan hệ. Giữ Rule Policy 0.4.0.
- 235–242. Python 3.14.11 trong repo đã cấp sáu UUIDv7 chính thức cho PRJ-001, BR-001, TSK-001, SUB-001, SES-001 và DEV-001. Tổng 28 UID khác nhau gồm 22 UID quy tắc và RuleSet đã có. Các Code công việc là provisional. Không nhập lịch sử cũ.
- 243–250. Doctor, Identity và 40 kiểm thử đạt. Đã tra cả sáu hồ sơ bằng Code ngắn, đường dẫn đầy đủ và UID. TSK-999 bị từ chối với mã 2. Đã kiểm tra thiếu trường, sai Device, trùng UID, sai cha, Subtask cấp hai, vòng phụ thuộc, nhiều công việc trên một máy và hai máy cùng Branch bằng dữ liệu trong bộ nhớ. Chưa thử liên máy thật, chưa chạy nghiệm thu tổng hợp V04–V12.
- 251–256. Đã cập nhật phiên bản và bàn giao. Chưa tự cấp Code, thực thi Claim hay thay đổi bộ đếm Q&A. Tiếp tục theo [backlog](BACKLOG.md).

## P5.2 · Hybrid ID cho Rule Policy

Kn45nb xác nhận [STD-Q22](../decisions/ADR-0018.md) và duyệt 177–211. Bắt đầu trên [RC14](../devices/KN45N-RC14-UD.md), nhánh main tại `38e144f` với 56 tệp thay đổi của P5.1 chưa commit. Giữ nguyên các thay đổi đó. [Core 0.4.0](../../.core/CHANGELOG.md) dùng schema 0.4.0.

- 179–194 và 200–201. Python 3.14.11 trong repo qua identity.generate đã cấp 22 UUIDv7 duy nhất, gồm một [RuleSet Core](../../.core/rules/RULESET.yaml) và 21 Rule. So với HEAD, cả 21 giữ nguyên giá trị, kiểu, Policy, guide và tên cũ dưới trường key. Giữ PER-001–004.
- 195–199 và 202–205. Doctor, Identity và 25 kiểm thử đạt. Dữ liệu thử trong bộ nhớ kiểm tra trùng Code theo phạm vi, đổi Code, Key, nhóm, tham chiếu thiếu, định dạng cũ, sai quyền và xung đột V02–V03. CLI trên checkout Pico trả 21 quy tắc không lỗi. RUL-011 có giá trị 10 khi tra bằng UID, Code, Code kèm phạm vi và Key.
- Không cấp UID cho thực thể công việc. Chưa chạy V04–V12 hoặc thử liên máy. Kn45nb tự commit và push.

## P5.0 và P5.1 · Runtime và UUIDv7

Trên [RC14](../devices/KN45N-RC14-UD.md), `main` tại `38e144f`, sạch lúc bắt đầu. Đã ghi STD-Q21 theo [ADR-0017](../decisions/ADR-0017.md). Câu tiếp theo nếu có là STD-Q22, mốc rà mặc định STD-Q30.

- **145–148**. Python 3.13.1 thiếu uuid7. .NET 10.0.14 và Node.js 24.22.3 mỗi bên sinh 10.000 mã. Đủ 20.000 mã khác nhau, đúng dạng, version, variant và khoảng thời gian. Cùng mili giây có 4.976 và 4.911 lần giảm theo thứ tự từ điển. Không có lần giảm giữa hai mili giây khác nhau.
- **149–176**. [Core 0.3.0](../../.core/CHANGELOG.md) dùng [Python 3.14.11](../../.core/runtime/RUNTIME.yaml). SHA-256 của ZIP khớp Python.org. Đã so khớp 37 tệp, 24.545.714 byte, giữ giấy phép và xóa ZIP tạm.
- **167–168**. Python đóng gói sinh 100.000 mã trong bộ nhớ một tiến trình. Không trùng, sai định dạng, version, variant hay thời gian. 98.979 cặp liên tiếp cùng mili giây, 1.020 cặp khác mili giây, không có cặp giảm. Kết quả mẫu không bảo đảm thứ tự liên máy.
- **169–170**. PATH chỉ còn System32, PYTHONHOME và PYTHONPATH trỏ tới đường dẫn không tồn tại trong tiến trình thử. Doctor và identity --check đạt, CLI Pico trả 21 quy tắc không lỗi, 13 kiểm thử Rule Policy và 5 kiểm thử Identity đạt. Chưa ngắt mạng vật lý hoặc thử clone trên máy thứ hai. Chưa chạy V04–V12, chưa build hay thử bo trong đợt này.

Chưa cấp UID chính thức. Kn45nb tự commit và push.

## P4.0 và P4.1 · Rule Policy

Kn45nb duyệt 126–144. Bắt đầu từ `main` sạch tại `941f0e3` trên [RC14](../devices/KN45N-RC14-UD.md). [Core 0.2.0](../../.core/CHANGELOG.md) gồm 21 quy tắc trong sáu nhóm và công cụ kiểm tra năm Policy. Python 3.13.1 không có PyYAML hoặc jsonschema. Dùng cú pháp JSON của YAML 1.2 và thư viện chuẩn. Giữ Code tạm trong khi đợi P5.

- Chạy [12 kiểm thử](../../.core/scripts/tests/test_rules.py) thành công. V02 chặn sửa LOCKED và mở rộng RESTRICT_ONLY, kể cả mở lại quyền đã thu hẹp. V03 phát hiện hai giá trị thay thế xung đột ở cả hai thứ tự, báo nguồn và giữ kết quả độc lập.
- Dữ liệu Platform và Project trong V02–V03 được mô phỏng trong bộ nhớ. Khi chạy [CLI](../../README.md#kiểm-tra-rule-policy) với raspberry-pi-pico trên checkout thực tế, nhận 21 quy tắc, không có lỗi. Chưa có tùy chỉnh YAML riêng trên checkout này.
- Không cài thêm thư viện, không cấp UID, không thử build hoặc kết nối bo trong P4.

## P3.2 · SDK và môi trường build

Đợt 097–117 trên [RC14](../devices/KN45N-RC14-UD.md) bắt đầu từ `main` tại `ae240c0`. Đã chuyển 3.610 tệp (53.052.723 byte) sang `.platform/raspberry-pi-pico/sdk/pico-sdk-master/`. Đường dẫn tương đối và SHA-256 của từng tệp khớp trước khi bỏ bản cũ. CMake và VS Code dùng SDK trong repo. Giữ target, firmware, LIB và PIO. Xem [Manifest](../../PLATFORM_MANIFEST.md).

Kiểm kê 116 thấy Python 3.13.1. Chưa tìm thấy CMake, Ninja, arm-none-eabi-gcc, pioasm và picotool trong phạm vi đã kiểm tra. Không chạy 117 vì thiếu công cụ. Chưa có kết quả build hoặc thử bo. Theo dõi V10 ở P7.

## P3.3 · V01

118–125 đã đạt. Hai bản sao độc lập A và B khớp nguồn theo SHA-256 trên 3.665 tệp mỗi bản, trừ `.git`. Chỉ nâng Core A từ 0.1.0 lên 0.1.1-test bằng gói thử. Chỉ VERSION và CHANGELOG.md trong Core A thay đổi. Project và Platform của A, toàn bộ B và repo nguồn giữ nguyên trong phép thử. Kiểm tra 302 liên kết trong 35 tài liệu trên mỗi bản trước và sau nâng cấp. Đã dọn thư mục thử. Core gốc tại thời điểm V01 vẫn là 0.1.0.

## P3.0 · Rà phụ thuộc

Trên [RC14](../devices/KN45N-RC14-UD.md), nhánh `main` tại `76745f4`, working tree sạch lúc bắt đầu. 071–073 cho phép rà tĩnh 15 tệp cũ theo ba nhóm. Không chạy script, build hoặc kết nối thiết bị.

- **071 · Build và PIO.** CMake khai báo target TheBatteryB cho pico_w, dùng TheBatteryB.c và thư mục LIB, sinh header từ blink.pio, liên kết TinyUSB và CYW43. Hai khối cấu hình Extension cùng nạp pico-vscode.cmake nếu có. Bản import ở gốc khớp bản external của SDK sau chuẩn hóa xuống dòng. Import có thể đọc PICO_SDK_PATH từ môi trường và hỗ trợ tải khi bật PICO_SDK_FETCH_FROM_GIT. Không thấy tham chiếu cố định tới pico-sdk-master trong cấu hình gốc. Tệp .map là bản liệt kê cây thư mục cũ.
- **072 · IDE.** VS Code đặt PICO_SDK_PATH đến SDK trong thư mục người dùng. Phiên bản cấu hình khác SDK có trong repo. Cấu hình gồm Extension Pico, Ninja, compile_commands, tác vụ picotool và gỡ lỗi OpenOCD. Chưa xác minh phiên bản được chọn khi build. Xem [kiểm kê Platform](../../.platform/raspberry-pi-pico/PLATFORM.yaml).
- **073 · Firmware.** TheBatteryB.c dùng battery_logic.h, battery_acpi.h, battery_hid.h và usb_descriptors.h. battery_hid.h phụ thuộc battery_acpi.h, tệp này phụ thuộc battery_logic.h. tusb_config.h cấu hình TinyUSB cho RP2040. Giữ nguyên nhóm LIB và include path khi chưa thử build.

## P3.1 · Tách hướng dẫn và khai báo Platform

074–096 gồm 9 tệp mới và 14 tệp cập nhật. [Core 0.1.0](../../.core/CHANGELOG.md) chứa sáu hướng dẫn. Project giữ tài liệu đầu vào, điều kiện riêng và bảy quy tắc C. Platform lưu kiểm kê theo đường dẫn hiện tại. Giữ nguyên SDK, firmware, IDE và cấu hình build.

Kiểm chứng tĩnh gồm metadata, liên kết, ID, cặp hướng dẫn, tệp kiểm kê và phạm vi thay đổi. Kết quả các đợt sau được tổng hợp ở [P3](BACKLOG.md#p3--tách-core-platform-và-project). Kn45nb tự commit và push.

## P2 · Hoàn thành thiết kế

Kn45nb duyệt toàn bộ P2 và 064–070. Ghi Context trên [RC14](../devices/KN45N-RC14-UD.md), nhánh `main` tại `54ec797` (P1), working tree sạch trước khi ghi. Đã chốt và lưu đến STD-Q20. Câu tiếp theo nếu tiếp tục chuỗi STD là STD-Q21, mốc mặc định kế tiếp là STD-Q30.

| Mục | Kết quả |
| --- | --- |
| 064 | [ADR-0014](../decisions/ADR-0014.md) · STD-Q11–Q14, định danh và phạm vi cấp số |
| 065 | [ADR-0015](../decisions/ADR-0015.md) · STD-Q15–Q17, lưu trữ, vòng đời và kế thừa |
| 066 | [ADR-0016](../decisions/ADR-0016.md) · STD-Q18–Q20, phân công và phối hợp Device |
| 067–070 | [Chỉ mục ADR](../decisions/INDEX.md), tiến độ, [kế hoạch](BACKLOG.md) và [bàn giao](../HANDOFF.md) sang P3 |

Phạm vi kiểm chứng P2 gồm đối chiếu bản thiết kế đã duyệt, metadata, ID, liên kết, tiêu đề và đủ 12 ca trong kế hoạch. Chưa chạy ca nghiệm thu P3–P9, build, thử bo hoặc tạo Claim. Kn45nb tự commit và push.

## P1 · Chuẩn hóa Context

Kn45nb chọn phương án C theo [lộ trình P1–P9](../PROJECT.md#lộ-trình), duyệt 043–063 cho 20 tệp cập nhật và một hồ sơ Device mới. Thực hiện trên [RC14](../devices/KN45N-RC14-UD.md), nhánh `main` tại `c5170fa`, khi working tree đã có thay đổi local. Kn45nb tự commit và push.

- Đã phân biệt phát triển Template và khởi tạo dự án con trong hướng dẫn và Manifest. Ba chính sách áp dụng cho Template, giữ giới hạn truy cập firmware.
- Đã đánh dấu [bốn tài liệu lịch sử](../INDEX.md#lịch-sử-thebatteryb) là `Archived` tại chỗ, giữ ID và đường dẫn. Đã đối chiếu hai hồ sơ Device theo mốc quan sát.
- Kiểm tra tĩnh trên bộ tài liệu P1 gồm metadata, ID duy nhất, liên kết, heading và đường dẫn cho hai mục đích mở phiên. Chưa thử khởi tạo dự án con, build hoặc chạy trên bo.

P1 đã bàn giao sang P2 tại STD-Q11. Việc duyệt P1 không tăng bộ đếm STD.

## Chuyển bản Template sang main

Kn45nb duyệt 1A, 2A, 3B và 4A. Dùng nội dung `9e50319` để thay working tree của `main` tại `c5170fa` trong `Template_Project_Kn45nb`. Firmware tham khảo nằm ở gốc repo. Kn45nb tự commit và push. Những mốc nhánh và đường dẫn cũ dưới đây ghi lại lịch sử.

## Template_Project_Kn45nb · STD-Q01–Q10

Kn45nb duyệt 031–042 để ghi tài liệu local trên `New-Build`, máy `KN45N-RC14-UD`. Trước khi ghi, working tree sạch. HEAD và GitHub cùng ở `4e81e33`. Thư mục local khi đó là TheBatteryB.

| Phạm vi | Kết quả |
| --- | --- |
| STD-Q01–Q05 | [Core, Platform và quy tắc](../decisions/ADR-0012.md) |
| STD-Q06–Q10 | [Công việc, Device và bộ đếm](../decisions/ADR-0013.md) |
| Kiểm kê | [Manifest](../../PLATFORM_MANIFEST.md) đối chiếu cây Git, phiên bản SDK, thư viện và các đường dẫn bị bỏ qua |

Đợt này đã ghi đến STD-Q10 và bàn giao cho chuỗi STD-Q11–Q20. Chưa triển khai Core, Claim/Release hay bộ công cụ offline. Đợt này không build, thử bo hoặc thay đổi mã nguồn. Các mục dưới đây là lịch sử TheBatteryB.

## Rà soát 021–029 trên New-Build

Commit local `4714082` ghi đủ 20 tệp của đợt 001–020. Khi bắt đầu đợt dọn tài liệu trên KN45N-B550-ARP, working tree sạch. Chưa xác minh trực tiếp trạng thái GitHub.

Kn45nb chọn phương án A, giữ nguyên cây `TheBatteryB/`. Đã chuyển thông tin kỹ thuật từ bản bàn giao tại `4714082` sang [ghi chú](../knowledge/MEMORY.md) và [backlog](BACKLOG.md#kiểm-tra-trước-khi-tái-sử-dụng). Các nhận xét về HID và công cụ build là bằng chứng lịch sử. Đợt này chỉ cập nhật tài liệu local, chưa thử lại trên máy hoặc bo.

## Khởi tạo trên New-Build

Tại HEAD local `5fcdb14` trên [KN45N-B550-ARP](../devices/KN45N-B550-ARP.md), Kn45nb duyệt 001–020 và xác nhận tích hợp 5 tệp có sẵn, tạo 15 tệp còn thiếu trên New-Build. Nhánh này có bộ quản trị TheBatteryB riêng. Đợt này giữ nguyên bản bàn giao cũ và cây firmware tham khảo.

| Q&A | Kết quả đã xác nhận |
| --- | --- |
| Q1 | Pin vật lý, ưu tiên SMBus, hướng phụ cho desktop thiếu SMBus |
| Q2 | Kế thừa quy trình, khởi tạo lại kiến thức kỹ thuật và quyền theo dự án |
| Q3 | Đã có logic gốc, chưa build |
| Q4–Q5 | Chỉ tham khảo tệp chứa main trong cây cũ. Phạm vi sửa gồm AGENTS.md và .context/ |
| Q6 | [BMS trước, đo trực tiếp sau](../decisions/ADR-0011.md) |

## Bằng chứng và giới hạn

Trong [TheBatteryB.c](../../TheBatteryB.c), vòng lặp gọi `tud_task()`, cập nhật logic bằng `battery_logic_tick()` và gọi `battery_send_report()` theo lịch HID 250 ms. Các tên _BIX và _BST xuất hiện trong mã. Chưa có bằng chứng Windows nhận pin qua ACPI, SMBus hoặc HID.

Chưa build firmware mới, chưa xác minh giao tiếp với BMS, chưa nạp bo hoặc đo trên thiết bị. Các mục [V01–V08](../verification/BATTERY.md) đều chờ thực hiện. Xem [bàn giao](../HANDOFF.md).
