// Infomation
//==============================================================================
// Tệp          : .lib/SSD1308/ssd1308.c
// Bo mạch      : Raspberry Pi Pico W (RP2040)
// Công cụ      : Arm GNU Toolchain 15.3.rel2, Ninja 1.13.2, CMake 4.5.1
// SDK          : Pico SDK (pico-sdk-master)
// Tác giả      : @Kn45nb
// Mô tả        : Khởi tạo SSD1308 và truyền ảnh qua I²C bằng DMA.
//==============================================================================



// Thư viện
//==============================================================================
#include <stddef.h>
#include <string.h>

#include "pico/time.h"
#include "hardware/dma.h"
#include "hardware/gpio.h"

#include "ssd1308.h"
//==============================================================================



// Biến/Hằng
//==============================================================================
#define OLED_WIDTH              SSD1308_WIDTH
#define OLED_HEIGHT             SSD1308_HEIGHT
#define OLED_PAGE_HEIGHT        SSD1308_PAGE_HEIGHT
#define OLED_PAGE_COUNT         (OLED_HEIGHT / OLED_PAGE_HEIGHT)
#define OLED_COMMAND_CONTROL    0x00u   // Byte điều khiển cho gói lệnh.
#define OLED_DATA_CONTROL       0x40u   // Byte điều khiển cho gói dữ liệu ảnh.
#define OLED_I2C_TIMEOUT_US     30000u  // Thời hạn mỗi lần ghi I²C [µs].

#define DIGIT_COUNT             10u
#define DIGIT_WIDTH             5u
#define DIGIT_HEIGHT            7u
#define DIGIT_SCALE             8u
#define DIGIT_LEFT              ((OLED_WIDTH - DIGIT_WIDTH * DIGIT_SCALE) / 2u)
#define DIGIT_TOP               ((OLED_HEIGHT - DIGIT_HEIGHT * DIGIT_SCALE) / 2u)

static const uint8_t display_on[] = { OLED_COMMAND_CONTROL, 0xAF };

static const uint8_t init_commands[] = {
    OLED_COMMAND_CONTROL,
    0xAE,                    // Tắt màn hình.
    0xD5, 0x80,              // Đặt xung nhịp hiển thị.
    0xA8, OLED_HEIGHT - 1u,  // Đặt tỷ lệ quét cho 64 hàng.
    0xD3, 0x00,              // Đặt độ lệch hiển thị về 0.
    0x40,                    // Bắt đầu hiển thị từ hàng 0.
    0x8D, 0x14,              // Bật mạch bơm điện tích nội.
    0x20, 0x02,              // Chọn chế độ địa chỉ theo trang.
    0xA1,                    // Đảo ánh xạ các cột SEG.
    0xC8,                    // Đảo hướng quét các hàng COM.
    0xDA, 0x12,              // Cấu hình chân COM cho 64 hàng.
    0x81, 0x7F,              // Đặt độ tương phản.
    0xD9, 0xF1,              // Đặt thời gian nạp trước.
    0xDB, 0x40,              // Đặt mức điện áp VCOMH.
    0xA4,                    // Hiển thị nội dung từ RAM.
    0xA6,                    // Hiển thị theo cực tính bình thường.
    0x2E,                    // Tắt cuộn màn hình.
};

// Mỗi phần tử là một cột của chữ số 5 × 7. Bit 0 là pixel trên cùng.
static const uint8_t digit_font[DIGIT_COUNT][DIGIT_WIDTH] = {
    { 0x3E, 0x51, 0x49, 0x45, 0x3E }, // 0
    { 0x00, 0x42, 0x7F, 0x40, 0x00 }, // 1
    { 0x42, 0x61, 0x51, 0x49, 0x46 }, // 2
    { 0x21, 0x41, 0x45, 0x4B, 0x31 }, // 3
    { 0x18, 0x14, 0x12, 0x7F, 0x10 }, // 4
    { 0x27, 0x45, 0x45, 0x45, 0x39 }, // 5
    { 0x3C, 0x4A, 0x49, 0x49, 0x30 }, // 6
    { 0x01, 0x71, 0x09, 0x05, 0x03 }, // 7
    { 0x36, 0x49, 0x49, 0x49, 0x36 }, // 8
    { 0x06, 0x49, 0x49, 0x29, 0x1E }, // 9
};
//==============================================================================



// Hàm
//==============================================================================
static bool oled_write(const ssd1308_t *display,
                       const uint8_t *packet,
                       size_t length)
{
    // Mỗi phần tử 16 bit chứa byte dữ liệu và bit STOP của bộ I²C.
    uint16_t commands[1u + OLED_WIDTH];

    if (length == 0u || length > sizeof commands / sizeof commands[0])
    {
        return false;
    }

    for (size_t index = 0; index < length; ++index)
    {
        commands[index] = packet[index];
    }

    commands[length - 1u] |= I2C_IC_DATA_CMD_STOP_BITS;

    i2c_hw_t *const hw = i2c_get_hw(display->bus);
    const unsigned int channel = (unsigned int)display->dma_channel;
    const absolute_time_t deadline = make_timeout_time_us(OLED_I2C_TIMEOUT_US);

    // Chờ bộ I²C tắt trước khi thay địa chỉ thiết bị đích.
    hw->enable = 0u;
    while ((hw->enable_status & I2C_IC_ENABLE_STATUS_IC_EN_BITS) != 0u)
    {
        if (time_reached(deadline))
        {
            return false;
        }
        tight_loop_contents();
    }

    hw->tar = display->address;
    (void)hw->clr_tx_abrt;
    (void)hw->clr_stop_det;
    hw->enable = I2C_IC_ENABLE_ENABLE_BITS;

    // DMA đọc tuần tự từ mảng và ghi vào thanh ghi DATA_CMD theo nhịp DREQ.
    dma_channel_config config = dma_channel_get_default_config(channel);
    channel_config_set_transfer_data_size(&config, DMA_SIZE_16);
    channel_config_set_read_increment(&config, true);
    channel_config_set_write_increment(&config, false);
    channel_config_set_dreq(&config, i2c_get_dreq(display->bus, true));

    dma_channel_configure(channel, &config, &hw->data_cmd,
                          commands, (uint32_t)length, true);

    for (;;)
    {
        const uint32_t status = hw->raw_intr_stat;

        if ((status & I2C_IC_RAW_INTR_STAT_TX_ABRT_BITS) != 0u ||
            time_reached(deadline))
        {
            // Dừng DMA trước khi thoát vì commands là vùng đệm cục bộ.
            dma_channel_abort(channel);
            (void)hw->clr_tx_abrt;
            (void)hw->clr_stop_det;
            hw->enable = 0u;
            return false;
        }

        // Chờ cả DMA ghi xong FIFO và bộ I²C phát điều kiện STOP.
        if ((status & I2C_IC_RAW_INTR_STAT_STOP_DET_BITS) != 0u &&
            !dma_channel_is_busy(channel))
        {
            (void)hw->clr_stop_det;
            return true;
        }

        tight_loop_contents();
    }
}

bool ssd1308_init(const ssd1308_t *display)
{
    return oled_write(display, init_commands, sizeof init_commands);
}

bool ssd1308_show_digit(const ssd1308_t *display, uint8_t digit)
{
    if (digit >= DIGIT_COUNT)
    {
        return false;
    }

    for (unsigned int page = 0; page < OLED_PAGE_COUNT; ++page)
    {
        const uint8_t set_page[] = {
            OLED_COMMAND_CONTROL,
            (uint8_t)(0xB0u + page),
            0x00,                // Bốn bit thấp của địa chỉ cột.
            0x10,                // Bốn bit cao của địa chỉ cột.
        };
        uint8_t data[1u + OLED_WIDTH] = { OLED_DATA_CONTROL };

        for (unsigned int column = 0; column < DIGIT_WIDTH; ++column)
        {
            const uint8_t glyph_column = digit_font[digit][column];
            uint8_t pixels = 0u;

            for (unsigned int bit = 0; bit < OLED_PAGE_HEIGHT; ++bit)
            {
                const unsigned int y = page * OLED_PAGE_HEIGHT + bit;

                if (y >= DIGIT_TOP && y < DIGIT_TOP + DIGIT_HEIGHT * DIGIT_SCALE)
                {
                    const unsigned int row = (y - DIGIT_TOP) / DIGIT_SCALE;

                    if ((glyph_column & (1u << row)) != 0u)
                    {
                        pixels |= (uint8_t)(1u << bit);
                    }
                }
            }

            // Lặp cột ảnh để phóng chữ số theo chiều ngang.
            for (unsigned int dx = 0; dx < DIGIT_SCALE; ++dx)
            {
                const unsigned int x = DIGIT_LEFT + column * DIGIT_SCALE + dx;
                data[1u + x] = pixels;
            }
        }

        if (!oled_write(display, set_page, sizeof set_page) ||
            !oled_write(display, data, sizeof data))
        {
            return false;
        }
    }

    return oled_write(display, display_on, sizeof display_on);
}

bool ssd1308_show_frame(const ssd1308_t *display,
                        const uint8_t *frame,
                        size_t frame_size)
{
    if (frame == NULL || frame_size != SSD1308_FRAME_BYTES)
    {
        return false;
    }

    uint8_t data[1u + OLED_WIDTH] = { OLED_DATA_CONTROL };

    for (unsigned int page = 0; page < OLED_PAGE_COUNT; ++page)
    {
        const uint8_t set_page[] = {
            OLED_COMMAND_CONTROL,
            (uint8_t)(0xB0u + page),
            0x00u,               // Bốn bit thấp của địa chỉ cột.
            0x10u,               // Bốn bit cao của địa chỉ cột.
        };

        // Byte đầu điều khiển gói dữ liệu. Phần còn lại là ảnh của một trang.
        memcpy(data + 1u, frame + page * OLED_WIDTH, OLED_WIDTH);

        if (!oled_write(display, set_page, sizeof set_page) ||
            !oled_write(display, data, sizeof data))
        {
            return false;
        }
    }

    return oled_write(display, display_on, sizeof display_on);
}
//==============================================================================



// Truyền khung không đồng bộ bằng DMA
//==============================================================================
// Một luồng DMA cho mỗi bus. Mỗi gói có STOP ở từ lệnh cuối cùng.
bool ssd1308_open(ssd1308_t *display, unsigned int sda, unsigned int scl)
{
    display->dma_channel = dma_claim_unused_channel(false);
    if (display->dma_channel < 0)
        return false;

    i2c_init(display->bus, 400000);
    gpio_set_function(sda, GPIO_FUNC_I2C);
    gpio_set_function(scl, GPIO_FUNC_I2C);
    gpio_pull_up(sda);
    gpio_pull_up(scl);
    i2c_hw_t *hw = i2c_get_hw(display->bus);
    hw->enable = 0;
    absolute_time_t limit = make_timeout_time_ms(1);
    while (hw->enable_status & I2C_IC_ENABLE_STATUS_IC_EN_BITS)
    {
        if (time_reached(limit))
        {
            ssd1308_close(display);
            return false;
        }
    }
    hw->tar = display->address;
    hw->enable = I2C_IC_ENABLE_ENABLE_BITS;
    return true;
}

void ssd1308_prepare(ssd1308_transfer_t *tx, const uint8_t *pixels, bool initialize)
{
    unsigned int n = 0;
    if (initialize)
    {
        for (unsigned int i = 0; i < sizeof init_commands; ++i)
            tx->words[n++] = init_commands[i];
        tx->words[n - 1] |= I2C_IC_DATA_CMD_STOP_BITS;
    }
    for (unsigned int page = 0; page < OLED_PAGE_COUNT; ++page)
    {
        tx->words[n++] = OLED_COMMAND_CONTROL;
        tx->words[n++] = 0xB0 | page;
        tx->words[n++] = 0x00;
        tx->words[n++] = 0x10 | I2C_IC_DATA_CMD_STOP_BITS;
        tx->words[n++] = OLED_DATA_CONTROL;
        for (unsigned int x = 0; x < OLED_WIDTH; ++x)
            tx->words[n++] = *pixels++;
        tx->words[n - 1] |= I2C_IC_DATA_CMD_STOP_BITS;
    }
    tx->words[n++] = OLED_COMMAND_CONTROL;
    tx->words[n++] = 0xAF | I2C_IC_DATA_CMD_STOP_BITS;
    tx->count = n;
}

void ssd1308_submit(const ssd1308_t *display, const ssd1308_transfer_t *tx)
{
    i2c_hw_t *hw = i2c_get_hw(display->bus);
    (void)hw->clr_tx_abrt;
    (void)hw->clr_stop_det;
    dma_channel_config c = dma_channel_get_default_config(display->dma_channel);
    channel_config_set_transfer_data_size(&c, DMA_SIZE_16);
    channel_config_set_dreq(&c, i2c_get_dreq(display->bus, true));
    dma_channel_configure(display->dma_channel, &c, &hw->data_cmd, tx->words, tx->count, true);
}

int ssd1308_transfer_status(const ssd1308_t *display)
{
    i2c_hw_t *hw = i2c_get_hw(display->bus);
    if (hw->raw_intr_stat & I2C_IC_RAW_INTR_STAT_TX_ABRT_BITS)
        return -1;
    if (dma_channel_is_busy(display->dma_channel))
        return 0;
    // STOP cũng xuất hiện giữa các trang. Chờ FIFO trống và bus nghỉ.
    uint32_t status = hw->status;
    if (!(status & I2C_IC_STATUS_TFE_BITS) || (status & I2C_IC_STATUS_ACTIVITY_BITS))
        return 0;
    if (hw->raw_intr_stat & I2C_IC_RAW_INTR_STAT_TX_ABRT_BITS)
        return -1;
    return (hw->raw_intr_stat & I2C_IC_RAW_INTR_STAT_STOP_DET_BITS) ? 1 : 0;
}

void ssd1308_close(ssd1308_t *display)
{
    if (display->dma_channel < 0)
        return;
    dma_channel_cleanup(display->dma_channel);
    i2c_deinit(display->bus);
    dma_channel_unclaim(display->dma_channel);
    display->dma_channel = -1;
}
//==============================================================================



// Vẽ số giây vào bộ đệm ảnh
//==============================================================================
void ssd1308_draw_seconds(uint8_t *pixels, uint32_t seconds)
{
    uint8_t digits[10];
    unsigned int count = 0;
    do
    {
        digits[count++] = seconds % 10;
        seconds /= 10;
    } while (seconds);
    const unsigned int scale = count <= 7 ? 3 : 2;
    unsigned int left = (OLED_WIDTH - (6 * count - 1) * scale) / 2;
    unsigned int top = (OLED_HEIGHT - 7 * scale) / 2;
    while (count)
    {
        const uint8_t *glyph = digit_font[digits[--count]];
        for (unsigned int y = 0; y < 7 * scale; ++y)
        {
            for (unsigned int x = 0; x < 5 * scale; ++x)
            {
                if (glyph[x / scale] & (1u << (y / scale)))
                    pixels[((top + y) / 8) * OLED_WIDTH + left + x] |= 1u << ((top + y) % 8);
            }
        }
        left += 6 * scale;
    }
}
//==============================================================================
