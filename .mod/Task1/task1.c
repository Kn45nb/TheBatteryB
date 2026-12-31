// Infomation
//==============================================================================
// Tệp          : .mod/Task1/task1.c
// Bo mạch      : Raspberry Pi Pico W (RP2040)
// Công cụ      : Arm GNU Toolchain 15.3.rel2, Ninja 1.13.2, CMake 4.5.1
// SDK          : Pico SDK (pico-sdk-master)
// Tác giả      : @Kn45nb
// Mô tả        : Quản lý bộ đệm luân phiên và truyền khung cho hai OLED bằng DMA theo lịch 30 Hz.
//==============================================================================



// Thư viện
//==============================================================================
#include "task1.h"
#include "ssd1308.h"
#include "pico/time.h"
#include <math.h>
#include <stdlib.h>
#include <string.h>
//==============================================================================



// Trạng thái và bộ đệm hai OLED
//==============================================================================
typedef struct
{
    ssd1308_t oled[2];
    ssd1308_transfer_t banks[2][2];
    uint8_t pixels[SSD1308_FRAME_BYTES];
    unsigned int write_bank;
    bool in_flight;
    uint64_t epoch, next_frame, submitted_at;
} display_task_t;
//==============================================================================



// Khai báo hàm vòng đời Task1
//==============================================================================
static void start(void *state);
static bool run_step(void *state);
static void begin_stop(void *state);
static task_stop_result_t stop_step(void *state);
//==============================================================================



// Biến/Hằng
//==============================================================================
static volatile bool task1_io_error; // Theo dõi kết quả I/O bằng debugger.

static display_task_t display_state = {
    .oled = {
        { .bus = i2c0, .address = 0x3c, .dma_channel = -1 },
        { .bus = i2c1, .address = 0x3c, .dma_channel = -1 }
    }
};
static const task_ops_t ops = {
    .start = start, .run_step = run_step,
    .begin_stop = begin_stop, .stop_step = stop_step
};
const task_t task1 = { .ops = &ops, .state = &display_state };
//==============================================================================



// Dựng hình và bộ đếm thời gian
//==============================================================================
// @Kn45nb#Testing: Vẽ đoạn thẳng để tạo bốn cạnh của hình vuông kiểm thử.
static void line(uint8_t *pixels, int x, int y, int end_x, int end_y)
{
    int dx = abs(end_x - x), dy = -abs(end_y - y);
    int sx = x < end_x ? 1 : -1, sy = y < end_y ? 1 : -1;
    int err = dx + dy;
    for (;;)
    {
        pixels[(y / 8) * SSD1308_WIDTH + x] |= 1u << (y % 8);
        if (x == end_x && y == end_y)
            break;
        int twice = 2 * err;
        if (twice >= dy)
        {
            err += dy;
            x += sx;
        }
        if (twice <= dx)
        {
            err += dx;
            y += sy;
        }
    }
}

static void render(display_task_t *display)
{
    const uint64_t elapsed = display->next_frame - display->epoch;
    // @Kn45nb#Testing: OLED 1 hiển thị hình vuông quay quanh tâm màn hình, 5 giây mỗi vòng.
    const float angle = (elapsed % 5000000u) * (6.283185307f / 5000000.0f);
    float c = 17 * cosf(angle), s = 17 * sinf(angle);
    int x[4], y[4];
    for (int i = 0; i < 4; ++i)
    {
        int u = (i == 0 || i == 3) ? -1 : 1;
        int v = i < 2 ? -1 : 1;
        x[i] = lroundf(63.5f + u * c - v * s);
        y[i] = lroundf(31.5f + u * s + v * c);
    }
    memset(display->pixels, 0, sizeof display->pixels);
    for (int i = 0; i < 4; ++i)
        line(display->pixels, x[i], y[i], x[(i + 1) % 4], y[(i + 1) % 4]);
    ssd1308_prepare(&display->banks[display->write_bank][0], display->pixels, display->epoch == 0);
    memset(display->pixels, 0, sizeof display->pixels);
    // @Kn45nb#Testing: OLED 2 hiển thị số giây đã trôi qua kể từ khung đầu.
    ssd1308_draw_seconds(display->pixels, elapsed / 1000000u);
    // @Kn45nb#AddLate: đánh giá truyền lại khi bộ đếm chưa đổi.
    ssd1308_prepare(&display->banks[display->write_bank][1], display->pixels, display->epoch == 0);
}
//==============================================================================



// Bàn giao DMA và kiểm tra truyền
//==============================================================================
static void submit(void *state)
{
    display_task_t *display = state;
    uint64_t now = time_us_64();
    for (unsigned int i = 0; i < 2; ++i)
        ssd1308_submit(&display->oled[i], &display->banks[display->write_bank][i]);
    display->in_flight = true;
    display->submitted_at = now;
    display->write_bank ^= 1;
    if (display->epoch == 0)
        display->epoch = now;
    // Mốc tuyệt đối đầu tiên sau now, kể cả khi bỏ lỡ một mốc.
    uint64_t index = ((now - display->epoch + 1) * 30 + 999999) / 1000000;
    display->next_frame = display->epoch + index * 1000000 / 30;
}

static int poll_frame(display_task_t *display, uint64_t now)
{
    if (!display->in_flight)
        return 1;
    int a = ssd1308_transfer_status(&display->oled[0]);
    int b = ssd1308_transfer_status(&display->oled[1]);
    if (a < 0 || b < 0)
        return -1;
    if (a && b)
    {
        display->in_flight = false;
        return 1;
    }
    return now - display->submitted_at >= 33333 ? -1 : 0;
}
//==============================================================================



// Khởi động và chạy Task1
//==============================================================================
static void start(void *state)
{
    display_task_t *display = state;
    display->write_bank = 0;
    display->in_flight = false;
    display->epoch = display->next_frame = 0;
    task1_io_error = !ssd1308_open(&display->oled[0], 4, 5) ||
                     !ssd1308_open(&display->oled[1], 6, 7);
    if (!task1_io_error)
        render(display);
}

static bool run_step(void *state)
{
    display_task_t *display = state;
    uint64_t now = time_us_64();
    if (task1_io_error)
        return false;
    if (poll_frame(display, now) < 0)
    {
        task1_io_error = true;
        return false;
    }
    if (!display->in_flight && now >= display->next_frame &&
        task_try_commit(submit, display))
    {
        render(display);
    }
    return true;
}
//==============================================================================



// Dừng Task1 và thu hồi DMA
//==============================================================================
static void begin_stop(void *state)
{
    display_task_t *display = state;
    for (unsigned int i = 0; i < 2; ++i)
        ssd1308_close(&display->oled[i]);
    display->in_flight = false;
}

static task_stop_result_t stop_step(void *state)
{
    // ssd1308_close hoàn tất hủy DMA trước khi trả kênh.
    (void)state;
    return TASK_STOP_DONE;
}
//==============================================================================
