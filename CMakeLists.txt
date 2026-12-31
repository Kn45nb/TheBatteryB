cmake_minimum_required(VERSION 3.13)

# Chọn bo Pico W và lấy Pico SDK từ thư mục cục bộ của dự án.
set(PICO_BOARD pico_w)
include("${CMAKE_CURRENT_LIST_DIR}/pico-sdk-master/pico_sdk_init.cmake")

project(main C CXX ASM)
if(EXISTS "${CMAKE_CURRENT_LIST_DIR}/.tool/pioasm/pioasmConfig.cmake")
    set(pioasm_DIR "${CMAKE_CURRENT_LIST_DIR}/.tool/pioasm")
endif()
pico_sdk_init()

# Tạo target firmware và bổ sung mã nguồn của các tác vụ cùng driver.
add_executable(main main.c)

target_sources(main PRIVATE
    .mod/Task/task.c
    .mod/Task1/task1.c
    .mod/Task2/task2.c
    .lib/SSD1308/ssd1308.c
)

# Thêm đường dẫn tới header của các tác vụ và driver.
target_include_directories(main PRIVATE
    .mod/Task
    .mod/Task1
    .mod/Task2
    .lib/SSD1308
)

# Liên kết hỗ trợ hai core, đồng bộ liên lõi, I²C và DMA.
target_link_libraries(main PRIVATE
    pico_stdlib
    pico_multicore
    pico_sync
    pico_cyw43_arch_none
    m
    hardware_i2c
    hardware_dma
)

pico_add_extra_outputs(main)
