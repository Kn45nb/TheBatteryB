// Infomation
//==============================================================================
// Tệp          : .mod/Task/task.h
// Bo mạch      : Raspberry Pi Pico W (RP2040)
// Công cụ      : Arm GNU Toolchain 15.3.rel2, Ninja 1.13.2, CMake 4.5.1
// SDK          : Pico SDK (pico-sdk-master)
// Tác giả      : @Kn45nb
// Mô tả        : Khai báo giao diện Task, kết quả dừng và các hàm điều phối.
//==============================================================================



// Thư viện
//==============================================================================
#ifndef TASK_H
#define TASK_H

#include <stdbool.h>
//==============================================================================



// Kiểu dữ liệu và giao diện Task
//==============================================================================
typedef enum
{
    TASK_STOP_PENDING,
    TASK_STOP_DONE,
    TASK_STOP_FAULT
} task_stop_result_t;

typedef struct
{
    void (*start)(void *state);
    bool (*run_step)(void *state); // true nếu còn việc, false để bắt đầu dọn.
    void (*begin_stop)(void *state);
    task_stop_result_t (*stop_step)(void *state);
} task_ops_t;

typedef struct
{
    const task_ops_t *ops;
    void *state;
} task_t;

typedef enum
{
    TASK_ACCEPTED,
    TASK_ALREADY_ACTIVE,
    TASK_BUSY
} task_request_t;
//==============================================================================



// Hàm điều phối
//==============================================================================
void task_scheduler_init(void);
task_request_t task_request_start(const task_t *task);
void task_request_stop(void);
// Core 1 gọi đến khi trả false. Mỗi lần chạy một bước vòng đời.
bool task_scheduler_step(void);
// Chỉ dùng cho bàn giao ngắn trên Core 1. ButtonC và bàn giao dùng cùng khóa.
bool task_try_commit(void (*commit)(void *), void *state);
//==============================================================================

#endif
