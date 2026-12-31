// Infomation
//==============================================================================
// Tệp          : .lib/SSD1308/ssd1308.h
// Bo mạch      : Raspberry Pi Pico W (RP2040)
// Công cụ      : Arm GNU Toolchain 15.3.rel2, Ninja 1.13.2, CMake 4.5.1
// SDK          : Pico SDK (pico-sdk-master)
// Tác giả      : @Kn45nb
// Mô tả        : Khai báo cấu hình và các hàm điều khiển OLED SSD1308 128 × 64.
//==============================================================================



// Thư viện
//==============================================================================
#ifndef SSD1308_H
#define SSD1308_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

#include "hardware/i2c.h"
//==============================================================================



// Biến/Hằng
//==============================================================================
#define SSD1308_WIDTH           128u
#define SSD1308_HEIGHT          64u
#define SSD1308_PAGE_HEIGHT     8u
#define SSD1308_FRAME_BYTES     (SSD1308_WIDTH * (SSD1308_HEIGHT / SSD1308_PAGE_HEIGHT))
//==============================================================================



// Kiểu dữ liệu
//==============================================================================
typedef struct
{
    i2c_inst_t *bus;         // Bộ I²C đã được khởi tạo.
    uint8_t     address;     // Địa chỉ I²C 7 bit.
    int         dma_channel; // Kênh DMA do tác vụ hiển thị giữ.
} ssd1308_t;
//==============================================================================



// Hàm
//==============================================================================
// Cấu hình OLED và giữ màn hình tắt trong lúc chuẩn bị ảnh.
bool ssd1308_init(const ssd1308_t *display);

// Ghi chữ số từ 0 đến 9 vào giữa màn hình và bật màn hình.
bool ssd1308_show_digit(const ssd1308_t *display, uint8_t digit);

// Ghi toàn bộ ảnh theo thứ tự trang SSD1308 và bật màn hình khi ghi xong.
bool ssd1308_show_frame(const ssd1308_t *display,
                        const uint8_t *frame,
                        size_t frame_size);
//==============================================================================



// Kiểu dữ liệu của bộ đệm DMA
//==============================================================================
typedef struct
{
    uint16_t words[32 + 8 * (4 + 129) + 2];
    unsigned int count;
} ssd1308_transfer_t;
//==============================================================================



// Hàm truyền khung không đồng bộ
//==============================================================================
bool ssd1308_open(ssd1308_t *display, unsigned int sda, unsigned int scl);
void ssd1308_prepare(ssd1308_transfer_t *tx, const uint8_t *pixels, bool initialize);
void ssd1308_submit(const ssd1308_t *display, const ssd1308_transfer_t *tx);
int ssd1308_transfer_status(const ssd1308_t *display);
void ssd1308_close(ssd1308_t *display);
//==============================================================================



// Hàm dựng ảnh
//==============================================================================
void ssd1308_draw_seconds(uint8_t *pixels, uint32_t seconds);
//==============================================================================

#endif
