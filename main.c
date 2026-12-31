// Infomation
//==============================================================================
// Tệp          : main.c
// Bo mạch      : Raspberry Pi Pico W (RP2040)
// Công cụ      : Arm GNU Toolchain 15.3.rel2, Ninja 1.13.2, CMake 4.5.1
// SDK          : Pico SDK (pico-sdk-master)
// Tác giả      : @Kn45nb
// Mô tả        : Quét nút và điều khiển LED trên Core 0, chạy bộ điều phối task trên Core 1.
//==============================================================================



// Thư viện
//==============================================================================
#include "pico/stdlib.h"
#include "pico/cyw43_arch.h"
#include "pico/multicore.h"
#include "pico/sem.h"
#include "task1.h"
#include "task2.h"
//==============================================================================



// Kiểu dữ liệu của nút nhấn
//==============================================================================
typedef struct
{
    uint gpio;
    bool down;
    uint64_t accept_after;
} button_t;
typedef struct
{
    bool sample_down;
    bool stable_down;
    uint64_t changed_at;
} debounce_t;
//==============================================================================



// Biến/Hằng
//==============================================================================
#define POLL_US 1000u
#define LOCKOUT_US 500000u
#define STOP_DEBOUNCE_US 5000u

static button_t buttons[] = { { .gpio = 10 }, { .gpio = 11 }, { .gpio = 12 } };
static debounce_t stop_button;
static semaphore_t wake;
static unsigned int error_flashes;
static uint64_t flash_start;
static bool led_on;
//==============================================================================



// Nhận cạnh nhấn và chống dội ButtonC
//==============================================================================
static bool press(button_t *button, uint32_t levels, uint64_t now)
{
    bool down = !(levels & (1u << button->gpio));
    bool edge = down && !button->down;
    button->down = down;
    if (!edge || now < button->accept_after)
        return false;
    button->accept_after = now + LOCKOUT_US;
    return true;
}

static bool stop_press(debounce_t *button, bool down, uint64_t now)
{
    if (down != button->sample_down)
    {
        button->sample_down = down;
        button->changed_at = now;
    }
    if (down == button->stable_down || now - button->changed_at < STOP_DEBOUNCE_US)
        return false;

    button->stable_down = down;
    return down;
}
//==============================================================================



// Điều khiển LED onboard
//==============================================================================
static void update_led(uint64_t now)
{
    uint64_t elapsed = now - flash_start;
    bool on;
    if (error_flashes && elapsed < (2 * error_flashes - 1) * 100000u)
    {
        on = (elapsed / 100000u) % 2 == 0;
    }
    else
    {
        if (error_flashes)
        {
            error_flashes = 0;
            flash_start = now + 900000u;
        }
        on = now >= flash_start && (now - flash_start) % 1000000u < 100000u;
    }
    if (on != led_on)
    {
        cyw43_arch_gpio_put(CYW43_WL_GPIO_LED_PIN, on);
        led_on = on;
    }
}
//==============================================================================



// Core 0 - xử lý lệnh từ nút
//==============================================================================
// @Kn45nb#Testing: Các nút A/B/C phục vụ kiểm thử. Tạm hoãn chỉnh sửa logic nút.
static void read_commands(uint64_t now)
{
    const uint32_t levels = gpio_get_all();
    bool a = press(&buttons[0], levels, now);
    bool b = press(&buttons[1], levels, now);
    bool c = stop_press(&stop_button, !(levels & (1u << buttons[2].gpio)), now);
    bool start = false;
    unsigned int flashes = 0;
    if (c)
    {
        task_request_stop();
    }
    else if (a && b)
    {
        flashes = 3;
    }
    else if (a || b)
    {
        task_request_t result = task_request_start(a ? &task1 : &task2);
        start = result == TASK_ACCEPTED;
        if (result == TASK_BUSY)
            flashes = 2;
    }
    if (start)
        sem_release(&wake);
    if (flashes)
    {
        error_flashes = flashes;
        flash_start = now;
    }
}
//==============================================================================



// Core 1 - chạy bộ điều phối
//==============================================================================
static void core1_entry(void)
{
    for (;;)
    {
        sem_acquire_blocking(&wake);
        while (task_scheduler_step())
            sleep_us(50);
    }
}
//==============================================================================



// Khởi tạo và vòng lặp chính
//==============================================================================
int main(void)
{
    if (cyw43_arch_init() != 0)
        return 1;
    for (unsigned int i = 0; i < 3; ++i)
    {
        gpio_init(buttons[i].gpio);
        gpio_set_dir(buttons[i].gpio, GPIO_IN);
        gpio_pull_up(buttons[i].gpio);
    }
    task_scheduler_init();
    sem_init(&wake, 0, 1);
    multicore_launch_core1(core1_entry);
    uint64_t next = time_us_64();
    for (;;)
    {
        uint64_t now = time_us_64();
        read_commands(now);
        update_led(now);
        next += POLL_US;
        now = time_us_64();
        if (next < now)
            next += ((now - next) / POLL_US + 1) * POLL_US;
        sleep_until(from_us_since_boot(next));
    }
}
//==============================================================================
