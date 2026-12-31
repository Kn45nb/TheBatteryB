# RBP_PicoW · Bàn giao cho chat mới

Ngày đối chiếu 13/12/2026. Thư mục local `D:\GIT\RBP_PicoW`, bo Raspberry Pi Pico W (RP2040), firmware C với Pico SDK. Lúc xuất tài liệu, local đang ở `main`, commit `44abe6e` đã merge PR #3 từ `2OLED`. Khi tiếp tục, kiểm tra `git status --short --branch` vì nhánh và mã có thể đã đổi.

## Cách làm việc với Kn45nb

- Với thiết kế mới, đi theo **thảo luận → kết luận → viết code**. Chờ người dùng xác nhận khi chuyển bước. Khi người dùng nói “ngoài lề” hoặc “thảo luận trước”, trả lời ở mức thiết kế.
- Viết tiếng Việt, dùng tiêu đề rõ ràng. Với trình tự hoặc thời gian, ưu tiên sơ đồ hoặc timeline. Phân biệt giá trị tính toán, mốc lịch và số đo trên Pico.
- Đọc [AGENTS.md](AGENTS.md) trước khi sửa C. Bảy quy tắc gồm đầu tệp `// Infomation` đủ sáu trường, tiêu đề khối tiếng Việt, biến/hằng cấp tệp gom vào `// Biến/Hằng`, mỗi khối có hai dòng phân cách bằng `//` và 78 dấu `=`, đúng ba dòng trống giữa hai khối, ngoặc khối và `else` ở dòng riêng, thân một lệnh xuống dòng và thụt bốn khoảng trắng. Tệp này có ví dụ chuẩn cho từng mục.
- Dùng đúng tên **ButtonC** khi nói về lệnh dừng. `@Kn45nb#Testing` đánh dấu phần thử nghiệm, gồm logic nút và nội dung vẽ. `@Kn45nb#AddLate` đánh dấu việc đánh giá truyền lại OLED 2 khi số giây chưa đổi.

## Mã đang chạy làm gì?

| Tệp | Trách nhiệm và ranh giới |
|---|---|
| [main.c](main.c) | Core 0 đọc nút, xử lý LED, gửi yêu cầu chạy/dừng. Core 1 ngủ trên semaphore khi rảnh, thức dậy để gọi từng bước của bộ điều phối. |
| [task.h](.mod/Task/task.h), [task.c](.mod/Task/task.c) | Mẫu task chung trong C. Mỗi `task_t` ghép bảng hàm `task_ops_t` với trạng thái riêng. Bộ điều phối giữ tối đa một task. `task_try_commit()` đồng bộ thao tác bàn giao ngắn với ButtonC. |
| [task1.c](.mod/Task1/task1.c), [task1.h](.mod/Task1/task1.h) | Task hiển thị. Quản lý lịch 30 Hz, luân phiên bộ đệm, giao khung và theo dõi hai OLED. Hình vuông viền quay thuận chiều kim đồng hồ, 5 giây/vòng trên OLED 1 và bộ đếm giây ở giữa OLED 2 là nội dung kiểm thử. |
| [ssd1308.c](.lib/SSD1308/ssd1308.c), [ssd1308.h](.lib/SSD1308/ssd1308.h) | Driver mở bus, mượn kênh DMA, đóng gói khung, khởi động truyền, kiểm tra lỗi và trạng thái bus, hủy DMA và trả kênh. Task1 dùng đường truyền bất đồng bộ. |
| [task2.c](.mod/Task2/task2.c), [task2.h](.mod/Task2/task2.h) | Tác vụ thử giữ lượt tối đa 1000 ms và kết thúc sớm khi dừng. Đây là thời lượng của một lượt. Hiện Task2 chỉ kiểm tra thời gian. Nếu bổ sung ghi bộ nhớ, phải xác định điểm dừng an toàn của giao dịch. |
| [CMakeLists.txt](CMakeLists.txt), [README.md](README.md) | Danh sách module, thư viện liên kết, sơ đồ chân và cách build. Khi thêm Task3, lấy Task2 làm mẫu, khai báo đối tượng task, thêm nguồn vào CMake và ánh xạ lệnh gọi. |

### Nút, quyền chạy và dừng

Core 0 lấy mẫu nút mỗi 1 ms. A (GP10) chọn Task1, B (GP11) chọn Task2. A/B khóa riêng 500 ms. Hai cạnh A+B cùng lượt quét báo 3 nháy nhanh. Nhấn nút của task kia khi bận báo 2 nháy, lệnh bị bỏ qua. Nháy nhanh sáng 100 ms, tắt 100 ms giữa hai nháy. LED onboard Pico W dùng CYW43, nhịp thường 1 Hz. ButtonC (GP12) phát lệnh sau 5 ms nhấn ổn định, được nhận lại sau 5 ms nhả ổn định. Người dùng đã tạm hoãn thay đổi logic nút.

Vòng đời là `IDLE → STARTING → RUNNING → STOP_REQUESTED → STOPPING → IDLE`. Khi task hoàn tất tự nhiên hoặc nhận ButtonC, bộ điều phối gọi `begin_stop()` một lần rồi gọi `stop_step()` cho đến `DONE`. `PENDING` giữ task ở bước dọn. `FAULT` đưa bộ điều phối vào `STOP_FAULT`, chặn task mới vì chưa xác nhận tài nguyên an toàn. Nếu ButtonC đến trước `start()`, hàm dọn vẫn phải an toàn. Các module task nhận yêu cầu qua vòng đời, phần đọc GPIO thuộc Core 0.

### Bộ đệm, DMA và mốc 30 Hz

- Hai SSD1308 128 × 64 cùng địa chỉ `0x3C`. OLED 1 trên I²C0 GP4/GP5, OLED 2 trên I²C1 GP6/GP7, hai bus chạy 400 kHz.
- Có hai cặp đệm A/B trong RAM tĩnh, mỗi cặp chứa dữ liệu cho hai màn. Mỗi màn dùng một kênh DMA. Trong khi DMA truyền cặp A, CPU chuẩn bị cặp B. Chỉ ghi lại một vùng đệm sau khi DMA ngừng đọc vùng đó.
- Pha chuẩn bị đầu tiên có thể dài hơn một chu kỳ. Lần bàn giao đầu là `t₀`. Các mốc tiếp theo là `tₙ = t₀ + (n × 1 000 000) div 30` µs. Ba khoảng đầu dài 33 333, 33 333 và 33 334 µs. Khi trễ, chọn mốc tuyệt đối kế tiếp. Thời gian vẽ và nhịp ra thực tế cần đo trên bo.
- **ButtonC hiện hủy nhanh.** Khi yêu cầu dừng đã được nhận, bộ điều phối chặn lần bàn giao mới. Tại bước dừng, Task1 hủy truyền, đóng I²C và trả kênh. OLED có thể giữ một phần khung cuối. Quyết định này thay thế ý tưởng cũ chờ truyền nốt trong một chu kỳ. Mốc 33 333 µs trong `poll_frame()` hiện dùng để phát hiện truyền quá hạn khi task đang chạy.

## Phần đã thảo luận, còn chờ triển khai

**Phục hồi riêng từng OLED.** Mã hiện tại mở hai màn theo thứ tự và gộp lỗi vào cờ debugger `task1_io_error`. Một màn mở hoặc truyền lỗi có thể kết thúc toàn bộ Task1. Thiết kế mong muốn là báo lỗi từng màn, bỏ khung lỗi và giữ quyền sử dụng kênh DMA đã mượn. Xác nhận DMA ngừng đọc trước khi tái dùng đệm. Thử màn lỗi một lần ở chu kỳ 30 Hz tiếp theo, trong khi màn khỏe tiếp tục chạy. Nếu cả hai lỗi, trả kết quả riêng cho hai màn và tiếp tục vòng lịch cho đến ButtonC. Xác nhận màn phục hồi sau khi gửi trọn khung. Mã hiện tại cũng chưa có cơ chế phục hồi vật lý khi đường I²C bị giữ thấp.

**Menu OLED 1 trên Core 0** là chủ đề gần nhất, đang thảo luận. Ý tưởng bàn giao là:

1. Core 0 sở hữu OLED 1 để vẽ menu và đọc nút.
2. Khi xác nhận chọn Task1, Core 0 ngừng gửi khung menu mới, chờ DMA và STOP cuối trên bus rồi trả tài nguyên trước khi yêu cầu Core 1 chạy Task1.
3. Khi Task1 sở hữu OLED, Core 0 vẫn đọc ButtonC. Nếu nhận ButtonC trước khi gửi lệnh chạy, có thể hủy lựa chọn ngay ở menu.
4. Nếu Task1 đã được nhận, Core 0 yêu cầu dừng và chờ thông báo **đã trả tài nguyên**. Chỉ sau đó mới mở lại bus và vẽ toàn bộ menu. Nếu dừng lỗi, vẫn phải giữ quyền sở hữu rõ ràng.

Menu và tín hiệu báo trả màn về Core 0 đều chưa được cài đặt. Việc giữ con trỏ ở Task1 khi quay lại menu mới là đề xuất. Chờ người dùng chốt trước khi viết code menu.

## Kiểm chứng

Lệnh build local là `.\build-offline.cmd` từ gốc repo, đầu ra `build-offline\main.uf2`. Các lượt trước đã build thành công và kiểm tra một số ca vòng đời trên máy. Chưa có số đo trên Pico xác nhận 30 Hz, thời gian dừng hoặc khả năng phục hồi bus. Khi tiếp tục cần ghi rõ kết quả nào đến từ mã, phép tính, build và phép đo phần cứng.
