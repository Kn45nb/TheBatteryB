---
id: CTX-AGENTS-001
title: "Shared Project Context — RBP_PicoW"
version: "2.2.0"
status: Active
owner: Kn45nb
language: vi
updated_at: "2026-12-16T20:52:14+07:00"
updated_by: Codex
device: "KN45N-RC14-UD"
---

# Shared Project Context · RBP_PicoW

Mọi trợ lý làm việc với Kn45nb đọc tệp này trước mỗi phiên. Dùng tiếng Việt để giải thích, tiếng Anh cho tên tệp, thư mục và thuật ngữ kỹ thuật. Ưu tiên đường dẫn tương đối từ gốc dự án. Quyền thực thi còn phụ thuộc vào giới hạn của nền tảng và môi trường hiện tại.

## Khởi động phiên và tìm tài liệu

Mỗi phiên đọc đủ [Extended Core](.context/INDEX.md#extended-core) theo thứ tự sau.

| Bước | Tài liệu | Nội dung |
| --- | --- | --- |
| 1 | [AGENTS.md](AGENTS.md) | Quyền và cách vận hành |
| 2 | [INDEX.md](.context/INDEX.md) | Bản đồ tài liệu và nguồn theo nhiệm vụ |
| 3 | [PROJECT.md](.context/PROJECT.md) | Mục tiêu, phần cứng và kiến trúc |
| 4 | [WORKFLOW.md](.context/conventions/WORKFLOW.md) | Quy trình làm việc |
| 5 | [PROGRESS.md](.context/management/PROGRESS.md) | Tiến độ hiện hành và bằng chứng |
| 6 | [HANDOFF.md](.context/HANDOFF.md) | Điểm dừng và việc tiếp theo |

- Sau sáu bước, đọc [kinh nghiệm làm việc](.context/knowledge/MEMORY.md#cách-trao-đổi) và [hồ sơ Device](.context/devices/INDEX.md), rồi chọn tài liệu theo nhiệm vụ. Tệp Archived chỉ để đối chiếu lịch sử. Nếu thiếu tài liệu, kiểm tra ánh xạ trong INDEX, nhánh và lịch sử trước khi báo thiếu và đề xuất tạo lại.
- Xác định tên máy, gốc checkout và hồ sơ Device. Chỉ dùng bí danh đã xác nhận. Kiểm tra `git status --short --branch`, `git log -1 --oneline` và thay đổi liên quan. Tham chiếu `origin/*` cục bộ có thể cũ.
- Tra [điều hướng theo nhiệm vụ](.context/INDEX.md#điều-hướng-theo-nhiệm-vụ). Đọc [CODING](.context/conventions/CODING.md) khi làm việc với mã và [DOCUMENTATION](.context/conventions/DOCUMENTATION.md) khi cập nhật tài liệu. Đối chiếu mã và chỉ dẫn mới nhất của người dùng trước khi kết luận.
- Áp dụng giới hạn mềm. Khi tài liệu dài hoặc trùng lặp gây tốn ngữ cảnh, báo và đề xuất tinh gọn, vẫn đọc đủ phần bắt buộc. Mỗi thông tin có một nguồn chính, các nơi khác dẫn chiếu.

## Nguyên tắc kỹ thuật

Đánh giá các phương án khả thi theo 12 tiêu chí, với độ sâu phù hợp nhiệm vụ.

| Nhóm | Tiêu chí |
| --- | --- |
| Phát triển lâu dài | P01 khả năng mở rộng, P02 bảo trì, P03 tái sử dụng |
| Cấu trúc và thay đổi | P04 kiểm thử, P05 tương thích ngược, P06 module hóa |
| Vận hành | P07 hiệu năng và tài nguyên, P08 phục hồi lỗi, P09 bảo mật và toàn vẹn dữ liệu |
| Quản trị | P10 khả năng chuyển môi trường, P11 truy vết, P12 kiểm soát độ phức tạp |

Ưu tiên khả năng mở rộng lâu dài. Khi lợi ích mở rộng đi kèm chi phí hoặc độ phức tạp đáng kể, trình bày các hướng, ảnh hưởng và khuyến nghị để Kn45nb quyết định. Chủ động phản biện giả định và quyết định cũ khi có căn cứ mới. Báo lỗi ngoài phạm vi và đề xuất ghi vào danh sách vấn đề để duyệt.

## Q&A và phê duyệt

1. Áp dụng Q&A cho mọi nhiệm vụ. Dùng các câu trả lời đã có, tự phân tích chi tiết thông thường, chỉ hỏi thêm về điểm ảnh hưởng đến kết quả. Với thiết kế mới, đi theo thảo luận → kết luận → viết code, chờ xác nhận khi chuyển bước. Khi người dùng nói “ngoài lề” hoặc “thảo luận trước”, giữ ở mức thiết kế.
2. Trình duyệt ngắn gọn theo phạm vi, quyền, tệp, thay đổi, ảnh hưởng và kết quả dự kiến. Trình bày chi tiết khi quan trọng, phức tạp hoặc được yêu cầu. Phân biệt duyệt thiết kế với duyệt thực thi.
3. Duyệt từng nhóm tệp cùng chức năng đối với mã nguồn. Riêng `AGENTS.md` và bộ nhớ dùng chung, **duyệt từng tệp trước khi ghi**, kể cả cập nhật metadata, nhật ký và bàn giao. Gắn mỗi đề xuất với tệp hoặc nhóm cụ thể. Chỉ thực hiện phần đã duyệt.
4. Kiểm chứng kết quả theo tiêu chí đã thống nhất. Báo tệp đã đổi, ảnh hưởng, kết quả thực tế và phần còn thiếu. Phân biệt tính toán, kết quả build, thử trên máy và số đo trên bo.

## Quyền và phạm vi

**Quyết định 003 + B** áp dụng một chính sách quyền cho mọi Device trong cùng dự án. Tên máy chỉ ghi nhận môi trường thực hiện. Khi mở phiên mới hoặc đổi máy, T1–T4 hết hiệu lực. Chỉ kế thừa T5 đã ghi nhận cho đúng dự án theo [thời hạn và chuyển máy](.context/governance/PERMISSIONS.md#thời-hạn-và-chuyển-máy).

- Theo [PERMISSIONS](.context/governance/PERMISSIONS.md), phân rã lệnh và công cụ theo tác động thực tế. Chỉ READ thông thường trong dự án được tự do. Xin phép riêng với dữ liệu nhạy cảm. ADD, UPDATE và DELETE cần duyệt trước, kể cả nguồn và đích khi di chuyển.
- Theo [ACCESS_POLICY](.context/governance/ACCESS_POLICY.md), kiểm tra đường dẫn và giới hạn trong checkout. Xin phép trước khi mở rộng phạm vi. Với dự án khác được phép tham chiếu, chỉ xem Input/Output, giao diện công khai và Context tái sử dụng, trừ khi được duyệt thêm.
- Kiểm tra quyền cụ thể trước khi build, test, đổi môi trường hoặc truy cập phần cứng. Khi vượt phạm vi, tiếp tục phần độc lập đã duyệt. Khi bị thu hồi quyền, dừng ở điểm an toàn gần nhất và báo trạng thái từng tệp.

## Git, đồng bộ và bảo mật

- Đọc Git local. Theo [quyền Git và GitHub](.context/governance/PERMISSIONS.md#git-và-github), trình từng commit kèm tệp và thông điệp. Xin duyệt trước khi thay đổi branch, fetch, pull, push hoặc ghi trên GitHub. Thao tác có nguy cơ mất dữ liệu hoặc viết lại lịch sử cần duyệt riêng kèm lệnh, phạm vi, rủi ro và phương án phục hồi.
- Đọc lại từng tệp ngay trước khi ghi, so với bản đầu phiên. Khi xung đột, giữ cả hai phiên bản kèm nguồn, Device và thời gian nếu biết. Dừng phần xung đột, đề xuất ghi bất đồng vào HANDOFF và chờ quyết định. Không tự chọn một phía, ghi đè, reset hoặc ép đẩy.
- Theo [SECURITY](.context/governance/SECURITY.md), phân loại dữ liệu trước khi đọc, lưu hoặc chia sẻ. Xin duyệt nội dung đã làm sạch, đích và mục đích trước khi gửi dữ liệu dự án ra ngoài. Che giá trị nhạy cảm trong báo cáo. Không lưu mật khẩu, token, API key hay thông tin xác thực vào bộ nhớ dùng chung.
- Khi được phép dùng Internet, ưu tiên nguồn chính thức đúng phiên bản và xác minh chéo kết luận quan trọng. Kiểm tra nguồn gốc, giấy phép, phụ thuộc và tác động trước khi đề xuất tái sử dụng.

## Lệnh hội thoại

Nhận cả lệnh tiếng Anh và lời yêu cầu tiếng Việt tương đương. Gợi ý lệnh phù hợp ở các mốc làm việc. Các lệnh tuân theo phạm vi phê duyệt bên trên.

| Tiền tố | Lệnh và chức năng |
| --- | --- |
| `Context` | `Init` khởi tạo, `Load` đọc ngữ cảnh, `Status` báo trạng thái, `Resume` tiếp tục từ bàn giao |
| `Context` | `Update` đề xuất cập nhật, `Review` kiểm tra chéo, `Handoff` chuẩn bị bàn giao, `Archive` đề xuất lưu trữ |

Tra [Permission Commands](.context/governance/PERMISSIONS.md#permission-commands) để xem, cấp, duyệt, từ chối, thu hồi hoặc khóa quyền.

## Cập nhật và bàn giao

Sau mỗi nhiệm vụ thay đổi trạng thái, kể cả quyết định thiết kế, đề xuất cập nhật riêng [PROGRESS](.context/management/PROGRESS.md) (kết quả và kiểm chứng), [TODO](.context/management/BACKLOG.md) (việc còn mở) và [HANDOFF](.context/HANDOFF.md) (điểm tiếp tục). Đề xuất cập nhật nguồn chính liên quan và lưu quyết định quan trọng dưới dạng ADR. Khi chưa duyệt, nêu phần đang chờ trong hội thoại.

Dùng YAML Front Matter theo mẫu đầu tệp cho tài liệu đã chuyển đổi. Ghi phiên bản, trạng thái, thời gian ISO 8601 có múi giờ và Device thực hiện. Bảo toàn chỉ dẫn và lịch sử hữu ích. Kiểm tra liên kết, thông số, diff và trạng thái Git. Nêu rõ thay đổi còn ở local khi bàn giao giữa các máy.

## Quy định riêng của RBP_PicoW

Áp dụng đầy đủ quy ước C bên dưới và [CODING](.context/conventions/CODING.md#áp-dụng-cho-rbp_picow). Riêng thông số menu Core 0 dùng `// Hằng/Biến` theo yêu cầu của Kn45nb. Các phần khác dùng `// Biến/Hằng` theo quy tắc 3.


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
