# MÔI TRƯỜNG THIẾT KẾ VÀ TÁI LẬP EDA

## 1. Thông tin đề tài

**Tên đề tài:** Thiết kế và đánh giá IP số FIFO từ RTL đến GDSII bằng quy trình EDA mã nguồn mở.

- Mã đề tài: A4-T01
- Sinh viên: Khổng Thị Dung
- Mã sinh viên: 21012374
- Giảng viên hướng dẫn: ThS. Đinh Văn Nam

## 2. Mục đích

Tài liệu ghi nhận môi trường phần mềm, phiên bản công cụ,
thư viện công nghệ và điều kiện thực nghiệm được sử dụng
trong quá trình triển khai và đánh giá hai kiến trúc FIFO.

Việc cố định môi trường giúp hạn chế sai lệch giữa các
lần chạy và hỗ trợ đối chiếu kết quả.

## 3. Môi trường hệ thống

| Thành phần | Thông tin |
|---|---|
| Hệ điều hành thực thi | Ubuntu trên WSL |
| Môi trường container | Docker |
| Docker phiên bản tham chiếu | 29.8.0 |
| Kiến trúc Docker image | amd64 |
| Trình thông dịch | Bash |
| Ngôn ngữ hỗ trợ | Python 3 |
| Quản lý phiên bản | Git |

## 4. Các công cụ EDA

| Công cụ | Chức năng |
|---|---|
| Icarus Verilog | Biên dịch RTL và testbench |
| VVP | Thực thi mô phỏng |
| GTKWave | Quan sát dạng sóng |
| Yosys | Tổng hợp logic |
| ABC | Tối ưu và ánh xạ logic |
| OpenLane | Điều phối quy trình RTL đến GDSII |
| OpenROAD | Floorplan, placement, CTS và routing |
| OpenSTA | Phân tích thời gian tĩnh |
| OpenRCX | Trích xuất ký sinh |
| Magic | Kiểm tra DRC và xử lý layout |
| Netgen | Kiểm tra LVS |
| KLayout | Quan sát và kiểm tra layout |
| Docker | Đóng gói môi trường công cụ |

## 5. Phiên bản công cụ tham chiếu

### 5.1. OpenLane

Phiên bản:

    v1.0.2

Git commit:

    ff5509f65b17bfa4068d5336495ab1718987ff69

### 5.2. Docker image

    ghcr.io/the-openroad-project/openlane:ff5509f65b17bfa4068d5336495ab1718987ff69-amd64

### 5.3. Yosys

    Yosys 0.30+48
    Git SHA: 14d50a176d5

### 5.4. OpenROAD

    41a51eaf4ca2171c92ff38afb91eb37bbd3f36da

### 5.5. Process Design Kit

- Công nghệ: SKY130A.
- Standard cell library: sky130_fd_sc_hd.

PDK revision:

    0fe599b2afb6708d281543108caf8310912f54af

## 6. Điều kiện thiết kế

| Tham số | Giá trị |
|---|---|
| DATA_WIDTH | 8 bit |
| DEPTH | 16 phần tử |
| Clock frequency | 50 MHz |
| Clock period | 20 ns |
| SYNTH_STRATEGY | AREA 0 |
| SYNTH_CLOCK_UNCERTAINTY | 0,25 ns |
| SYNTH_CLOCK_TRANSITION | 0,15 ns |
| SYNTH_TIMING_DERATE | 0,05 |
| FP_CORE_UTIL | 35% |
| PL_TARGET_DENSITY | 0,45 |
| FP_ASPECT_RATIO | 1,0 |

Hai kiến trúc sử dụng cùng điều kiện triển khai.

## 7. Điều kiện phân tích PVT

| Thành phần | Giá trị |
|---|---|
| Process | TT |
| Voltage | 1,80 V |
| Temperature | 25 °C |

Thư viện Liberty:

    sky130_fd_sc_hd__tt_025C_1v80.lib

Trong đó:

- tt biểu thị góc công nghệ Typical–Typical.
- 025C biểu thị nhiệt độ danh định 25 °C.
- 1v80 biểu thị điện áp nguồn danh định 1,80 V.

Các thông số trên được xác định từ thư viện
công nghệ sử dụng trong phân tích.

## 8. Điều kiện phân tích công suất

| Thông số | Giá trị |
|---|---|
| Workload | Streaming |
| Clock | 50 MHz |
| Số chu kỳ | 10.000 |
| Switching activity | Gate-level zero-delay VCD |
| Parasitics | Nominal SPEF |
| Công cụ | OpenROAD |

Kết quả công suất là giá trị ước lượng trong
điều kiện hoạt động đã lựa chọn.

## 9. Cài đặt công cụ cơ bản

```bash
sudo apt update
sudo apt install -y git python3 iverilog gtkwave klayout yosys
```

Docker cần được cài đặt và có quyền truy cập
Docker daemon từ Ubuntu.

Kiểm tra:

```bash
docker version
docker info
git --version
python3 --version
iverilog -V
yosys -V
```

## 10. Chuẩn bị OpenLane

Nếu chưa có thư mục OpenLane, thực hiện:

```bash
git clone https://github.com/The-OpenROAD-Project/OpenLane.git ~/OpenLane
```

```bash
git -C ~/OpenLane checkout ff5509f65b17bfa4068d5336495ab1718987ff69
```

Kiểm tra:

```bash
git -C ~/OpenLane rev-parse HEAD
ls -lh ~/OpenLane/flow.tcl
```

Nếu đã có OpenLane, cần kiểm tra trạng thái Git
và bảo toàn các thay đổi cá nhân trước khi đổi phiên bản.

## 11. Chuẩn bị Docker image

```bash
docker pull ghcr.io/the-openroad-project/openlane:ff5509f65b17bfa4068d5336495ab1718987ff69-amd64
```

Kiểm tra:

```bash
docker images
```

## 12. Chuẩn bị PDK

PDK SKY130A được quản lý bằng Ciel trong
môi trường tham chiếu.

Đường dẫn mặc định:

    ~/.ciel/sky130A

Phiên bản PDK yêu cầu:

    0fe599b2afb6708d281543108caf8310912f54af

Kiểm tra:

```bash
readlink -f ~/.ciel/sky130A
```

```bash
ls ~/.ciel/sky130A/libs.ref/sky130_fd_sc_hd/
```

```bash
ls ~/.ciel/sky130A/libs.tech/openlane/
```

Người sử dụng cần chuẩn bị đúng phiên bản PDK trên
trước khi thực hiện quy trình tự động.

## 13. Biến môi trường

```bash
export OPENLANE_ROOT="$HOME/OpenLane"
export PDK_ROOT="$HOME/.ciel"
export PDK="sky130A"
export STD_CELL_LIBRARY="sky130_fd_sc_hd"
```

Nếu sử dụng thư mục khác, cần điều chỉnh
OPENLANE_ROOT và PDK_ROOT tương ứng.

## 14. Kiểm tra thư viện Liberty

```bash
LIB="$HOME/.ciel/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib"
```

```bash
grep -E 'nom_temperature|nom_voltage|nom_process' "$LIB"
```

## 15. Giới hạn môi trường

Các phiên bản công cụ, PDK và cấu hình thiết kế
có thể ảnh hưởng đến kết quả tổng hợp,
thiết kế vật lý và phân tích PPA.

Kết quả tham chiếu đã được tái lập trên
môi trường Ubuntu/WSL của người thực hiện.

Khả năng tái lập trên các máy tính khác
cần được xác nhận bằng thực nghiệm độc lập.

## 16. Tài liệu và minh chứng

- [Hướng dẫn tái lập](RTL_TO_GDSII_REPRODUCTION.md)
- [Thông tin môi trường thực nghiệm](../results/reproduction_summary/environment/reproduction_environment.txt)
- [Báo cáo tái lập](../results/reproduction_summary/REPRODUCTION_RESULTS.md)
- [Hướng dẫn demo](../demo/README.md)
