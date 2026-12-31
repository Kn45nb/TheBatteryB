---
id: CTX-VER-CORE0-001
title: "Kế hoạch kiểm thử menu Core 0"
version: "2.4.0"
status: Active
owner: Kn45nb
language: vi
category: Verification
updated_at: "2026-12-29T05:30:12+07:00"
updated_by: Codex
device: "KN45N-B550-ARP"
---

# Kế hoạch kiểm thử menu Core 0

**Chưa chạy.** Ca thử dự kiến cho [menu](../decisions/ADR-0001.md) và [Input](../decisions/ADR-0002.md). Chỉ triển khai khi có quyền tương ứng. Ghi kết quả vào [PROGRESS](../management/PROGRESS.md#bằng-chứng-và-giới-hạn-kiểm-chứng) kèm commit, Device, bản nạp, điều kiện, số lần thử, kết quả và sai lệch.

## Menu và Task0

Quyết định 44–49 ngày 29/12/2026. Đây là kế hoạch nghiệm thu, chưa có kết quả đo.

- **44A.** Giữ lịch tuyệt đối 30 FPS. Khi trễ, bỏ khung đã lỡ, không chạy bù, không tự giảm hiệu ứng. Mỗi lần bỏ khung vẫn là sai lệch phải ghi nhận khi kiểm thử.
- **45F tạm chốt.** Mục tiêu không bỏ khung trong bài thử tải đã thống nhất. Core 0 dùng tối đa 50% thời gian mỗi khung, còn ít nhất 50% dự phòng. Ở 30 FPS, ngân sách CPU khoảng 16,67 ms/khung. Nếu có hằng số tương ứng, ghi `//@Kn45nb#Giới hạn sử dụng CPU Core 0`. Đây là ngưỡng nghiệm thu, không cắt ngang công việc khi vượt ngưỡng.
- **46A.** Chỉ đo hiệu năng khi phát triển/Debug. Loại mã đo khỏi Release. Kn45nb tự chọn phương pháp kiểm thử.
- **47B.** Kiểm tra hiệu năng sau từng bước trước khi tích hợp bước kế. Thứ tự là OLED + DMA + Double Buffer → bố cục H1/H2/Body/Footer → font và icon → animation → Input PIO + DMA → điều hướng → giao tiếp liên core → Heartbeat và lỗi → Force Stop và Emergency Recovery.
- **48C và yêu cầu thay cho lựa chọn câu 49.** Toàn bộ mã thử nằm trong Task0 chạy trên Core 1. Task0 xuất dãy số tăng dần, lặp lại khi chạm ngưỡng qua F1/F2. Core 0 chỉ dùng đường hiển thị Menu thông thường. Không thêm bộ đo FPS hay kịch bản tự kiểm thử vào Task0. Tốc độ tăng số không chứng minh số khung truyền hoàn tất.

Câu 50 còn mở về cách dùng [F1/F2](../decisions/ADR-0009.md), số đầu, ngưỡng, bước và chu kỳ. Bước 1 có thể kiểm tra đường truyền độc lập. Bài thử đầu cuối với Task0 cần có Footer, chữ số và đường IPC. Chưa chốt cách bố trí phép thử này trong các bước tích hợp.

### Cơ sở tính thời gian

Theo [driver](../../.lib/SSD1308/ssd1308.c), một khung thường có 1.024 byte pixel, 42 byte lệnh và điều khiển, 17 byte địa chỉ. Với 9 xung/byte ở 400 kHz, 1.083 byte cần khoảng 24,37 ms trên bus, còn khoảng 8,97 ms trong 33,33 ms trước các chi phí khác. DMA truyền song song với CPU. Ước tính CPU 6 ms (18%) chỉ là ngân sách minh họa.

Khi kiểm thử, phân biệt khung đã dựng, DMA ngừng đọc và I²C truyền xong. Đối chiếu lịch IPC 1 ms với mốc truyền khi chuyển mục, Core 1 bận hoặc đang phục hồi. Còn phải chốt tải, thời lượng và cách đo.

## Kiểm tra logic

| Ca | Kích thích | Kết quả mong đợi |
| --- | --- | --- |
| IN-01 | Nhả từng nút sau 99, 100, 3.000 và 3.001 ms | Lần lượt bỏ qua, ngắn, ngắn, giữ. Nhả sau giữ không phát thêm lệnh ngắn. |
| IN-02 | A tại đầu, C tại cuối, giữ qua nhiều mục | Vòng qua biên, cuộn 300 ms/mục khi giữ và dừng khi nhả. |
| IN-03 | A và C chồng 99 rồi 100 ms trong hai ca riêng | Ca đầu chưa chọn Sleeping. Ca sau chọn một lần và tiêu thụ tổ hợp. |
| IN-04 | Khi rảnh nhấn B ngắn, sau đó thử lại ở cùng task và ở mục khác khi đang bận | Gửi chạy khi rảnh. Khi bận, đúng mục yêu cầu dừng an toàn, khác mục nháy `!` ba lần trên H1 và không đổi task. |
| IN-05 | Giữ B trên 3.000 ms khi đang xem mục khác | Một yêu cầu ép dừng cho task đang chạy. Không phát thêm lệnh khi nhả. |
| IN-06 | A hoặc C hợp lệ khi B còn chờ | Điều hướng và hủy B. Giữ tiếp hoặc nhả B không gửi lệnh muộn. |
| RUN-01 | Yêu cầu chạy trong lúc dọn tài nguyên hoặc khi dọn lỗi | Chặn lượt mới cho đến khi xác nhận an toàn. |

Trường hợp A/C bắt đầu ở 2.950 ms của B, task kết thúc khi giữ B, B giữ khi rảnh và B trong chuyển cảnh cần [chốt hành vi](../management/BACKLOG.md#cần-làm-rõ-trước-triển-khai) trước khi đánh giá.

## Đo trên bo

1. So sánh lúc menu đứng yên, đang chuyển cảnh và khi Core 1 bận. Đếm khung truyền hoàn tất trong thời gian đo, ghi phân bố khoảng cách khung và số khung trễ. Mục tiêu 30 FPS tương ứng khoảng 33,33 ms/khung.
2. Phát chuỗi nút đã biết trong lúc dựng và truyền khung. Đối chiếu mẫu, sự kiện, thời điểm phát lệnh và phản hồi. Kiểm tra mất mẫu, lặp lệnh, mức đầy vòng đệm và tình huống CPU đọc muộn.
3. Xác minh thời điểm DMA ngừng đọc trước khi ghi lại đệm và thu hồi kênh. Thử lỗi bus và ép dừng sau khi có quy trình an toàn riêng cho từng task. Chưa có tiêu chí phục hồi hoặc giới hạn độ trễ được chốt.

Phân biệt kiểm thử logic, build ELF, tạo UF2 và đo trên Pico. Xem [môi trường build](../devices/KN45N-RC14-UD.md#môi-trường-build).

## Ca bổ sung sau Q&A ngày 24/12/2026

Chưa chạy. Đối chiếu [bố cục](../decisions/ADR-0004.md) và [ép hủy](../decisions/ADR-0005.md) sau khi có firmware.

| Ca | Kích thích và tiêu chí |
| --- | --- |
| UI-01 | Chạy T1, xem T2. H1 có icon và mã T1, không có nhãn chữ hoặc số thứ tự menu. Body hiện T2, icon 40 × 40 chạm trái, hở trên dưới và viền bốn góc. Kiểm tra Title căn giữa, phân cách, mô tả căn trái. |
| UI-02 | Thử Title 9/10/11, từng dòng mô tả 12/13/14 ký tự và dòng thứ tư, Runtime Data 19/20/21 ký tự. Tại giới hạn phải đọc đủ, không cuộn chữ, giữ kiểu viết hoa. Vượt giới hạn không được tràn bộ đệm hoặc lấn vùng bên cạnh. Chờ chốt cách báo lỗi. |
| UI-03 | Đổi liên tục hai chuỗi khác độ dài, đổi lượt chạy và duyệt mục khác. Kiểm tra Footer một dòng, không ghép hai bản dữ liệu hay gán nhầm lượt. Đối chiếu F1/F2 theo ADR-0009 khi chạy và khi IDLE. |
| UI-04 | Khi phát triển H2, kiểm tra luân phiên Pin, Wi-Fi, Bluetooth dạng icon và Time, không ghi đè H1. |
| RUN-02 | So sánh B ngắn đúng mục với B giữ trên 3.000 ms ở mục khác. Chỉ ép hủy có hoạt ảnh tiến trình H1. Xác nhận không phát lệnh trùng khi nhả. |
| RUN-03 | Mô phỏng task không chịu dừng, DMA còn bận hoặc ghi dở bằng dữ liệu thử. Xác minh yêu cầu buộc dừng đúng lượt, menu tiếp tục phản hồi và chặn lượt mới khi chưa xác nhận phục hồi. Chờ chốt phương pháp phục hồi trước khi thử trên bo. |

## Animation và H1 ngày 26/12/2026

Các ca dưới đây chưa chạy. Đối chiếu [ADR-0006](../decisions/ADR-0006.md) và [ADR-0007](../decisions/ADR-0007.md). Với menu chỉ có Task0, cần mô phỏng thêm mục ở mức kiểm thử hoặc chờ đủ mục để thử chuyển cảnh và Busy. Không đưa TaskTemplate vào menu.

| Ca | Thao tác và kết quả cần kiểm tra |
| --- | --- |
| AN-01 | Thử từng mode icon và chính sách quay lại mục khi Core 1 rảnh và bận. Viền bốn góc đứng yên, hình không lấn text. |
| AN-02 | Chuyển mục cả hai chiều. Đo thời gian 200 ms, chỉ icon trượt và thu phóng, chữ đổi tại mốc 100 ms. Đổi hướng giữa chừng phải nhận ngay, không phát lại chuyển cảnh cũ. |
| AN-03 | B ngắn chạy và hủy thường. Kiểm tra hiệu ứng 167 ms, 40 → 36 → 40 px quanh tâm, không đảo màu, không trì hoãn lệnh. A/C hợp lệ ngắt hiệu ứng ngay. |
| H1-01 | Mô phỏng Starting, Running, Stopping, Stop Fault. Đối chiếu lần lượt ▶, vòng khuyết 1 vòng/giây, ■ và × kèm mã lỗi. Dùng Short Name do task khai báo, kể cả khi khác ID, chẳng hạn DEMO cho Task0. |
| H1-02 | B ngắn ở mục khác khi bận. Đếm ba lần nháy ! trên H1, không nhấn icon hay đổi task. B giữ vượt ngưỡng vẫn yêu cầu ép hủy đúng lượt. Kiểm tra 3 chu kỳ sáng/tắt 100 ms mỗi pha, tổng 600 ms, khi trạng thái không đổi. |

Ghi riêng mốc lệnh, thời gian render và khung hoàn tất trên OLED. Đánh giá độ mượt khi ngắt chuyển cảnh. Chưa chốt dung sai thời gian.

## Force Stop và restart

Kế hoạch theo [ADR-0008](../decisions/ADR-0008.md), chưa chạy. Ưu tiên mô phỏng với dữ liệu thử. Ghi ID lượt, giai đoạn cuối, tài nguyên còn bận, trạng thái H1 và khả năng phản hồi menu. Các trường hợp chưa chốt chỉ ghi quan sát.

| Case | Tình huống | Đối chiếu |
| --- | --- | --- |
| FS-01 | Ép hủy đúng lượt đang chạy | Core 0 reset và launch. Ghi lúc Core 1 vào entry, gọi đúng hàm riêng, báo thành công, chờ an toàn và trở lại Normal Stack sau reset lần hai. Chỉ đánh giá chạy tiếp sau phục hồi. |
| FS-02 | DMA cũ còn ghi, ngoại vi dùng chung với menu | Kiểm tra DMA không ghi vào Emergency Stack hoặc vùng menu. Kiểm tra vùng nhớ, IRQ và ảnh hưởng lên menu trước khi cho phép tái sử dụng. |
| FS-03 | Reset lúc giữ spinlock hoặc thiếu phản hồi FIFO | Xác định kẹt trước hay sau entry và tác động lên Core 0. Chưa có cơ chế timeout được chọn. |
| FS-04 | Recovery Context dở, sai ID lượt hoặc tài nguyên mới nhận một phần | Kiểm tra nguy cơ gọi nhầm hàm, thu hồi nhầm hoặc trả tài nguyên hai lần. |
| C03/C04 | Fault hoặc Stopping khi giữ B | Khi Force Stop còn hiệu lực, H1 ưu tiên tiến trình trên Stop Fault. Chưa chốt điều kiện hủy thao tác B. |
| D01–D03 | Vượt 3.000 ms, giữ tiếp rồi nhả | Một lệnh cho lượt mục tiêu. H1 giữ 100% sau khi gửi trong lúc chờ kết quả. |
| D04–D07 | Thành công, thất bại, mất phản hồi hoặc nhấn B lại | Phân biệt kết quả với tình trạng tài nguyên. Kiểm tra nguy cơ che lỗi và lặp lệnh. Chờ chốt timeout và chuyển trạng thái. |
| D08 | Gián đoạn ghi dữ liệu thử | Đánh giá riêng mất dữ liệu và khả năng tái sử dụng tài nguyên. |
