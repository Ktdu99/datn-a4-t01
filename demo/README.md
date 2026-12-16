# HƯỚNG DẪN DEMO VÀ TÁI LẬP KẾT QUẢ ĐỒ ÁN FIFO IP

## 1. Thông tin đề tài

**Tên đề tài:** Thiết kế và đánh giá IP số FIFO từ RTL đến GDSII bằng quy trình EDA mã nguồn mở.

- Mã đề tài: A4-T01
- Sinh viên: Khổng Thị Dung
- Mã sinh viên: 21012374
- Giảng viên hướng dẫn: ThS. Đinh Văn Nam
- Phiên bản chương trình demo: 2.0

## 2. Mục đích

Tài liệu hướng dẫn người sử dụng thiết lập môi trường,
thực hiện kiểm chứng chức năng, quan sát dạng sóng,
kiểm tra layout và đối chiếu kết quả đánh giá PPA
của hai kiến trúc FIFO đồng bộ.

Các mục tiêu chính gồm:

- Kiểm tra tính đúng đắn của RTL.
- Kiểm chứng khả năng thay đổi tham số.
- Kiểm chứng tương đương chức năng A/B bằng mô phỏng.
- Quan sát các trường hợp biên của FIFO.
- Quan sát layout GDSII.
- So sánh diện tích, thời gian và công suất.
- Hỗ trợ tái lập kết quả trên môi trường Ubuntu.

## 3. Phạm vi tái lập

| Mức | Nội dung | Phương pháp |
|---|---|---|
| 1 | Kiểm tra môi trường | Chạy trực tiếp |
| 2 | Kiểm chứng chức năng A/B | Mô phỏng mới |
| 3 | Kiểm chứng T16 và T17 | Mô phỏng mới |
| 4 | Quan sát dạng sóng | VCD đã lưu |
| 5 | Quan sát layout | GDSII đã lưu |
| 6 | Đối chiếu PPA, DRC, LVS, STA | Báo cáo đã lưu |
| 7 | Tạo lại GDSII | Chạy riêng OpenLane |

Menu tự động kiểm tra các chức năng mô phỏng và
khả năng đọc báo cáo.

Việc tạo lại GDSII, chạy lại STA sau đi dây và
phân tích công suất cần thực hiện riêng trong
môi trường EDA tương ứng.

## 4. Đặc tả thiết kế

| Tham số | Giá trị |
|---|---|
| Loại FIFO | FIFO đồng bộ |
| DATA_WIDTH | 8 bit |
| DEPTH | 16 phần tử |
| Dung lượng | 128 bit |
| Tần số mục tiêu | 50 MHz |
| Chu kỳ clock | 20 ns |
| Cạnh kích hoạt | Cạnh lên |
| Reset | Đồng bộ, tích cực mức thấp |
| Công nghệ | SKY130A |
| Thư viện | sky130_fd_sc_hd |
| Chiến lược tổng hợp | AREA 0 |

## 5. Giao diện tín hiệu

| Tín hiệu | Hướng | Chức năng |
|---|---|---|
| clk | Input | Xung clock |
| rst_n | Input | Reset |
| wr_en | Input | Yêu cầu ghi |
| rd_en | Input | Yêu cầu đọc |
| wr_data | Input | Dữ liệu ghi |
| rd_data | Output | Dữ liệu đọc |
| full | Output | Trạng thái đầy |
| empty | Output | Trạng thái rỗng |
| overflow | Output | Yêu cầu ghi khi đầy |
| underflow | Output | Yêu cầu đọc khi rỗng |

Điều kiện chấp nhận ghi:

    wr_en && !full

Điều kiện chấp nhận đọc:

    rd_en && !empty

Khi không có thao tác đọc hợp lệ và không reset,
rd_data giữ nguyên giá trị trước đó.

## 6. So sánh hai kiến trúc

### 6.1. Kiến trúc A

File RTL:

    rtl/sync_fifo_count.v

Kiến trúc A sử dụng con trỏ ghi, con trỏ đọc
và bộ đếm số phần tử hợp lệ.

FIFO rỗng khi data_count bằng 0.

FIFO đầy khi data_count bằng DEPTH.

### 6.2. Kiến trúc B

File RTL:

    rtl/sync_fifo_pointer.v

Kiến trúc B sử dụng hai con trỏ mở rộng,
mỗi con trỏ có thêm một bit pha để xác định
trạng thái quay vòng.

FIFO rỗng khi hai con trỏ bằng nhau.

FIFO đầy khi phần địa chỉ bằng nhau và
bit pha của hai con trỏ khác nhau.

### 6.3. Mục đích so sánh

Hai kiến trúc sử dụng cùng giao diện, dung lượng,
đặc tả chức năng và điều kiện triển khai.

Việc thay đổi phương pháp quản lý trạng thái FIFO
cho phép đánh giá ảnh hưởng của kiến trúc điều khiển
đến diện tích, hiệu năng và công suất.

## 7. Cấu trúc thư mục chính

| Thư mục | Nội dung |
|---|---|
| rtl/ | Mã nguồn RTL |
| tb/ | Testbench SystemVerilog |
| scripts/ | Script thực thi và phân tích |
| openlane/ | Cấu hình triển khai ASIC |
| results/ | Kết quả và báo cáo |
| sim/ | Dữ liệu mô phỏng |
| docs/ | Đặc tả và tài liệu kỹ thuật |
| demo/ | Chương trình và hướng dẫn demo |
| demo/screenshots/ | Ảnh minh chứng dự phòng |

## 8. Công cụ sử dụng

| Công cụ | Chức năng |
|---|---|
| Ubuntu/WSL | Môi trường thực thi |
| Git | Quản lý phiên bản |
| Bash | Điều phối chương trình |
| Python 3 | Kiểm chứng và xử lý kết quả |
| Icarus Verilog | Biên dịch RTL và testbench |
| VVP | Chạy mô phỏng |
| GTKWave | Quan sát dạng sóng |
| Yosys | Tổng hợp logic |
| OpenLane | Điều phối quy trình ASIC |
| OpenROAD | Thiết kế vật lý |
| OpenSTA | Phân tích thời gian tĩnh |
| Magic | Kiểm tra quy tắc thiết kế |
| Netgen | Đối chiếu LVS |
| KLayout | Quan sát GDSII |
| Docker | Môi trường chạy OpenLane |

## 9. Cài đặt môi trường cơ bản

Sử dụng Ubuntu hoặc Ubuntu trên WSL có hỗ trợ GUI.

```bash
sudo apt update
sudo apt install -y git iverilog gtkwave klayout yosys python3
```

Kiểm tra phiên bản:

```bash
git --version
python3 --version
iverilog -V
vvp -V
yosys -V
gtkwave --version
klayout -v
```

Docker, OpenLane và PDK SKY130A được yêu cầu
khi triển khai lại thiết kế vật lý.

## 10. Lấy mã nguồn từ GitHub

```bash
git clone --branch feature/fifo-ip \
https://github.com/Ktdu99/datn-a4-t01.git
```

```bash
cd datn-a4-t01
git branch --show-current
git log -1 --oneline
git status --short
```

Nếu repository yêu cầu quyền truy cập,
người sử dụng cần tài khoản được cấp quyền.

Ghi lại mã commit trước khi thực hiện thí nghiệm.

Tất cả các lệnh tiếp theo được thực hiện
từ thư mục gốc của repository.

## 11. Kiểm tra môi trường

```bash
bash demo/check_environment.sh
```

Kết quả kỳ vọng:

    ENVIRONMENT_CHECK_PASS

Kiểm tra bổ sung bằng lựa chọn 1 của chương trình demo.

Script kiểm tra sự tồn tại của công cụ,
RTL, testbench, dữ liệu dạng sóng, GDSII,
báo cáo và ảnh dự phòng.

Việc kiểm tra file tồn tại chưa xác nhận
toàn bộ nội dung kỹ thuật của file.

## 12. Khởi động chương trình demo

```bash
bash demo/run_demo.sh
```

| Lựa chọn | Chức năng |
|---|---|
| 1 | Kiểm tra môi trường |
| 2 | Kiểm chứng chức năng A/B |
| 3 | Mở GTKWave |
| 4 | Mở layout A |
| 5 | Mở layout B |
| 6 | Mở đồng thời A và B |
| 7 | So sánh PPA |
| 8 | Demo dự phòng |
| 9 | Kiểm tra tự động nhanh |
| 10 | Giới thiệu và đặc tả |
| 11 | So sánh kiến trúc |
| 12 | Kiểm chứng T16 |
| 13 | Kiểm chứng T17 |
| 14 | Báo cáo vật lý và STA |
| 15 | Kiểm tra tự động mở rộng |
| 0 | Thoát |

Nhấn ENTER để quay lại menu sau khi thực hiện.

## 13. Kiểm chứng chức năng cơ bản

```bash
SEED=1 RANDOM_CYCLES=300 \
bash demo/run_demo_verification.sh
```

Các trường hợp kiểm tra gồm:

- Reset.
- Thứ tự dữ liệu FIFO.
- Ghi đến khi đầy.
- Đọc đến khi rỗng.
- Overflow.
- Underflow.
- Đọc và ghi đồng thời.
- Đọc và ghi đồng thời tại trạng thái đầy.
- Đọc và ghi đồng thời tại trạng thái rỗng.
- Quay vòng con trỏ.
- Reset khi FIFO đang chứa dữ liệu.
- Kiểm thử ngẫu nhiên.

Kết quả tham chiếu cho mỗi kiến trúc:

| Chỉ tiêu | Giá trị |
|---|---:|
| Random cycles | 300 |
| Tổng chu kỳ | 466 |
| Số phép kiểm tra | 1402 |
| Số lỗi | 0 |

Kết quả kỳ vọng:

    DEMO_A_PASS
    DEMO_B_PASS
    DEMO_LOG_VALIDATION_PASS
    FIFO_AB_DEMO_PASS

Seed đầu vào bằng 1. Giá trị seed được in
trong testbench có thể thay đổi sau thao tác
khởi tạo bộ sinh số ngẫu nhiên.

## 14. Kiểm chứng tham số T16

```bash
bash demo/run_demo.sh --t16
```

Script thực hiện:

    scripts/run_t16_parameter_matrix.py

Các cấu hình kiểm tra:

| DATA_WIDTH | DEPTH |
|---:|---:|
| 8 | 8 |
| 8 | 16 |
| 8 | 32 |
| 16 | 16 |

Mỗi cấu hình sử dụng hai seed:

- 1
- 20260924

Số chu kỳ ngẫu nhiên mỗi lượt là 2000.

Tổng số lượt kiểm tra:

    2 kiến trúc × 4 cấu hình × 2 seed = 16

Kết quả tham chiếu:

- 16/16 lượt PASS.
- 34.920 chu kỳ.
- 104.824 phép kiểm tra.
- 0 lỗi.

Kết quả kỳ vọng:

    T16_PARAMETER_MATRIX_PASS
    SOURCE_HASHES_PRESERVED_PASS

## 15. Kiểm chứng tương đương T17

```bash
bash demo/run_demo.sh --t17
```

Script thực hiện:

    scripts/run_t17_equivalence_matrix.py

Testbench:

    tb/tb_fifo_equivalence.sv

Hai kiến trúc nhận cùng kích thích đầu vào
và được kiểm tra với mô hình tham chiếu.

Kết quả tham chiếu:

- 8/8 lượt PASS.
- 17.383 chu kỳ.
- 260.985 phép kiểm tra.
- 0 lỗi.

Kết quả kỳ vọng:

    T17_EQUIVALENCE_MATRIX_PASS
    ALL_COVERAGE_COUNTERS_NONZERO_PASS
    CHECK_COUNT_CONSISTENCY_PASS
    SOURCE_HASHES_PRESERVED_PASS

Tổng số phép kiểm tra T16 và T17 là 365.809.

T17 xác nhận sự tương đương trong phạm vi
các trường hợp mô phỏng đã thực hiện.
Đồ án chưa sử dụng chứng minh tương đương hình thức.

## 16. Quan sát dạng sóng GTKWave

```bash
bash demo/run_demo_waveform.sh
```

Dữ liệu tham chiếu:

    DATA_WIDTH = 8
    DEPTH = 16
    SEED = 1
    CLOCK = 50 MHz

Các thời điểm cần quan sát:

| Thời điểm | Trạng thái | Kết quả kỳ vọng |
|---|---|---|
| 450 ns | FIFO đầy | Chỉ đọc, overflow được kích hoạt |
| 470 ns | Trạng thái bình thường | Đọc và ghi đồng thời |
| 950 ns | FIFO rỗng | Chỉ ghi, underflow được kích hoạt |

Đối chiếu các tín hiệu:

- a_data và b_data.
- a_full và b_full.
- a_empty và b_empty.
- a_overflow và b_overflow.
- a_underflow và b_underflow.
- model_count.

Tại 450 ns, số phần tử giảm từ 16 xuống 15.

Tại 470 ns, số phần tử giữ nguyên ở 15.

Tại 950 ns, số phần tử tăng từ 0 lên 1.

Các mốc thời gian trên áp dụng cho VCD
tham chiếu T17 được lưu trong repository.

## 17. Quan sát layout GDSII

Mở kiến trúc A:

```bash
bash demo/run_demo_layout.sh A
```

Mở kiến trúc B:

```bash
bash demo/run_demo_layout.sh B
```

Mở đồng thời hai kiến trúc:

```bash
bash demo/run_demo_layout.sh AB
```

Có thể sử dụng lựa chọn 6 trên menu chính.

File GDSII kiến trúc A:

    results/physical_a/PHYS_A_50MHZ/final/gds/sync_fifo_count.gds

File GDSII kiến trúc B:

    results/physical_b/PHYS_B_50MHZ/final/gds/sync_fifo_pointer.gds

Quan sát:

- Top cell.
- Biên die và core.
- Vùng bố trí standard cell.
- Hệ thống đường nguồn.
- Các lớp kim loại.
- Các chân tín hiệu vào và ra.

Việc mở GDSII bằng KLayout phục vụ kiểm tra trực quan.
Kết luận DRC và LVS phải dựa trên báo cáo tương ứng.

## 18. Kiểm tra vật lý

```bash
bash demo/run_demo.sh --physical
```

Nguồn dữ liệu:

    results/physical_summary/physical_comparison.md

Kết quả tham chiếu:

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Magic DRC violations | 0 | 0 |
| LVS errors | 0 | 0 |
| Antenna violations | 0 | 0 |
| Clock fanout violations | 6 | 6 |

Cả hai kiến trúc còn 6 vi phạm giới hạn fanout
trên mạng clock.

Các vi phạm này được ghi nhận riêng trong
đánh giá chất lượng thiết kế và cần được
xem xét nếu tiếp tục tối ưu thiết kế vật lý.

## 19. Phân tích thời gian tĩnh

Nguồn dữ liệu:

    results/sta_summary/sta_comparison.md

Kết quả tham chiếu:

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Tần số mục tiêu | 50 MHz | 50 MHz |
| Chu kỳ | 20 ns | 20 ns |
| Setup | PASS | PASS |
| Hold | PASS | PASS |
| Fmax theo STA | 352,34 MHz | 331,60 MHz |

Cả hai kiến trúc đáp ứng yêu cầu thời gian
tại tần số mục tiêu 50 MHz trong điều kiện
phân tích được báo cáo.

Fmax là giá trị ước lượng dựa trên STA.

## 20. So sánh PPA

```bash
bash demo/run_demo.sh --ppa
```

Hoặc:

```bash
python3 demo/run_demo_ppa.py
```

Kết quả tham chiếu:

| Metric | FIFO A | FIFO B | Mức giảm của B |
|---|---:|---:|---:|
| Số cell sau tổng hợp | 600 | 573 | 4,50% |
| Diện tích cell (µm²) | 7130,5888 | 6904,1216 | 3,18% |
| Fmax (MHz) | 352,34 | 331,60 | 5,89% |
| Công suất tổng (mW) | 0,7157553 | 0,7122506 | 0,49% |

Công thức tính:

    Mức giảm (%) = (A - B) / A × 100

Diện tích cell là tổng diện tích các standard cell
sau tổng hợp và ánh xạ công nghệ.

Mức giảm 3,18% không đại diện cho mức giảm
diện tích toàn bộ die.

Mức giảm Fmax 5,89% thể hiện sự đánh đổi
về hiệu năng của kiến trúc B.

## 21. Điều kiện và nguồn số liệu PPA

### 21.1. Diện tích

Điều kiện:

- DATA_WIDTH = 8.
- DEPTH = 16.
- SKY130A.
- sky130_fd_sc_hd.
- Clock mục tiêu 50 MHz.
- Chiến lược tổng hợp AREA 0.

Nguồn:

    results/ppa_root_cause/cell_and_timing_comparison.md

### 21.2. Công suất

| Điều kiện | Giá trị |
|---|---|
| Process corner | TT |
| Điện áp | 1,80 V |
| Nhiệt độ | 25°C |
| Tần số | 50 MHz |
| Workload | Streaming |
| Số chu kỳ | 10.000 |
| Switching activity | Gate-level zero-delay VCD |
| Ký sinh | Nominal SPEF |

Nguồn:

    results/power_summary/A_power.txt
    results/power_summary/B_power.txt
    results/power_summary/power_comparison.md

Mức giảm công suất 0,49% áp dụng cho
điều kiện và workload đã khảo sát.

### 21.3. Hiệu năng

Nguồn:

    results/sta_summary/sta_comparison.md

### 21.4. Báo cáo tổng hợp

    results/ppa_summary/ppa_comparison.md

## 22. Tái lập quy trình RTL đến GDSII

### 22.1. Kiểm tra môi trường

```bash
docker --version
docker images
ls -la ~/.ciel/
ls -la ~/OpenLane/
git -C ~/OpenLane rev-parse HEAD
readlink -f ~/.ciel/sky130A
```

Môi trường tham chiếu trên máy phát triển:

- OpenLane sử dụng Docker.
- PDK sky130A.
- Thư viện sky130_fd_sc_hd.

Docker image đã cài trên máy phát triển:

    ghcr.io/the-openroad-project/openlane:ff5509f65b17bfa4068d5336495ab1718987ff69

Phiên bản PDK đã cài:

    0fe599b2afb6708d281543108caf8310912f54af

Cần đối chiếu phiên bản công cụ với log
của lần triển khai gốc trước khi so sánh kết quả.

### 22.2. Cấu hình thiết kế vật lý

Kiến trúc A:

    openlane/sync_fifo_count_phys/config.json

Kiến trúc B:

    openlane/sync_fifo_pointer_phys/config.json

Kiểm tra cấu hình:

```bash
cat openlane/sync_fifo_count_phys/config.json
cat openlane/sync_fifo_pointer_phys/config.json
```

### 22.3. Thực hiện trong container OpenLane

Các lệnh dưới đây yêu cầu repository được
mount vào container và PDK được cấu hình đúng.

Từ thư mục gốc repository bên trong container,
chạy kiến trúc A:

```bash
/openlane/flow.tcl \
-design "$PWD/openlane/sync_fifo_count_phys" \
-tag "PHYS_A_REPRO_$(date +%Y%m%d_%H%M%S)"
```

Chạy kiến trúc B:

```bash
/openlane/flow.tcl \
-design "$PWD/openlane/sync_fifo_pointer_phys" \
-tag "PHYS_B_REPRO_$(date +%Y%m%d_%H%M%S)"
```

Sử dụng tag mới cho mỗi lượt chạy để bảo vệ
kết quả triển khai trước đó.

### 22.4. Kiểm tra đầu ra

```bash
find openlane/sync_fifo_count_phys/runs \
-type f -name "*.gds"
```

```bash
find openlane/sync_fifo_pointer_phys/runs \
-type f -name "*.gds"
```

Đối chiếu các báo cáo của đúng thư mục run mới:

- Synthesis.
- Floorplan.
- Placement.
- Clock tree synthesis.
- Routing.
- Setup và hold.
- DRC.
- LVS.
- Antenna.
- GDSII.

Việc phân tích lại công suất streaming
cần thực hiện riêng với netlist, VCD và SPEF
tương ứng với lần triển khai mới.

## 23. Kiểm tra tự động và lưu nhật ký

Kiểm tra nhanh:

```bash
bash demo/run_demo.sh --quick
```

Kết quả kỳ vọng:

    AUTOMATIC_CHECKS_PASS

Kiểm tra mở rộng:

```bash
bash demo/run_demo.sh --full
```

Kết quả kỳ vọng:

    EXTENDED_CHECKS_PASS

Nhật ký và kết quả kiểm chứng mở rộng
được lưu bên ngoài repository:

    ~/fifo-demo-logs/

Xem danh sách các lần chạy:

```bash
ls -lt ~/fifo-demo-logs/
```

Xem kết quả gần nhất:

```bash
LATEST=$(ls -td ~/fifo-demo-logs/*/ | head -n 1)
grep -E "PASS|FAIL|ERROR|reduction" "$LATEST/demo.log"
```

Kết quả PASS của chương trình tự động xác nhận
các bước được gọi đã thực thi thành công.

Việc xác nhận layout trực quan, kiểm tra toàn bộ
ràng buộc vật lý và tạo lại GDSII được thực hiện riêng.

## 24. Kịch bản bảo vệ và phương án dự phòng

### 24.1. Kịch bản demo đề xuất

| Thời gian | Nội dung | Menu |
|---|---|---|
| 30 giây | Giới thiệu đề tài | 10 |
| 45 giây | So sánh kiến trúc | 11 |
| 30 giây | Kiểm tra môi trường | 1 |
| 60 giây | Kiểm chứng chức năng | 2 |
| 60 giây | Quan sát dạng sóng | 3 |
| 60 giây | So sánh layout | 6 |
| 60 giây | So sánh PPA | 7 |
| 45 giây | DRC, LVS và STA | 14 |

Thời gian trên là thời lượng trình bày dự kiến.

T16 và T17 có thể thực hiện trước buổi bảo vệ
hoặc chạy trực tiếp khi hội đồng yêu cầu.

### 24.2. Chạy phương án dự phòng

```bash
bash demo/run_demo_backup.sh
```

Hoặc chọn menu 8.

### 24.3. Xử lý sự cố

| Sự cố | Phương án xử lý |
|---|---|
| GTKWave không mở | Kiểm tra GUI hoặc dùng ảnh dạng sóng |
| KLayout không mở | Kiểm tra GUI hoặc dùng ảnh layout |
| Thiếu Icarus Verilog | Cài đặt lại iverilog |
| T16/T17 thất bại | Đọc matrix.log của lần chạy |
| Thiếu báo cáo PPA | Kiểm tra dữ liệu trong results/ |
| Docker không hoạt động | Kiểm tra Docker daemon |
| Thiếu PDK | Kiểm tra đường dẫn SKY130A |
| Terminal mất lịch sử | Xem demo.log |
| Không có Internet | Sử dụng repository và công cụ đã chuẩn bị |

### 24.4. Ảnh dự phòng

- [Dạng sóng GTKWave](screenshots/01_gtkwave_fifo_ab.png)
- [Layout FIFO A](screenshots/02_klayout_fifo_a.png)
- [Layout FIFO B](screenshots/03_klayout_fifo_b.png)

Ảnh dự phòng phục vụ minh họa kết quả đã lưu.
Khi sử dụng cần thông báo rõ với người xem
rằng đây là minh chứng của lần chạy trước.

## 25. Tiêu chí đánh giá và tài liệu liên quan

### 25.1. Tiêu chí kiểm tra

- Môi trường demo được kiểm tra thành công.
- Kiểm chứng chức năng A và B đạt PASS.
- T16 đạt 16/16 lượt.
- T17 đạt 8/8 lượt.
- Không có lỗi chức năng trong các lượt kiểm chứng.
- GTKWave hiển thị đúng VCD tham chiếu.
- KLayout mở được GDSII của cả hai kiến trúc.
- Số liệu PPA khớp với báo cáo nguồn.
- Các vi phạm fanout được trình bày đầy đủ.
- Có nhật ký và phương án dự phòng.

### 25.2. Giới hạn

Kết quả công suất là giá trị ước lượng
theo workload và điều kiện phân tích đã lựa chọn.

Kết quả mô phỏng phụ thuộc vào cấu hình,
seed và phiên bản công cụ.

Việc tái tạo thiết kế vật lý có thể cho kết quả
khác khi thay đổi phiên bản công cụ, PDK,
cấu hình hoặc điều kiện thực thi.

Thiết kế còn vi phạm giới hạn fanout trên
mạng clock và chưa được xác nhận sẵn sàng chế tạo.

### 25.3. Tài liệu liên quan

- [Kịch bản bảo vệ](DEFENSE_RUNBOOK.md)
- [Hướng dẫn layout và PPA](DEMO3_LAYOUT_PPA.md)
- [Phương án dự phòng](FALLBACK.md)
- [Đặc tả thiết kế](../docs/specification.md)
- [Báo cáo PPA](../results/ppa_summary/ppa_comparison.md)
- [Báo cáo STA](../results/sta_summary/sta_comparison.md)
- [Báo cáo công suất](../results/power_summary/power_comparison.md)
- [Báo cáo vật lý](../results/physical_summary/physical_comparison.md)

## 26. Tái lập tự động toàn bộ RTL đến GDSII

Ngoài chương trình demo tương tác, đồ án cung cấp
chương trình tự động triển khai lại hai kiến trúc FIFO.

### 26.1. Chuẩn bị môi trường

Tham khảo [Môi trường EDA](../docs/EDA_ENVIRONMENT.md).

### 26.2. Chạy quy trình tự động

```bash
bash scripts/run_rtl2gds_ab.sh
```

Chương trình thực hiện các công đoạn:

- Kiểm chứng chức năng RTL.
- Kiểm chứng tham số T16.
- Kiểm chứng tương đương T17.
- Tổng hợp và thiết kế vật lý A/B.
- Xuất GDSII.
- Kiểm tra DRC, LVS và antenna.
- Phân tích STA sau đi dây.
- Mô phỏng mức cổng.
- Ước lượng công suất.
- So sánh PPA.
- Kiểm tra tính toàn vẹn dữ liệu.

### 26.3. Kết quả kỳ vọng

```text
FUNCTIONAL_EVIDENCE_PASS
REPRODUCTION_VALIDATION_PASS
FULL_RTL_TO_GDSII_REPRODUCTION_PASS
```

Thời gian chạy tham chiếu là 311 giây trên
môi trường thực nghiệm của đồ án.

### 26.4. Phân biệt hai chế độ thực thi

| Chức năng | Demo --full | RTL2GDS tự động |
|---|---|---|
| Kiểm chứng RTL | Có | Có |
| T16 và T17 | Có | Có |
| Tổng hợp mới | Không | Có |
| Placement và routing mới | Không | Có |
| Tạo GDSII mới | Không | Có |
| Phân tích STA mới | Không | Có |
| Phân tích công suất mới | Không | Có |
| Đọc báo cáo đã lưu | Có | Có |
| Đối chiếu PPA tự động với tham chiếu | Không đầy đủ | Có |

### 26.5. Tài liệu chi tiết

- [Hướng dẫn tái lập toàn bộ](../docs/RTL_TO_GDSII_REPRODUCTION.md)
- [Môi trường EDA](../docs/EDA_ENVIRONMENT.md)
- [Kết quả tái lập](../results/reproduction_summary/REPRODUCTION_RESULTS.md)
