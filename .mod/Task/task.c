// Infomation
//==============================================================================
// Tệp          : .mod/Task/task.c
// Bo mạch      : Raspberry Pi Pico W (RP2040)
// Công cụ      : Arm GNU Toolchain 15.3.rel2, Ninja 1.13.2, CMake 4.5.1
// SDK          : Pico SDK (pico-sdk-master)
// Tác giả      : @Kn45nb
// Mô tả        : Điều phối vòng đời task và đồng bộ lệnh chạy, lệnh ButtonC giữa hai core.
//==============================================================================



// Thư viện
//==============================================================================
#include "task.h"
#include <stddef.h>
#include "pico/critical_section.h"
//==============================================================================



// Trạng thái vòng đời
//==============================================================================
// STARTING cho phép hủy lệnh trước khi task chiếm bất kỳ tài nguyên nào.
typedef enum
{
    IDLE,
    STARTING,
    RUNNING,
    STOP_REQUESTED,
    STOPPING,
    STOP_FAULT
} phase_t;
//==============================================================================



// Biến/Hằng
//==============================================================================
static critical_section_t lock;
static const task_t *active;
static phase_t phase;
//==============================================================================



// Khởi tạo và tiếp nhận lệnh
//==============================================================================
void task_scheduler_init(void)
{
    critical_section_init(&lock);
}

task_request_t task_request_start(const task_t *task)
{
    critical_section_enter_blocking(&lock);
    task_request_t result = TASK_BUSY;
    if (phase == IDLE)
    {
        active = task;
        phase = STARTING;
        result = TASK_ACCEPTED;
    }
    else if (active == task)
    {
        result = TASK_ALREADY_ACTIVE;
    }
    critical_section_exit(&lock);
    return result;
}

void task_request_stop(void)
{
    critical_section_enter_blocking(&lock);
    if (phase == STARTING || phase == RUNNING)
    {
        phase = STOP_REQUESTED;
    }
    critical_section_exit(&lock);
}
//==============================================================================



// Bàn giao công việc và chuyển trạng thái
//==============================================================================
bool task_try_commit(void (*commit)(void *), void *state)
{
    critical_section_enter_blocking(&lock);
    bool allowed = phase == RUNNING;
    if (allowed)
        commit(state);
    critical_section_exit(&lock);
    return allowed;
}

bool task_scheduler_step(void)
{
    critical_section_enter_blocking(&lock);
    phase_t current = phase;
    const task_t *task = active;
    if (current == STARTING)
        phase = RUNNING;
    critical_section_exit(&lock);

    switch (current)
    {
    case STARTING:
        task->ops->start(task->state);
        break;
    case RUNNING:
        if (!task->ops->run_step(task->state))
            task_request_stop();
        break;
    case STOP_REQUESTED:
        // begin_stop phải an toàn cả khi ButtonC đến trước start().
        task->ops->begin_stop(task->state);
        critical_section_enter_blocking(&lock);
        phase = STOPPING;
        critical_section_exit(&lock);
        break;
    case STOPPING:
    {
        task_stop_result_t result = task->ops->stop_step(task->state);
        if (result == TASK_STOP_PENDING)
            break;
        critical_section_enter_blocking(&lock);
        if (result == TASK_STOP_DONE)
        {
            active = NULL;
            phase = IDLE;
        }
        else
        {
            phase = STOP_FAULT;
        }
        critical_section_exit(&lock);
        return false;
    }
    case IDLE:
    case STOP_FAULT:
        return false;
    }
    return true;
}
//==============================================================================
