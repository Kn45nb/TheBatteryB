# RBP_PicoW

Firmware C cho Raspberry Pi Pico W (RP2040), sử dụng Pico SDK. Nhánh `2OLED`
điều khiển hai màn hình OLED SSD1308 128 × 64 qua hai bus I²C độc lập.

## Cách firmware hoạt động

- Core 0 quét GP10 (A), GP11 (B), GP12 (C) mỗi 1 ms. A và B có khóa riêng 500 ms. C phát một lệnh khi mức nhấn ổn định 5 ms và chỉ nhận lần kế sau khi mức nhả đã ổn định 5 ms.
- Core 1 chạy một task. A chọn Task1, B chọn Task2 trong 1000 ms. Nhấn nút của task kia lúc bận báo 2 nháy nhanh. Hai cạnh A+B trong cùng lượt quét báo 3 nháy. LED onboard sáng 100 ms, tắt 100 ms giữa các nháy. Nhịp bình thường là 1 Hz.
- Task1 dựng khung đầu rồi truyền hai màn song song bằng hai kênh DMA. Hai cặp đệm luân phiên theo lịch 30 Hz. ButtonC chặn bàn giao khung mới. Khi đến bước dừng, driver hủy DMA đang truyền rồi trả kênh. OLED có thể giữ một phần khung cuối. Biến `task1_io_error` ghi nhận lỗi để theo dõi bằng debugger.
- Task2 hiện là khối thử thời gian. Khi bổ sung thao tác ghi bộ nhớ, cần xác định điểm dừng an toàn cho thao tác đó.

## Thêm một task

Mỗi module xuất một đối tượng `const task_t` ghép bảng hàm `task_ops_t` với dữ liệu riêng có thời gian sống tĩnh. Task2 là ví dụ tối giản. Thêm nguồn và đường dẫn header vào CMake, rồi ánh xạ lệnh chạy đến đối tượng mới trong `main.c`.

- `start` khởi tạo từng lượt, `run_step` làm một bước và trả false khi hoàn tất tự nhiên.
- `begin_stop` được gọi đúng một lần, kể cả khi ButtonC đến trước bước khởi tạo. Chỉ thu hồi tài nguyên đã mượn.
- `stop_step` trả PENDING nếu đang dọn, DONE khi đã an toàn, hoặc FAULT để khóa bộ điều phối khi chưa thể trả tài nguyên an toàn.
- Dùng `task_try_commit` cho thao tác bàn giao ngắn cần đồng bộ với ButtonC. Vẽ, đợi ngoại vi và dọn dẹp đều chạy ngoài khóa.

## Kết nối phần cứng

| Màn hình | Bus | SDA | SCL | Địa chỉ I²C 7 bit | Kết quả dự kiến |
| --- | --- | --- | --- | --- | --- |
| OLED 1 | `i2c0` | GP4, chân 6 | GP5, chân 7 | `0x3C` | Hình vuông xoay |
| OLED 2 | `i2c1` | GP6, chân 9 | GP7, chân 10 | `0x3C` | Bộ đếm giây |

Nối GND chung giữa Pico W và hai module. Mỗi bus chạy ở 400 kHz và cần điện
trở kéo lên 3,3 V trên cả SDA và SCL. Có thể dùng điện trở kéo sẵn trên module
nếu chúng đã được nối về 3,3 V.

Hai OLED có thể dùng cùng địa chỉ vì nằm trên hai bus riêng. Địa chỉ được khai báo trong mảng `oled` của Task1.

## Cấu trúc dự án

```text
RBP_PicoW/
├── main.c
├── CMakeLists.txt
├── build-offline.cmd
├── README.md
├── LICENSE
├── .mod/
│   └── Task1/
│       ├── task1.c
│       └── task1.h
├── .lib/
│   └── SSD1308/
│       ├── ssd1308.c
│       └── ssd1308.h
└── pico-sdk-master/
```

## Build offline trên Windows x64

Đặt `pico-sdk-master/` cạnh `CMakeLists.txt` và chuẩn bị bộ công cụ sau.

| Công cụ | Đường dẫn từ thư mục gốc |
| --- | --- |
| CMake 4.5.1 | `.tool/cmake 4.5.1/bin/cmake.exe` |
| Ninja 1.13.2 | `.tool/ninja v1.13.2/ninja.exe` |
| Arm GNU Toolchain 15.3.rel2 | `.tool/arm-gnu 15.3.rel2/bin/arm-none-eabi-gcc.exe` |
| pioasm 2.3.1 | Thư mục `.tool/pioasm/` từ pico-sdk-tools cho Windows (gồm tệp cấu hình CMake) |
| picotool 2.3.1 | `.tool/picotool/picotool.exe` |
| Python 3 | Trong `PATH` hoặc tại `.tool/python/python.exe` |

Khi chuyển sang máy mới, chép riêng `.tool/` vì thư mục này bị Git bỏ qua.
Chép nguyên thư mục CMake và Arm GNU Toolchain để giữ các thành phần đi kèm.
Để script tạo mới `build-offline/` vì cache CMake chứa đường dẫn của máy cũ.

Mở PowerShell tại thư mục gốc và chạy:

```powershell
# Kiểm tra biên dịch và liên kết, tạo build-offline\main.elf
.\build-offline.cmd check

# Build và xuất build-offline\main.uf2
.\build-offline.cmd
```

Chế độ `check` chạy được khi chưa có `picotool.exe`. Nếu đã có `main.uf2` từ
lần trước, tệp đó chỉ được cập nhật khi chạy lệnh xuất UF2 thành công.

LED onboard cần driver CYW43 trong `pico-sdk-master/lib/cyw43-driver/`. Phiên bản tương ứng SDK 2.3.1 là `055d64274b014dd7b1c2fc94d26e8a18face7124`. Build offline cần có sẵn driver và công cụ pioasm.

### IntelliSense trong VS Code

Trong extension C/C++, đặt **Compile Commands** thành:

```text
${workspaceFolder}/build-offline/compile_commands.json
```

`build-offline.cmd` tạo tệp này trong bước cấu hình CMake.

## Nạp và kiểm tra

1. Giữ nút **BOOTSEL** khi cắm Pico W vào máy tính qua USB.
2. Chép `build-offline\main.uf2` vào ổ `RPI-RP2`.
3. Sau khi bo khởi động lại, nhấn A để kiểm tra hình vuông trên OLED 1 và bộ đếm giây trên OLED 2. Nhấn C để dừng.

Nếu một màn hình trống, kiểm tra nguồn, GND, SDA/SCL, điện trở kéo lên và địa
chỉ I²C của module đó.

## Giấy phép

Mã do Kn45nb phát hành theo [RBP_PicoW Noncommercial License 1.0](LICENSE)
được sử dụng miễn phí cho mục đích phi thương mại. Khi chia sẻ mã, bản sửa đổi
hoặc firmware có chứa mã thuộc giấy phép này, hãy kèm toàn văn `LICENSE`,
giữ thông báo bản quyền và ghi rõ phần đã sửa đổi.

Cần mua giấy phép riêng trước khi sử dụng vào mục đích thương mại theo mục 3
của `LICENSE`. [Liên hệ Kn45nb](https://github.com/Kn45nb)

Pico SDK đi kèm áp dụng [giấy phép BSD 3-Clause](pico-sdk-master/LICENSE.TXT).
Các thành phần bên thứ ba áp dụng giấy phép riêng của từng thành phần.
