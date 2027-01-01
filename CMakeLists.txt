cmake_minimum_required(VERSION 3.13)

set(CMAKE_C_STANDARD 11)
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)
set(PICO_BOARD pico_w CACHE STRING "Board type")

# Luôn nạp SDK trong checkout trước project().
include("${CMAKE_CURRENT_LIST_DIR}/pico_sdk_import.cmake")
project(TheBatteryB C CXX ASM)

# Chỉ dùng công cụ trên máy. Nếu thiếu pioasm, SDK có thể biên dịch từ mã đi kèm.
find_program(LOCAL_PIOASM NAMES pioasm NO_CMAKE_FIND_ROOT_PATH)
if(LOCAL_PIOASM AND NOT TARGET pioasm)
    add_executable(pioasm IMPORTED GLOBAL)
    set_target_properties(pioasm PROPERTIES IMPORTED_LOCATION "${LOCAL_PIOASM}")
endif()

# Không kích hoạt đường tải picotool từ Git khi máy chỉ cần kiểm tra ELF.
find_program(LOCAL_PICOTOOL NAMES picotool NO_CMAKE_FIND_ROOT_PATH)
if(NOT PICO_NO_PICOTOOL)
    if(LOCAL_PICOTOOL)
        add_executable(picotool IMPORTED GLOBAL)
        set_target_properties(picotool PROPERTIES IMPORTED_LOCATION "${LOCAL_PICOTOOL}")
    else()
        set(PICO_NO_PICOTOOL ON)
        message(STATUS "No local picotool: UF2 disabled. Install picotool or set LOCAL_PICOTOOL and reconfigure.")
    endif()
endif()

pico_sdk_init()

add_executable(TheBatteryB
        TheBatteryB.c
)

pico_set_program_name(TheBatteryB "TheBatteryB")
pico_set_program_version(TheBatteryB "0.1")

# Nếu vẫn muốn giữ file PIO hiện tại trong tree thì cứ để dòng này.
pico_generate_pio_header(TheBatteryB "${CMAKE_CURRENT_LIST_DIR}/blink.pio")

# Không dùng stdio USB vì nó chiếm USB device.
pico_enable_stdio_uart(TheBatteryB 0)
pico_enable_stdio_usb(TheBatteryB 0)

target_link_libraries(TheBatteryB
        pico_stdlib
        pico_unique_id
        tinyusb_device
        tinyusb_board
        hardware_spi
        hardware_i2c
        hardware_pio
        pico_cyw43_arch_none
)

target_include_directories(TheBatteryB PRIVATE
        "${CMAKE_CURRENT_LIST_DIR}"
        "${CMAKE_CURRENT_LIST_DIR}/LIB"
)

pico_add_extra_outputs(TheBatteryB)
