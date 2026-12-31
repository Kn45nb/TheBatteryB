// Infomation
//==============================================================================
// Tệp          : .mod/Task2/task2.c
// Bo mạch      : Raspberry Pi Pico W (RP2040)
// Công cụ      : Arm GNU Toolchain 15.3.rel2, Ninja 1.13.2, CMake 4.5.1
// SDK          : Pico SDK (pico-sdk-master)
// Tác giả      : @Kn45nb
// Mô tả        : Chạy tác vụ thử thời gian 1000 ms và xử lý yêu cầu dừng.
//==============================================================================



// Thư viện
//==============================================================================
#include "task2.h"
#include "pico/time.h"
//==============================================================================



// Trạng thái bộ đếm thời gian
//==============================================================================
typedef struct
{
    absolute_time_t end_time;
} timer_task_t;
//==============================================================================



// Khởi động và chạy Task2
//==============================================================================
static void start(void *state)
{
    timer_task_t *timer = state;
    timer->end_time = make_timeout_time_ms(1000);
}

static bool run_step(void *state)
{
    timer_task_t *timer = state;
    return !time_reached(timer->end_time);
}
//==============================================================================



// Dừng Task2
//==============================================================================
static void begin_stop(void *state)
{
    (void)state; // Task thử thời gian chưa có giao dịch cần hủy.
}

static task_stop_result_t stop_step(void *state)
{
    (void)state;
    return TASK_STOP_DONE;
}
//==============================================================================



// Biến/Hằng
//==============================================================================
static timer_task_t timer;
static const task_ops_t ops = {
    .start = start, .run_step = run_step,
    .begin_stop = begin_stop, .stop_step = stop_step
};
const task_t task2 = { .ops = &ops, .state = &timer };
//==============================================================================
