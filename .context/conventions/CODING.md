---
id: CTX-CONV-CODING-001
title: "Coding Conventions"
version: "2.0.1"
status: Active
owner: Kn45nb
language: vi
category: Conventions
updated_at: "2026-12-16T20:52:14+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Quy ước lập trình

Áp dụng phần chung cho mã do Kn45nb phát triển. Khi sửa một module, đọc thêm quy ước của ngôn ngữ và ngoại lệ dự án tương ứng. Xác định phạm vi đã duyệt theo [WORKFLOW](WORKFLOW.md#phân-tích-và-phê-duyệt). Giới hạn thay đổi trong nhóm được giao, kể cả khi định dạng lại mã.

## Module, API và dependency

- Mỗi module có trách nhiệm xác định được qua giao diện công khai. Giữ chi tiết triển khai và trạng thái nội bộ trong module sở hữu chúng. Dùng lại logic hiện có khi phù hợp với hành vi và vòng đời cần thiết.
- Mô tả hợp đồng API tại nơi khai báo. Nêu đầu vào, đầu ra, đơn vị, giới hạn, lỗi, tác dụng phụ và quyền sở hữu dữ liệu khi có liên quan. Với thao tác bất đồng bộ, chỉ rõ lúc nào yêu cầu được tiếp nhận, khi nào hoàn tất và khi nào caller được dùng lại bộ đệm.
- Trước khi thay đổi giao diện, tìm caller, dữ liệu đã lưu và cấu hình phụ thuộc. Giữ hành vi hiện có ngoài phần được duyệt. Nếu phải thay đổi tương thích, trình ảnh hưởng, cách chuyển đổi và phép kiểm tra cho cả dữ liệu cũ lẫn mới.
- Khi thêm dependency, đánh giá nguồn gốc, phiên bản, giấy phép, tài nguyên, khả năng thay thế và tác động lên build. Tuân thủ [quyền môi trường](../governance/PERMISSIONS.md#môi-trường-và-phần-cứng) và [phạm vi tái sử dụng](../governance/ACCESS_POLICY.md#dự-án-khác-và-black-box-reuse).

## Đặt tên và tổ chức mã

- Theo thuật ngữ nghiệp vụ và cách đặt tên nhất quán trong module. Phân biệt trạng thái, sự kiện và yêu cầu. Khi đơn vị dễ nhầm, thể hiện trong tên như `timeout_us`, `duration_ms` hoặc `frame_bytes`.
- Giữ phạm vi biến nhỏ nhất phù hợp với thời gian sống. Gom cấu hình có cùng ý nghĩa tại một nơi. Phân biệt giá trị cấu hình, giá trị tính toán và số đo thực tế.
- Tách hàm khi có nhiệm vụ riêng, điểm tái sử dụng hoặc điều kiện cần kiểm thử độc lập. Giữ luồng xử lý chính dễ theo dõi. Chú thích lý do, ràng buộc và trường hợp biên khó suy ra từ mã.
- Khi lựa chọn điểm mở rộng làm tăng đáng kể chi phí hoặc độ phức tạp, đối chiếu các phương án theo [nguyên tắc kỹ thuật](../../AGENTS.md#nguyên-tắc-kỹ-thuật) và trình quyết định trước khi triển khai.

## Tài nguyên, đồng bộ và lỗi

| Tình huống | Quy tắc |
| --- | --- |
| Cấp phát hoặc mượn tài nguyên | Xác định chủ sở hữu, thời điểm nhận và trả. Khi khởi tạo lỗi giữa chừng, chỉ thu hồi các tài nguyên đã nhận thành công. |
| Bộ nhớ và dữ liệu đầu vào | Kiểm tra độ dài, chỉ số, phạm vi số và phép tính kích thước trước khi truy cập. Duy trì thời gian sống của dữ liệu trong suốt thao tác bất đồng bộ. |
| Truy cập đồng thời | Xác định bên đọc, bên ghi và điểm bàn giao. Bảo vệ cập nhật liên quan trong cùng bước đồng bộ. Giữ thời gian khóa ngắn và đưa thao tác chờ dài ra ngoài khóa. |
| Hủy, lỗi hoặc thử lại | Xác định điểm dừng an toàn, trạng thái sau lỗi và điều kiện thử lại. Ngăn lặp tác dụng phụ khi kết quả lần trước chưa rõ. |
| Báo lỗi | Cho caller đủ thông tin để quyết định phục hồi hoặc dừng. Áp dụng [quy tắc báo cáo dữ liệu](../governance/SECURITY.md#đọc-lưu-và-báo-cáo) cho log và chẩn đoán. |

## Kiểm chứng thay đổi

Kiểm tra qua điểm vào mà caller thực sự sử dụng. Chọn trường hợp theo rủi ro, gồm đường đi bình thường, biên, lỗi từng phần, hủy, chạy lại và cạnh tranh tài nguyên nếu có. Với lỗi đã tái hiện, so sánh kết quả trước và sau khi sửa. Dùng test hiện có và bổ sung ca kiểm tra khi cần bắt lỗi còn bỏ sót trong phạm vi được duyệt.

Đối chiếu diff, các tệp mới, API và cấu hình build. Báo bằng chứng đã thu được và phần chưa xác minh theo [quy trình kiểm chứng](WORKFLOW.md#thực-thi-và-kiểm-chứng).

## Mở rộng theo ngôn ngữ

Khi dự án có thêm ngôn ngữ, đề xuất một mục hoặc tài liệu chuyên biệt trong `.context/conventions/`. Xác định phạm vi tệp, cách đặt tên, định dạng, quản lý lỗi, công cụ kiểm tra và ví dụ từ dự án. Tách quy tắc riêng của dự án khỏi quy tắc dùng chung. Sau khi duyệt, đề xuất liên kết từ [INDEX](../INDEX.md#điều-hướng-theo-nhiệm-vụ) tới đúng heading. Giữ quy ước riêng của SDK, thư viện bên thứ ba và mã sinh tự động.

## Áp dụng cho RBP_PicoW

- Ngoại lệ duy nhất về tên khối trong quy tắc C số 3 là **các thông số cấu hình menu Core 0**. Dùng `// Hằng/Biến` cho nhóm này theo [quy định riêng](../../AGENTS.md#quy-định-riêng-của-rbp_picow). Các biến và hằng cấp tệp khác dùng `// Biến/Hằng`.
- `@Kn45nb#Testing` đánh dấu logic nút và nội dung vẽ thử. `@Kn45nb#AddLate` ghi việc đánh giá gửi lại OLED 2 khi số giây chưa đổi. Xem [Task1](../../.mod/Task1/task1.c) và [main.c](../../main.c).
- Với [vòng đời task](../../.mod/Task/task.c), `begin_stop()` phải an toàn cả khi nhận lệnh dừng trước `start()`. Chỉ báo `TASK_STOP_DONE` sau khi thu hồi an toàn. Với DMA, xác nhận kênh đã ngừng đọc trước khi ghi lại bộ đệm. Mỗi task cần xác định điểm dừng phù hợp với dữ liệu nó quản lý.
- Bảy quy tắc và ví dụ bên dưới được giữ nguyên từ [AGENTS.md](../../AGENTS.md#quy-ước-trình-bày-c-của-kn45nb). Nếu phát hiện hai bản khác nhau, trình điểm bất đồng trước khi chỉnh sửa.

# Quy ước trình bày C của Kn45nb

Áp dụng khi tạo hoặc chỉnh sửa mã C do Kn45nb phát triển. Trong dự án RBP_PicoW, phạm vi là `main.c` và các tệp `.c`, `.h` thuộc `.mod/`, `.lib/`. Ví dụ bên dưới lấy từ firmware Pico W. Khi áp dụng cho dự án khác, dùng thông tin và tên chức năng thực tế của dự án đó.

## 1. Mở đầu mỗi tệp bằng khối `// Infomation`

Dòng đầu của cả tệp nguồn và tệp tiêu đề là `// Infomation`. Giữ nguyên cách viết này. Trong tệp `.h`, đặt khối thông tin trước `#ifndef` của include guard. Ghi đủ sáu trường theo thứ tự trong ví dụ. Trường **Tệp** dùng đường dẫn tương đối từ gốc dự án. Trường **Mô tả** nêu nhiệm vụ cụ thể của tệp. Lấy thông tin bo mạch, công cụ, SDK và tác giả từ dự án. Nếu một trường chưa có dữ liệu, ghi “Chưa xác định”.

```c
// Infomation
//==============================================================================
// Tệp          : .mod/Task2/task2.c
// Bo mạch      : Raspberry Pi Pico W (RP2040)
// Công cụ      : Arm GNU Toolchain 15.3.rel2, Ninja 1.13.2, CMake 4.5.1
// SDK          : Pico SDK (pico-sdk-master)
// Tác giả      : @Kn45nb
// Mô tả        : Chạy tác vụ thử thời gian 1000 ms và xử lý yêu cầu dừng.
//==============================================================================
```

## 2. Đặt tên tiếng Việt cho từng khối chức năng

Một khối có thể chứa nhiều khai báo hoặc hàm cùng nhiệm vụ. Đặt tiêu đề ở cấp tệp, theo dạng `// Tên khối`. Chọn tên mô tả được phần mã ngay bên dưới, chẳng hạn `// Thư viện`, `// Kiểu dữ liệu của nút nhấn` hoặc `// Dừng Task1 và thu hồi DMA`.

```c
// Khai báo hàm vòng đời Task1
//==============================================================================
static void start(void *state);
static bool run_step(void *state);
static void begin_stop(void *state);
static task_stop_result_t stop_step(void *state);
//==============================================================================
```

## 3. Gom biến và hằng cấp tệp vào `// Biến/Hằng`

Dùng đúng tiêu đề `// Biến/Hằng` cho biến trạng thái, macro định nghĩa hằng, mảng tra cứu, bảng hàm và đối tượng `const` ở cấp tệp. Trong tệp `.h`, các khai báo `extern` của những đối tượng này cũng thuộc khối đó. Đặt kiểu dữ liệu cần dùng trước khối. Biến tạm chỉ phục vụ một lần gọi hàm được khai báo ngay trong hàm sử dụng.

```c
// Biến/Hằng
//==============================================================================
#define POLL_US 1000u

static button_t buttons[] = { { .gpio = 10 }, { .gpio = 11 }, { .gpio = 12 } };
static bool led_on;
//==============================================================================
```

Ví dụ về biến tạm trong thân hàm:

```c
uint64_t now = time_us_64();
read_commands(now);
```

## 4. Mỗi khối có một dòng mở và một dòng kết giống nhau

Dùng chính xác dòng phân cách trong ví dụ, gồm `//` liền với 78 dấu `=`. Đặt dòng mở ngay dưới tiêu đề và dòng kết ngay sau nội dung cuối cùng của khối. Quy tắc này áp dụng cả cho khối cuối tệp.

```c
// Thư viện
//==============================================================================
#include "task.h"
#include "pico/time.h"
//==============================================================================
```

## 5. Chừa đúng ba dòng trống giữa hai khối

Đếm từ sau dòng phân cách kết thúc khối trước đến trước tiêu đề khối kế tiếp. Cả ba dòng đều để trống hoàn toàn. Ví dụ dưới đây thể hiện khoảng cách thực tế.

```c
// Thư viện
//==============================================================================
#include <stdint.h>
//==============================================================================



// Biến/Hằng
//==============================================================================
static uint32_t completed_frames;
//==============================================================================
```

## 6. Đặt dấu ngoặc mở khối và `else` trên dòng riêng

Với định nghĩa hàm, `struct`, `enum` và các khối lệnh như `if`, `for`, `while`, `switch`, xuống dòng trước `{`. Căn `{` và `}` thẳng hàng với dòng mở khối. Với chuỗi điều kiện, viết `else` hoặc `else if (...)` trên dòng ngay sau `}`. Mẫu này áp dụng cho khối lệnh và khai báo kiểu. Cú pháp khởi tạo dữ liệu được minh họa ở quy tắc 3.

```c
if (stop_requested)
{
    task_request_stop();
}
else
{
    task_scheduler_step();
}
```

## 7. Xuống dòng và thụt bốn khoảng trắng cho thân một câu lệnh

Khi `if`, `for` hoặc `while` có thân một câu lệnh và đã lược ngoặc, đặt câu lệnh đó trên dòng kế tiếp, thụt thêm bốn khoảng trắng so với từ khóa. Trong ví dụ, `for` có thân nhiều câu lệnh nên dùng ngoặc. Thân của `while` chỉ có `sleep_us(50);`.

```c
for (;;)
{
    sem_acquire_blocking(&wake);
    while (task_scheduler_step())
        sleep_us(50);
}
```
