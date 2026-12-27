# HƯỚNG DẪN SỬ DỤNG CHƯƠNG TRÌNH DEMO FIFO IP

> Các bảng tham chiếu và chương trình thực thi chính giữ nguyên định nghĩa chỉ tiêu: nhãn Fmax trong đầu ra cũ là Fmax thanh ghi – thanh ghi; công suất tham chiếu là chế độ đọc và ghi liên tục. Các thử nghiệm bổ sung được lưu riêng tại [tổng hợp kết quả cập nhật](../docs/KET_QUA_TONG_HOP.md).


## 1. Thông tin đề tài

**Tên đề tài:** Thiết kế và đánh giá IP số từ RTL đến GDSII bằng quy trình EDA mã nguồn mở.

- Mã đề tài: A4-T01.
- Sinh viên: Khổng Thị Dung.
- Mã sinh viên: 21012374.
- Giảng viên hướng dẫn: ThS. Đinh Văn Nam.
- Phiên bản chương trình demo: 2.0.
- Công nghệ: SKY130A.
- Thư viện standard cell: sky130_fd_sc_hd.

## 2. Mục đích tài liệu

Tài liệu hướng dẫn người sử dụng trên một máy tính độc lập thực hiện từng chức năng của chương trình demo đồ án.

Người sử dụng không cần tự viết RTL, testbench hoặc script thực thi. Toàn bộ chương trình cần thiết đã được cung cấp trong repository GitHub.

Sau khi hoàn thành hướng dẫn, người sử dụng có thể:

- Kiểm tra môi trường thực thi.
- Chạy mô phỏng chức năng FIFO A và FIFO B.
- Quan sát dạng sóng bằng GTKWave.
- Quan sát layout GDSII bằng KLayout.
- Kiểm chứng các cấu hình tham số T16.
- Kiểm chứng tương đương chức năng T17.
- Đọc kết quả DRC, LVS và STA.
- So sánh diện tích, hiệu năng và công suất.
- Sử dụng chương trình dự phòng.
- Xác định vị trí nhật ký và minh chứng.

## 3. Phân biệt chương trình demo và chương trình tái lập

Đồ án cung cấp hai cơ chế thực thi khác nhau.

### 3.1. Chương trình demo

Lệnh thực thi:

```bash
bash demo/run_demo.sh
```

Chương trình cung cấp menu tương tác, cho phép người sử dụng lựa chọn từng nội dung cần kiểm tra hoặc trình diễn.

### 3.2. Chương trình tái lập toàn bộ đồ án

Lệnh thực thi:

```bash
bash fifo.sh full
```

Chương trình thực hiện lại quy trình kiểm chứng, tổng hợp, thiết kế vật lý, tạo GDSII, STA, phân tích công suất và đối chiếu kết quả.

### 3.3. So sánh phạm vi thực hiện

| Nội dung | Demo mở rộng | Tái lập toàn bộ |
|---|---|---|
| Kiểm tra môi trường | Có | Có |
| Mô phỏng RTL mới | Có | Có |
| Kiểm chứng T16 | Có | Có |
| Kiểm chứng T17 | Có | Có |
| Tổng hợp logic mới | Không | Có |
| Floorplanning mới | Không | Có |
| Placement mới | Không | Có |
| CTS mới | Không | Có |
| Routing mới | Không | Có |
| Tạo GDSII mới | Không | Có |
| Kiểm tra DRC/LVS mới | Không | Có |
| Phân tích STA mới | Không | Có |
| Phân tích công suất mới | Không | Có |
| Đọc báo cáo tham chiếu | Có | Có |
| Đối chiếu tự động 22 chỉ tiêu | Không | Có |

Nếu mục tiêu là tái lập toàn bộ đồ án trên máy tính khác, cần thực hiện thêm hướng dẫn tại:

- [Hướng dẫn bắt đầu](../BAT_DAU.md).
- [Cài đặt môi trường EDA](../docs/EDA_ENVIRONMENT.md).
- [Hướng dẫn RTL đến GDSII](../docs/RTL_TO_GDSII_REPRODUCTION.md).

## 4. Đặc tả thiết kế

| Tham số | Giá trị |
|---|---|
| Loại FIFO | FIFO đồng bộ |
| DATA_WIDTH | 8 bit |
| DEPTH | 16 phần tử |
| Dung lượng lưu trữ | 128 bit |
| Tần số mục tiêu | 50 MHz |
| Chu kỳ clock | 20 ns |
| Cạnh kích hoạt | Cạnh lên |
| Reset | Đồng bộ, tích cực mức thấp |
| Đầu ra đọc | Registered output |
| Công nghệ | SKY130A |
| Thư viện | sky130_fd_sc_hd |
| Chiến lược tổng hợp | AREA 0 |

### 4.1. Kiến trúc A

Count-based FIFO.

Mã nguồn:

```text
rtl/sync_fifo_count.v
```

Kiến trúc sử dụng con trỏ ghi, con trỏ đọc và bộ đếm số phần tử hợp lệ.

### 4.2. Kiến trúc B

Extended-pointer FIFO.

Mã nguồn:

```text
rtl/sync_fifo_pointer.v
```

Kiến trúc sử dụng hai con trỏ mở rộng với bit pha để phân biệt trạng thái đầy và rỗng.

### 4.3. Giao diện tín hiệu

| Tín hiệu | Hướng | Chức năng |
|---|---|---|
| clk | Input | Xung clock |
| rst_n | Input | Reset |
| wr_en | Input | Yêu cầu ghi |
| rd_en | Input | Yêu cầu đọc |
| wr_data | Input | Dữ liệu ghi |
| rd_data | Output | Dữ liệu đọc |
| full | Output | FIFO đầy |
| empty | Output | FIFO rỗng |
| overflow | Output | Yêu cầu ghi khi đầy |
| underflow | Output | Yêu cầu đọc khi rỗng |

## 5. Chuẩn bị máy tính độc lập

### 5.1. Hệ điều hành

Sử dụng Ubuntu hoặc Ubuntu trên WSL2.

Nếu sử dụng WSL2, cần có môi trường đồ họa phù hợp để mở GTKWave và KLayout.

Hướng dẫn cài đặt chi tiết:

[EDA_ENVIRONMENT.md](../docs/EDA_ENVIRONMENT.md)

### 5.2. Cài đặt Git

Mở Terminal Ubuntu và thực hiện:

```bash
sudo apt update
sudo apt install -y git ca-certificates
```

Kiểm tra:

```bash
git --version
```

Kết quả kỳ vọng: Terminal hiển thị phiên bản Git đã cài đặt.

### 5.3. Tải đồ án

```bash
cd ~

git clone --branch feature/fifo-ip --single-branch \
https://github.com/Ktdu99/datn-a4-t01.git

cd ~/datn-a4-t01
```

Đối với phiên bản hồ sơ nộp A04, thay đối số `feature/fifo-ip` của lệnh clone bằng tên tag ghi trong báo cáo. Sau khi tải, đối chiếu `git rev-parse HEAD` với mã commit chính thức. Ở tag, Git có thể ở trạng thái detached HEAD (tên nhánh trống); đây là trạng thái bình thường. Nhánh phát triển không thay thế phiên bản hồ sơ đã cố định.

Nếu đã tải repository trước đó, không cần clone lại. Chuyển đến thư mục repository hiện có.

Kiểm tra:

```bash
pwd
git branch --show-current
git log -1 --oneline
git status --short
```

Kết quả kỳ vọng:

- Đang đứng tại thư mục gốc đồ án.
- Nhánh phát triển là feature/fifo-ip; khi dùng tag nộp hồ sơ, kiểm tra commit tương ứng.
- Terminal hiển thị mã commit hiện tại.
- Repository mới tải không có thay đổi ngoài dự kiến.

Ghi lại mã commit để xác định phiên bản thực nghiệm.

### 5.4. Cài đặt công cụ cơ bản

```bash
bash fifo.sh install
```

Script thực hiện:

```text
reproducibility/install_tools.sh
```

Kết quả kỳ vọng:

```text
BASIC_TOOLS_INSTALLATION_PASS
```

### 5.5. Cài đặt công cụ đồ họa

```bash
bash fifo.sh gui
```

Script thực hiện:

```text
reproducibility/install_gui.sh
```

Các công cụ cần thiết cho chương trình demo:

| Công cụ | Chức năng |
|---|---|
| Git | Quản lý phiên bản |
| Icarus Verilog | Biên dịch RTL và testbench |
| VVP | Thực thi mô phỏng |
| Python 3 | Kiểm chứng và xử lý số liệu |
| Yosys | Công cụ tổng hợp logic |
| GTKWave | Quan sát dạng sóng |
| KLayout | Quan sát layout |

Kiểm tra:

```bash
git --version
python3 --version
iverilog -V
vvp -V
yosys -V
gtkwave --version
klayout -v
```

Kiểm tra môi trường đồ họa:

```bash
echo "$DISPLAY"
echo "$WAYLAND_DISPLAY"
```

Nếu cả hai biến đều rỗng, chương trình demo có thể không mở được cửa sổ đồ họa.

Docker, OpenLane và PDK được yêu cầu khi thực hiện tái lập toàn bộ thiết kế vật lý, nhưng không bắt buộc đối với các chức năng đọc minh chứng đã lưu của chương trình demo.

## 6. Cấu trúc chương trình demo

```text
demo/
├── README.md
├── DEFENSE_RUNBOOK.md
├── DEMO3_LAYOUT_PPA.md
├── FALLBACK.md
├── check_environment.sh
├── run_demo.sh
├── run_demo_verification.sh
├── run_demo_waveform.sh
├── run_demo_layout.sh
├── run_demo_ppa.py
├── run_demo_backup.sh
├── fifo_t17_w8_d16.gtkw
└── screenshots/
```

| File | Chức năng |
|---|---|
| run_demo.sh | Chương trình điều phối menu |
| check_environment.sh | Kiểm tra công cụ và dữ liệu |
| run_demo_verification.sh | Mô phỏng mới FIFO A/B |
| run_demo_waveform.sh | Mở VCD tham chiếu |
| run_demo_layout.sh | Mở GDSII tham chiếu |
| run_demo_ppa.py | Đọc và tính toán số liệu PPA |
| run_demo_backup.sh | Trình diễn minh chứng dự phòng |
| fifo_t17_w8_d16.gtkw | Cấu hình hiển thị GTKWave |
| screenshots/ | Ảnh minh chứng đã lưu |

Người sử dụng chỉ cần chạy các file có sẵn, không cần tạo thêm chương trình.

## 7. Khởi động chương trình demo

Tại thư mục gốc repository:

```bash
bash demo/run_demo.sh
```

Terminal hiển thị thông tin đề tài, cấu hình FIFO và menu lựa chọn.

```text
GRADUATION PROJECT A4-T01
SYNCHRONOUS FIFO IP
RTL TO GDSII - OPEN SOURCE EDA
DEMONSTRATION V2.0

BASIC DEMONSTRATION

1. Check environment
2. Functional verification A/B [LIVE]
3. Waveform - GTKWave [SAVED]
4. Layout FIFO A [SAVED]
5. Layout FIFO B [SAVED]
6. Open both layouts A/B [SAVED]
7. PPA comparison [REPORT]
8. Backup demonstration
9. Automatic quick checks

EXTENDED DEMONSTRATION

10. Project information and specification
11. Architecture A/B comparison
12. T16 parameter verification [LIVE]
13. T17 equivalence verification [LIVE]
14. Physical verification and STA [REPORT]
15. Automatic extended checks

0. Exit

Select option [0-15]:
```

Nhập số tương ứng và nhấn ENTER.

Sau khi một chức năng hoàn thành, Terminal hiển thị:

```text
Press ENTER to return to menu...
```

Nhấn ENTER để quay lại menu chính.

### 7.1. Ý nghĩa các nhãn

| Nhãn | Ý nghĩa |
|---|---|
| LIVE | Thực hiện mô phỏng mới |
| SAVED | Mở dữ liệu đã lưu |
| REPORT | Đọc báo cáo đã tạo trước đó |

Các chức năng SAVED và REPORT không tạo lại kết quả thiết kế vật lý.

## 8. Chức năng 1 – Kiểm tra môi trường

### 8.1. Mục đích

Xác nhận máy tính có đủ công cụ và dữ liệu để sử dụng chương trình demo.

### 8.2. Thao tác

Tại menu chính, nhập:

```text
1
```

Nhấn ENTER.

Có thể chạy riêng phần kiểm tra cơ bản bằng lệnh:

```bash
bash demo/check_environment.sh
```

### 8.3. Chương trình thực hiện

Kiểm tra các công cụ:

```text
iverilog
vvp
gtkwave
klayout
yosys
python3
git
```

Kiểm tra sự tồn tại của:

- Mã nguồn RTL.
- Testbench.
- Script mô phỏng.
- VCD tham chiếu.
- GDSII của A và B.
- Báo cáo PPA, STA và vật lý.
- Ảnh dự phòng.

Chức năng 1 còn kiểm tra bổ sung các script demo và một số báo cáo nguồn.

### 8.4. Kết quả kỳ vọng

```text
[OK] iverilog
[OK] vvp
[OK] gtkwave
[OK] klayout
[OK] yosys
[OK] python3
[OK] git

ENVIRONMENT_CHECK_PASS
```

Khi chạy đầy đủ thông qua menu 1, kết quả cuối cùng kỳ vọng:

```text
[PASS] DEMO_ENVIRONMENT_PASS
Command completed.
```

### 8.5. Giải thích kết quả

ENVIRONMENT_CHECK_PASS xác nhận các công cụ được tìm thấy và các file bắt buộc không rỗng.

Thông báo này không chứng minh nội dung kỹ thuật của mọi báo cáo là chính xác.

Các kiểm tra Docker, OpenLane và PDK tại chức năng 1 chỉ mang tính thông tin. Muốn xác nhận môi trường tái lập đầy đủ, sử dụng:

```bash
bash fifo.sh check
```

### 8.6. Xử lý lỗi

Nếu xuất hiện:

```text
[MISSING]
ENVIRONMENT_CHECK_FAIL
```

Đọc tên công cụ hoặc file bị thiếu.

Cài lại công cụ thông qua script cài đặt tương ứng hoặc kiểm tra phiên bản repository đã tải.

Không tự tạo file RTL, VCD hoặc GDSII giả để vượt qua bước kiểm tra.

## 9. Chức năng 2 – Kiểm chứng chức năng FIFO A/B

### 9.1. Mục đích

Chạy mô phỏng mới từ RTL và testbench để kiểm tra tính đúng đắn của hai kiến trúc.

### 9.2. Thao tác

Tại menu chính, nhập:

```text
2
```

Hoặc chạy trực tiếp:

```bash
SEED=1 RANDOM_CYCLES=300 \
bash demo/run_demo_verification.sh
```

### 9.3. Các file được sử dụng

RTL:

```text
rtl/sync_fifo_count.v
rtl/sync_fifo_pointer.v
```

Testbench:

```text
tb/tb_sync_fifo_count.sv
tb/tb_sync_fifo_pointer.sv
```

Script:

```text
scripts/run_sim_a.sh
scripts/run_sim_b.sh
```

### 9.4. Chương trình đang thực hiện gì?

1. Kiểm tra SEED và RANDOM_CYCLES.
2. Kiểm tra Icarus Verilog và VVP.
3. Tạo thư mục mô phỏng độc lập.
4. Sao chép RTL, testbench và script có sẵn vào thư mục đó.
5. Biên dịch và mô phỏng FIFO A.
6. Biên dịch và mô phỏng FIFO B.
7. Kiểm tra nhật ký mô phỏng.
8. Liệt kê các file VCD được tạo.
9. In kết quả tổng hợp.

Người sử dụng không cần tự thực hiện các thao tác sao chép này.

### 9.5. Các trường hợp kiểm chứng

- Reset.
- Thứ tự dữ liệu FIFO.
- Ghi đến khi đầy.
- Đọc đến khi rỗng.
- Overflow.
- Underflow.
- Đọc và ghi đồng thời.
- Các trường hợp biên đầy và rỗng.
- Quay vòng con trỏ.
- Reset khi FIFO đang chứa dữ liệu.
- Kiểm thử ngẫu nhiên.

### 9.6. Kết quả kỳ vọng

```text
DEMO_A_PASS
DEMO_B_PASS
DEMO_LOG_VALIDATION_PASS

FIFO A : PASS
FIFO B : PASS
SEED   : 1
CYCLES : 300

FIFO_AB_DEMO_PASS
```

Kết quả tham chiếu với cấu hình mặc định:

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Random cycles | 300 | 300 |
| Tổng chu kỳ | 466 | 466 |
| Số phép kiểm tra | 1402 | 1402 |
| Số lỗi | 0 | 0 |

CYCLES = 300 là số chu kỳ ngẫu nhiên được yêu cầu, không phải tổng số chu kỳ của toàn bộ testbench.

### 9.7. Vị trí kết quả mới

Terminal hiển thị:

```text
OUTPUT_DIR=/tmp/fifo-demo-XXXXXXXX
```

Tên thư mục thực tế thay đổi sau mỗi lần chạy.

Bên trong thư mục có:

```text
sim/logs/
sim/waveforms/
build/sim/
```

Đọc đường dẫn OUTPUT_DIR từ Terminal.

Ví dụ, có thể xác định thư mục từ nhật ký phiên demo:

```bash
LATEST=$(ls -td "$HOME"/fifo-demo-logs/*/ | head -n 1)

grep '^OUTPUT_DIR=' "$LATEST/demo.log"
```

Khi đã chạy chức năng 2 thành công trong phiên đó:

```bash
RUN_DIR=$(sed -n 's/^OUTPUT_DIR=//p' \
"$LATEST/demo.log" | tail -n 1)

echo "$RUN_DIR"

ls -lh "$RUN_DIR/sim/logs/"
ls -lh "$RUN_DIR/sim/waveforms/"
```

Nhật ký A:

```bash
less "$RUN_DIR/sim/logs/sync_fifo_count_seed_1.log"
```

Nhật ký B:

```bash
less "$RUN_DIR/sim/logs/sync_fifo_pointer_seed_1.log"
```

Nhấn q để thoát less.

### 9.8. Giải thích kết quả

ALL TESTS PASSED và Errors bằng 0 xác nhận không phát hiện lỗi trong phạm vi kiểm chứng đã thực hiện.

Đây là kết quả mô phỏng mới, không phải việc đọc lại nhật ký cũ.

Các thư mục trong /tmp có thể bị hệ điều hành dọn dẹp. Nếu cần giữ minh chứng lâu dài, sao lưu kết quả sang vị trí lưu trữ phù hợp.

## 10. Chức năng 3 – Quan sát dạng sóng bằng GTKWave

### 10.1. Mục đích

Quan sát sự tương đương chức năng của FIFO A và FIFO B thông qua dạng sóng T17 tham chiếu.

### 10.2. Thao tác

Tại menu chính, nhập:

```text
3
```

Hoặc chạy riêng:

```bash
bash demo/run_demo_waveform.sh
```

### 10.3. File được mở

VCD:

```text
results/verification_t17/matrix_20261023_163641_700949/W8_D16/seed_1/t17.vcd
```

Cấu hình GTKWave:

```text
demo/fifo_t17_w8_d16.gtkw
```

### 10.4. Kết quả kỳ vọng trên Terminal

```text
FIFO A/B - WAVEFORM DEMONSTRATION

DATA_WIDTH = 8
DEPTH      = 16
CLOCK      = 50 MHz
PERIOD     = 20 ns
TEST       = T17
SEED       = 1

Opening GTKWave...
```

Khi chạy từ menu chính, Terminal hiển thị yêu cầu khởi động GUI và đường dẫn nhật ký GUI.

### 10.5. Cửa sổ được mở

Ứng dụng GTKWave xuất hiện.

Cửa sổ hiển thị các tín hiệu của hai kiến trúc và mô hình tham chiếu theo cấu hình GTKW đã lưu.

Nếu cần quan sát toàn bộ dạng sóng, sử dụng chức năng Zoom Fit.

Sử dụng chuột hoặc công cụ điều hướng thời gian để di chuyển đến các thời điểm cần khảo sát.

### 10.6. Các tín hiệu cần quan sát

| Tín hiệu | Ý nghĩa |
|---|---|
| clk | Xung clock |
| rst_n | Reset |
| wr_en | Yêu cầu ghi |
| rd_en | Yêu cầu đọc |
| a_data, b_data | Dữ liệu đọc A/B |
| a_full, b_full | Trạng thái đầy A/B |
| a_empty, b_empty | Trạng thái rỗng A/B |
| a_overflow, b_overflow | Trạng thái overflow |
| a_underflow, b_underflow | Trạng thái underflow |
| model_count | Số phần tử theo mô hình tham chiếu |

### 10.7. Tình huống 1 – FIFO đầy

Di chuyển đến thời điểm 450 ns.

Quan sát trạng thái trước cạnh clock và sự thay đổi sau cạnh clock.

Khi FIFO đang đầy và có đồng thời yêu cầu đọc, ghi:

- Thao tác đọc được chấp nhận.
- Thao tác ghi bị từ chối.
- Overflow được kích hoạt.
- Số phần tử giảm từ 16 xuống 15.

Đối chiếu kết quả của A và B.

### 10.8. Tình huống 2 – Đọc và ghi đồng thời

Di chuyển đến thời điểm 470 ns.

FIFO không ở trạng thái đầy hoặc rỗng.

Kết quả kỳ vọng:

- Đọc được chấp nhận.
- Ghi được chấp nhận.
- Số phần tử giữ nguyên ở 15.
- Hai kiến trúc có hành vi chức năng tương ứng.

### 10.9. Tình huống 3 – FIFO rỗng

Di chuyển đến thời điểm 950 ns.

Khi FIFO đang rỗng và có đồng thời yêu cầu đọc, ghi:

- Thao tác ghi được chấp nhận.
- Thao tác đọc bị từ chối.
- Underflow được kích hoạt.
- Số phần tử tăng từ 0 lên 1.

### 10.10. Phạm vi kết quả

Các mốc 450 ns, 470 ns và 950 ns áp dụng cho VCD tham chiếu T17 đã lưu.

Chức năng 3 không chạy lại T17 và không tự động mở VCD mới của chức năng 2 hoặc 13.

Nếu cần quan sát kết quả mới, sử dụng GTKWave để mở VCD trong thư mục kết quả vừa được tạo.

### 10.11. Xử lý lỗi

Nếu GTKWave không mở:

```bash
command -v gtkwave
echo "$DISPLAY"
echo "$WAYLAND_DISPLAY"
```

Kiểm tra file VCD:

```bash
ls -lh \
results/verification_t17/matrix_20261023_163641_700949/W8_D16/seed_1/t17.vcd
```

Nếu không thể sử dụng GUI, chọn chức năng 8, sau đó chọn 2 để xem ảnh dự phòng.

## 11. Chức năng 4 – Quan sát layout FIFO A

### 11.1. Mục đích

Quan sát thiết kế vật lý của kiến trúc Count-based FIFO.

### 11.2. Thao tác

Tại menu chính, nhập:

```text
4
```

Hoặc chạy:

```bash
bash demo/run_demo_layout.sh A
```

### 11.3. File được mở

```text
results/physical_a/PHYS_A_50MHZ/final/gds/sync_fifo_count.gds
```

Top cell:

```text
sync_fifo_count
```

### 11.4. Kết quả kỳ vọng

Script yêu cầu mở ứng dụng KLayout.

Khi chạy trực tiếp, Terminal hiển thị:

```text
Top cell: sync_fifo_count
GDSII: results/physical_a/PHYS_A_50MHZ/final/gds/sync_fifo_count.gds
Opening KLayout...
```

### 11.5. Thao tác trong KLayout

1. Kiểm tra tên top cell.
2. Sử dụng chức năng Zoom Fit để hiển thị toàn bộ layout.
3. Quan sát biên thiết kế.
4. Quan sát vùng bố trí standard cell.
5. Phóng to vùng cần khảo sát.
6. Quan sát các lớp kim loại và kết nối.
7. Bật hoặc tắt lớp hiển thị nếu cần.

KLayout có thể hiển thị tên lớp theo số layer/datatype nếu chưa nạp cấu hình công nghệ phù hợp.

### 11.6. Giải thích kết quả

GDSII là dữ liệu hình học của thiết kế vật lý.

Việc mở thành công GDSII không đồng nghĩa với việc chạy lại DRC hoặc LVS.

Chức năng này mở GDSII tham chiếu trong repository.

## 12. Chức năng 5 – Quan sát layout FIFO B

### 12.1. Mục đích

Quan sát thiết kế vật lý của kiến trúc Extended-pointer FIFO.

### 12.2. Thao tác

Tại menu chính, nhập:

```text
5
```

Hoặc chạy:

```bash
bash demo/run_demo_layout.sh B
```

### 12.3. File được mở

```text
results/physical_b/PHYS_B_50MHZ/final/gds/sync_fifo_pointer.gds
```

Top cell:

```text
sync_fifo_pointer
```

### 12.4. Kết quả kỳ vọng

KLayout mở layout của FIFO B.

Thực hiện các thao tác quan sát tương tự FIFO A.

Kiểm tra tên top cell để tránh nhầm lẫn giữa hai kiến trúc.

## 13. Chức năng 6 – Mở đồng thời layout A và B

### 13.1. Mục đích

Quan sát và đối chiếu trực quan hai thiết kế vật lý.

### 13.2. Thao tác

Tại menu chính, nhập:

```text
6
```

Hoặc chạy:

```bash
bash demo/run_demo_layout.sh AB
```

### 13.3. Chương trình thực hiện

Chương trình yêu cầu khởi động hai tiến trình KLayout, tương ứng với hai file GDSII tham chiếu.

### 13.4. Kết quả kỳ vọng

Khi chạy từ menu chính:

```text
GUI launch requested: A
GUI launch requested: B
```

Kiểm tra thực tế hai cửa sổ KLayout.

Thông báo trên chỉ xác nhận yêu cầu khởi động GUI đã được thực hiện, không thay thế việc kiểm tra cửa sổ thực tế.

### 13.5. Nội dung so sánh

- Top cell.
- Hình dạng vùng thiết kế.
- Bố trí standard cell.
- Hệ thống đường nguồn.
- Mạng kết nối tín hiệu.
- Các lớp kim loại.

Không sử dụng kích thước hình ảnh trên màn hình để kết luận mức giảm diện tích 3,18%.

Mức giảm này được xác định từ diện tích standard cell sau tổng hợp và ánh xạ công nghệ.

### 13.6. Quan sát layout mới sau tái lập

Nếu đã hoàn thành quy trình:

```bash
bash fifo.sh full
```

Sử dụng:

```bash
bash fifo.sh view
```

để mở GDSII của lần tái lập mới nhất.

Phân biệt:

- Menu 6: mở layout tham chiếu trong repository.
- fifo.sh view: mở layout trong thư mục kết quả tái lập mới nhất.

## 14. Chức năng 7 – So sánh PPA

### 14.1. Mục đích

Đọc các báo cáo nguồn và tính toán mức chênh lệch giữa FIFO A và FIFO B.

PPA gồm:

- Power: công suất.
- Performance: hiệu năng.
- Area: diện tích.

### 14.2. Thao tác

Tại menu chính, nhập:

```text
7
```

Hoặc chạy:

```bash
bash demo/run_demo.sh --ppa
```

Có thể gọi trực tiếp chương trình Python:

```bash
python3 demo/run_demo_ppa.py
```

### 14.3. Nguồn số liệu

Diện tích:

```text
results/ppa_root_cause/cell_and_timing_comparison.md
```

Số lượng cell và chỉ tiêu vật lý:

```text
results/physical_a/PHYS_A_50MHZ/key_metrics.txt
results/physical_b/PHYS_B_50MHZ/key_metrics.txt
```

Hiệu năng:

```text
results/sta_summary/sta_comparison.md
```

Công suất:

```text
results/power_summary/A_power.txt
results/power_summary/B_power.txt
```

### 14.4. Chương trình đang thực hiện gì?

1. Đọc diện tích cell của A và B.
2. Đọc công suất tổng của A và B.
3. Chuyển đơn vị công suất từ W sang mW.
4. Đọc Fmax thanh ghi – thanh ghi từ báo cáo STA.
5. Đọc số lượng cell và các chỉ tiêu vật lý.
6. Tính mức giảm của B so với A.
7. Hiển thị bảng kết quả.
8. Hiển thị điều kiện phân tích công suất.
9. In nhận xét và thông báo hoàn thành.

### 14.5. Kết quả kỳ vọng

| Chỉ tiêu | FIFO A | FIFO B | Mức giảm của B |
|---|---:|---:|---:|
| Synthesis cells | 600 | 573 | 4,50% |
| Mapped area (µm²) | 7130,5888 | 6904,1216 | 3,18% |
| Fmax thanh ghi – thanh ghi (MHz) | 352,34 | 331,60 | 5,89% |
| Total power (mW) | 0,7157553 | 0,7122506 | 0,49% |

Thông báo kỳ vọng:

```text
Mapped area reduction: 3.18%
Estimated power reduction: 0.49%
Fmax reduction: 5.89%

PPA_REPORT_GENERATED
```

### 14.6. Công thức tính

```text
Reduction (%) = (A - B) / A × 100
```

Giá trị dương nghĩa là chỉ tiêu của FIFO B nhỏ hơn FIFO A.

### 14.7. Ý nghĩa kết quả

FIFO B có:

- Số cell sau tổng hợp thấp hơn 4,50%.
- Diện tích standard cell sau ánh xạ thấp hơn 3,18%.
- Công suất ước lượng thấp hơn 0,49% trong chế độ đọc và ghi liên tục.
- Fmax thanh ghi – thanh ghi thấp hơn 5,89% ở cấu hình tham chiếu.

Kiến trúc B có lợi thế diện tích cell; chưa xác lập ưu thế chung về công suất và giới hạn tần số khi xét biến thiên triển khai và I/O.

Cả hai kiến trúc vẫn đáp ứng tần số mục tiêu 50 MHz theo kết quả STA tham chiếu.

### 14.8. Điều kiện phân tích

| Điều kiện | Giá trị |
|---|---|
| DATA_WIDTH | 8 bit |
| DEPTH | 16 |
| Clock | 50 MHz |
| PDK | SKY130A |
| Library | sky130_fd_sc_hd |
| Synthesis strategy | AREA 0 |
| Power corner | TT |
| Điện áp | 1,80 V |
| Nhiệt độ | 25°C |
| Workload | Streaming |
| Số chu kỳ streaming | 10.000 |
| Switching activity | Gate-level zero-delay VCD |
| Ký sinh | Nominal SPEF |

Mức giảm công suất chỉ áp dụng cho điều kiện và workload đã khảo sát.

### 14.9. Giới hạn

PPA_REPORT_GENERATED xác nhận chương trình đọc và xử lý báo cáo thành công.

Chức năng này không thực hiện tổng hợp mới, STA mới hoặc phân tích công suất mới.

Muốn đối chiếu kết quả mới, sử dụng quy trình tái lập toàn bộ.

## 15. Chức năng 8 – Chương trình demo dự phòng

### 15.1. Mục đích

Sử dụng minh chứng đã lưu khi không thể chạy mô phỏng hoặc mở ứng dụng đồ họa.

### 15.2. Thao tác

Tại menu chính, nhập:

```text
8
```

Hoặc chạy:

```bash
bash demo/run_demo_backup.sh
```

### 15.3. Menu dự phòng

```text
1. Verification log - T17
2. Waveform screenshot - GTKWave
3. FIFO A layout - Count based
4. FIFO B layout - Extended pointer
5. PPA comparison
6. Physical verification - DRC/LVS
7. Open all screenshots
0. Return to main menu
```

### 15.4. Lựa chọn 1 – Nhật ký T17

Đọc file:

```text
results/verification_t17/matrix_20261023_163641_700949/W8_D16/seed_1/simulation.txt
```

Chương trình kiểm tra:

```text
T17_EQUIVALENCE_PASS
T17_ERRORS=0
```

Kết quả kỳ vọng:

```text
[OK] Saved T17 verification passed.
```

Đây là nhật ký tham chiếu của một cấu hình T17, không phải toàn bộ ma trận T17 mới.

### 15.5. Lựa chọn 2 – Ảnh dạng sóng

Mở ảnh:

```text
demo/screenshots/01_gtkwave_fifo_ab.png
```

Quan sát các trường hợp đầy, rỗng và đọc ghi đồng thời.

### 15.6. Lựa chọn 3 – Ảnh layout A

Mở ảnh:

```text
demo/screenshots/02_klayout_fifo_a.png
```

### 15.7. Lựa chọn 4 – Ảnh layout B

Mở ảnh:

```text
demo/screenshots/03_klayout_fifo_b.png
```

### 15.8. Lựa chọn 5 – Báo cáo PPA

Đọc file:

```text
results/ppa_summary/ppa_comparison.md
```

### 15.9. Lựa chọn 6 – Báo cáo vật lý

Đọc file:

```text
results/physical_summary/physical_comparison.md
```

Chương trình nhắc lại rằng mỗi kiến trúc còn 6 vi phạm giới hạn fanout trên mạng clock.

### 15.10. Lựa chọn 7 – Mở toàn bộ ảnh

Chương trình yêu cầu mở ba ảnh minh chứng.

Trên WSL, script ưu tiên sử dụng explorer.exe kết hợp với wslpath nếu có.

Trên Ubuntu, script sử dụng xdg-open nếu có.

Cần kiểm tra các cửa sổ ảnh thực tế.

### 15.11. Lựa chọn 0 – Quay lại

Nhập 0 để thoát chương trình dự phòng.

Nếu được gọi từ menu chính, nhấn ENTER khi được yêu cầu để quay lại menu chính.

### 15.12. Nguyên tắc sử dụng

Chế độ dự phòng không chạy mô phỏng mới.

Khi trình diễn cần thông báo rõ đây là minh chứng đã được tạo và lưu từ lần thực nghiệm trước.

## 16. Chức năng 9 – Kiểm tra tự động nhanh

### 16.1. Mục đích

Kiểm tra nhanh khả năng hoạt động của các chức năng cơ bản.

### 16.2. Thao tác

Tại menu chính, nhập:

```text
9
```

Hoặc chạy:

```bash
bash demo/run_demo.sh --quick
```

### 16.3. Trình tự thực hiện

| Bước | Nội dung |
|---|---|
| 1 | Kiểm tra môi trường |
| 2 | Mô phỏng mới FIFO A/B |
| 3 | Đọc và tính toán PPA từ báo cáo đã lưu |

### 16.4. Kết quả kỳ vọng

```text
DEMO_ENVIRONMENT_PASS
FIFO_AB_DEMO_PASS
PPA_REPORT_GENERATED
AUTOMATIC_CHECKS_PASS
```

### 16.5. Phạm vi

Chức năng 9 không chạy T16, T17, không mở cửa sổ GTKWave hoặc KLayout và không tạo GDSII mới.

Nếu một bước thất bại, chương trình dừng chuỗi kiểm tra tự động và thông báo lỗi.

## 17. Chức năng 10 – Giới thiệu và đặc tả

### 17.1. Thao tác

Tại menu chính, nhập:

```text
10
```

### 17.2. Kết quả kỳ vọng

Terminal hiển thị:

```text
PROJECT INFORMATION
OBJECTIVES
DESIGN SPECIFICATION
INTERFACE
OPERATION RULES
RTL TO GDSII FLOW
```

### 17.3. Nội dung cần đọc

- Mục tiêu thiết kế hai kiến trúc FIFO.
- Cấu hình 8 bit, sâu 16 phần tử.
- Clock 50 MHz.
- Reset đồng bộ, tích cực mức thấp.
- Giao diện tín hiệu.
- Quy tắc đọc và ghi.
- Các trường hợp biên.
- Quy trình triển khai RTL đến GDSII.

Chức năng này hiển thị thông tin thiết kế, không chạy công cụ EDA.

## 18. Chức năng 11 – So sánh kiến trúc A/B

### 18.1. Thao tác

Tại menu chính, nhập:

```text
11
```

### 18.2. Kết quả kỳ vọng

```text
ARCHITECTURE A/B COMPARISON

ARCHITECTURE A - COUNT-BASED FIFO

ARCHITECTURE B - EXTENDED-POINTER FIFO
```

### 18.3. Bảng so sánh

| Thành phần | FIFO A | FIFO B |
|---|---:|---:|
| Storage bits | 128 | 128 |
| Write pointer bits | 4 | 5 |
| Read pointer bits | 4 | 5 |
| Occupancy counter bits | 5 | 0 |
| Tổng bit con trỏ và bộ đếm | 13 | 10 |

Bảng trên chỉ xét các bit con trỏ và bộ đếm được nêu, không phải tổng số bit trạng thái của toàn bộ thiết kế.

### 18.4. Ý nghĩa

Kiến trúc B không sử dụng bộ đếm occupancy riêng mà sử dụng bit pha của con trỏ mở rộng.

Hai kiến trúc có cùng giao diện và quy tắc hoạt động.

Sử dụng chức năng 7 để xem ảnh hưởng của sự thay đổi kiến trúc đối với PPA.

## 19. Chức năng 12 – Kiểm chứng tham số T16

### 19.1. Mục đích

Kiểm tra khả năng hoạt động của hai kiến trúc khi thay đổi độ rộng dữ liệu và độ sâu FIFO.

### 19.2. Thao tác

Tại menu chính, nhập:

```text
12
```

Hoặc chạy:

```bash
bash demo/run_demo.sh --t16
```

### 19.3. Script được sử dụng

```text
scripts/run_t16_parameter_matrix.py
```

### 19.4. Cấu hình kiểm chứng

| DATA_WIDTH | DEPTH |
|---:|---:|
| 8 | 8 |
| 8 | 16 |
| 8 | 32 |
| 16 | 16 |

Mỗi cấu hình sử dụng hai seed:

```text
1
20260924
```

Số chu kỳ ngẫu nhiên mỗi lượt:

```text
2000
```

Tổng số lượt:

```text
2 kiến trúc × 4 cấu hình × 2 seed = 16
```

### 19.5. Chương trình thực hiện

- Tạo thư mục làm việc riêng trong phiên demo.
- Sao chép RTL, testbench và script có sẵn.
- Ghi mã SHA256 của các file nguồn được sử dụng.
- Thực hiện ma trận kiểm chứng.
- Kiểm tra thông báo PASS.
- Đối chiếu lại mã SHA256.
- In đường dẫn minh chứng.

### 19.6. Kết quả kỳ vọng

| Chỉ tiêu | Giá trị tham chiếu |
|---|---:|
| Số lượt PASS | 16/16 |
| Tổng chu kỳ | 34.920 |
| Tổng số phép kiểm tra | 104.824 |
| Số lỗi | 0 |

Thông báo:

```text
T16_PARAMETER_MATRIX_PASS
SOURCE_HASHES_PRESERVED_PASS
```

### 19.7. Vị trí kết quả

Terminal hiển thị:

```text
Working directory: ...
Generated evidence: .../results/
```

Kết quả được lưu trong thư mục dạng:

```text
~/fifo-demo-logs/<session>/T16_XXXXXX/
```

Bên trong có:

```text
matrix.log
source_hashes.txt
results/
```

### 19.8. Kiểm tra nhật ký

Sau khi chạy T16 trong phiên demo gần nhất:

```bash
LATEST=$(ls -td "$HOME"/fifo-demo-logs/*/ | head -n 1)

find "$LATEST" -type f -name matrix.log
```

Tìm các thông báo PASS:

```bash
find "$LATEST" -path '*/T16_*/matrix.log' \
-exec grep -H 'PASS' {} \;
```

### 19.9. Giải thích

T16 xác nhận hai kiến trúc hoạt động đúng trong phạm vi bốn cấu hình và hai seed đã kiểm tra.

Không suy rộng kết quả thành bảo đảm đúng với mọi giá trị tham số chưa được kiểm chứng.

## 20. Chức năng 13 – Kiểm chứng tương đương T17

### 20.1. Mục đích

Kiểm tra sự tương đương chức năng giữa FIFO A và FIFO B.

### 20.2. Thao tác

Tại menu chính, nhập:

```text
13
```

Hoặc chạy:

```bash
bash demo/run_demo.sh --t17
```

### 20.3. File được sử dụng

```text
scripts/run_t17_equivalence_matrix.py
tb/tb_fifo_equivalence.sv
rtl/sync_fifo_count.v
rtl/sync_fifo_pointer.v
```

### 20.4. Nguyên lý kiểm chứng

Hai kiến trúc nhận cùng kích thích đầu vào.

Testbench đối chiếu hành vi của hai kiến trúc với mô hình tham chiếu.

Các cấu hình được thực hiện với hai seed và 2000 chu kỳ ngẫu nhiên mỗi lượt.

### 20.5. Kết quả kỳ vọng

| Chỉ tiêu | Giá trị tham chiếu |
|---|---:|
| Số lượt PASS | 8/8 |
| Tổng chu kỳ | 17.383 |
| Tổng số phép kiểm tra | 260.985 |
| Số lỗi | 0 |

Thông báo:

```text
T17_EQUIVALENCE_MATRIX_PASS
ALL_COVERAGE_COUNTERS_NONZERO_PASS
CHECK_COUNT_CONSISTENCY_PASS
SOURCE_HASHES_PRESERVED_PASS
```

### 20.6. Vị trí kết quả

```text
~/fifo-demo-logs/<session>/T17_XXXXXX/
```

Đường dẫn thực tế được in trên Terminal.

Kiểm tra:

```bash
LATEST=$(ls -td "$HOME"/fifo-demo-logs/*/ | head -n 1)

find "$LATEST" -path '*/T17_*/matrix.log'
```

Tìm các file dạng sóng mới:

```bash
find "$LATEST" -path '*/T17_*/*' -name '*.vcd'
```

### 20.7. Tổng hợp T16 và T17

| Chỉ tiêu | T16 | T17 | Tổng |
|---|---:|---:|---:|
| Số lượt kiểm chứng | 16 | 8 | 24 |
| Số phép kiểm tra | 104.824 | 260.985 | 365.809 |
| Số lỗi | 0 | 0 | 0 |

### 20.8. Giới hạn

T17 là kiểm chứng tương đương dựa trên mô phỏng.

Kết quả không thay thế chứng minh tương đương hình thức.

## 21. Chức năng 14 – Báo cáo vật lý và STA

### 21.1. Mục đích

Đọc kết quả kiểm tra vật lý và phân tích thời gian đã lưu.

### 21.2. Thao tác

Tại menu chính, nhập:

```text
14
```

Hoặc chạy:

```bash
bash demo/run_demo.sh --physical
```

### 21.3. Báo cáo được mở

```text
results/physical_summary/physical_comparison.md
results/sta_summary/sta_comparison.md
```

### 21.4. Kết quả vật lý tham chiếu

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Magic DRC violations | 0 | 0 |
| LVS errors | 0 | 0 |
| Antenna violations | 0 | 0 |
| Clock fanout violations | 6 | 6 |

### 21.5. Ý nghĩa các chỉ tiêu

DRC kiểm tra quy tắc hình học của thiết kế.

LVS kiểm tra sự phù hợp giữa kết nối layout và netlist tham chiếu.

Antenna kiểm tra các vi phạm liên quan đến hiệu ứng antenna trong quá trình chế tạo.

Clock fanout kiểm tra giới hạn tải theo số kết nối trên mạng clock.

### 21.6. Kết quả STA tham chiếu

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Tần số mục tiêu | 50 MHz | 50 MHz |
| Chu kỳ clock | 20 ns | 20 ns |
| Setup WNS (ns) | 13,380897 | 13,414628 |
| Hold WNS (ns) | 0,340383 | 0,301747 |
| Setup TNS (ns) | 0 | 0 |
| Hold TNS (ns) | 0 | 0 |
| Fmax thanh ghi – thanh ghi (MHz) | 352,34 | 331,60 |

### 21.7. Giải thích kết quả

Setup và hold đạt yêu cầu tại tần số mục tiêu 50 MHz trong điều kiện phân tích được báo cáo.

Fmax trong bảng tham chiếu là giới hạn thanh ghi – thanh ghi được phân tích bằng STA, không phải tần số đo trên chip thực tế.

Cả hai thiết kế còn 6 vi phạm giới hạn fanout trên mạng clock.

Không được kết luận thiết kế hoàn toàn sạch mọi vi phạm vật lý hoặc đã sẵn sàng chế tạo.

### 21.8. Phạm vi thực hiện

Terminal hiển thị:

```text
These are previously generated reports.
DRC, LVS and STA are not rerun here.
```

Chức năng 14 chỉ đọc báo cáo tham chiếu.

## 22. Chức năng 15 – Kiểm tra tự động mở rộng

### 22.1. Mục đích

Thực hiện toàn bộ các chức năng kiểm chứng tự động của chương trình demo mà không cần chọn từng mục.

### 22.2. Thao tác

Tại menu chính, nhập:

```text
15
```

Hoặc chạy:

```bash
bash demo/run_demo.sh --full
```

### 22.3. Trình tự thực hiện

| Bước | Chức năng | Loại kết quả |
|---|---|---|
| 1 | Kiểm tra môi trường | Kiểm tra trực tiếp |
| 2 | Kiểm chứng chức năng A/B | Mô phỏng mới |
| 3 | Kiểm chứng T16 | Mô phỏng mới |
| 4 | Kiểm chứng T17 | Mô phỏng mới |
| 5 | So sánh PPA | Báo cáo đã lưu |
| 6 | Báo cáo vật lý và STA | Báo cáo đã lưu |

### 22.4. Kết quả kỳ vọng

```text
DEMO_ENVIRONMENT_PASS
FIFO_AB_DEMO_PASS
T16_PARAMETER_MATRIX_PASS
T17_EQUIVALENCE_MATRIX_PASS
PPA_REPORT_GENERATED
EXTENDED_CHECKS_PASS
```

Cuối chương trình:

```text
Live functional verification completed.
T16 and T17 matrices completed.
Stored PPA and physical reports displayed.
No new GDSII generation was performed.
```

### 22.5. Phạm vi

Chức năng 15 không tự động mở GTKWave, KLayout hoặc chương trình dự phòng.

Không tạo GDSII mới.

Không chạy lại DRC, LVS, STA hoặc phân tích công suất.

Không nhầm lẫn:

```bash
bash demo/run_demo.sh --full
```

với:

```bash
bash fifo.sh full
```

Lệnh thứ hai mới thực hiện tái lập toàn bộ quy trình RTL đến GDSII.

## 23. Chức năng 0 – Thoát chương trình

Tại menu chính, nhập:

```text
0
```

Nhấn ENTER.

Kết quả kỳ vọng:

```text
Demo finished.
Saved log: /home/.../fifo-demo-logs/.../demo.log
```

Terminal trở về dấu nhắc lệnh Ubuntu.

Nếu cửa sổ GTKWave hoặc KLayout vẫn mở, đóng các cửa sổ đó riêng khi không còn sử dụng.

## 24. Chạy demo không sử dụng menu

Người sử dụng có thể thực hiện trực tiếp các chức năng sau:

| Lệnh | Chức năng |
|---|---|
| bash demo/run_demo.sh --quick | Kiểm tra nhanh |
| bash demo/run_demo.sh --full | Kiểm tra mở rộng |
| bash demo/run_demo.sh --t16 | Kiểm chứng T16 |
| bash demo/run_demo.sh --t17 | Kiểm chứng T17 |
| bash demo/run_demo.sh --ppa | So sánh PPA |
| bash demo/run_demo.sh --physical | Đọc báo cáo vật lý và STA |

Sau khi chạy một lệnh không tương tác, có thể kiểm tra mã thoát ngay lập tức:

```bash
echo $?
```

Giá trị 0 nghĩa là lệnh báo hoàn thành thành công.

Giá trị khác 0 nghĩa là lệnh báo lỗi.

Đối với menu tương tác, cần đọc kết quả từng chức năng vì việc thoát menu với mã 0 không chứng minh mọi chức năng trước đó đều đạt PASS.

## 25. Kiểm tra và lưu nhật ký

### 25.1. Vị trí nhật ký

Chương trình chính tự động tạo thư mục:

```text
~/fifo-demo-logs/
```

Mỗi lần khởi động chương trình tạo một phiên riêng.

Cấu trúc có thể gồm:

```text
fifo-demo-logs/
└── <session>/
    ├── demo.log
    ├── waveform_XXXXXX.log
    ├── A_XXXXXX.log
    ├── B_XXXXXX.log
    ├── T16_XXXXXX/
    └── T17_XXXXXX/
```

Các file và thư mục phụ thuộc vào chức năng đã được chạy.

### 25.2. Xem danh sách phiên

```bash
ls -lt "$HOME/fifo-demo-logs/"
```

### 25.3. Xác định phiên mới nhất

```bash
LATEST=$(ls -td "$HOME"/fifo-demo-logs/*/ | head -n 1)

echo "$LATEST"
ls -lh "$LATEST"
```

### 25.4. Đọc toàn bộ nhật ký

```bash
less "$LATEST/demo.log"
```

Nhấn q để thoát.

### 25.5. Tìm kết quả kiểm chứng

```bash
grep -nE 'PASS|FAIL|ERROR|WARNING|reduction' \
"$LATEST/demo.log"
```

### 25.6. Tìm nhật ký đồ họa

```bash
find "$LATEST" -maxdepth 1 -type f -name '*.log'
```

Đọc file nhật ký tương ứng nếu GTKWave hoặc KLayout không mở.

### 25.7. Lưu minh chứng

Sau khi thực hiện các chức năng cần thiết, có thể sao lưu thư mục phiên demo:

```bash
tar -czf "$HOME/fifo-demo-evidence-$(date +%Y%m%d-%H%M%S).tar.gz" \
-C "$(dirname "$LATEST")" "$(basename "$LATEST")"
```

Lưu ý: file nén này chỉ chứa dữ liệu bên trong phiên demo. Các kết quả mô phỏng chức năng nằm trong /tmp cần được lưu riêng nếu muốn giữ đầy đủ VCD và nhật ký của chức năng 2.

## 26. Hướng dẫn thực hành theo trình tự

Người mới nên thực hiện theo thứ tự dưới đây.

| Thứ tự | Menu | Nội dung cần đạt |
|---:|---:|---|
| 1 | 10 | Hiểu đặc tả thiết kế |
| 2 | 11 | Hiểu sự khác nhau giữa A và B |
| 3 | 1 | Xác nhận môi trường demo |
| 4 | 2 | Mô phỏng chức năng mới |
| 5 | 3 | Hiểu dạng sóng và trường hợp biên |
| 6 | 12 | Kiểm chứng tham số |
| 7 | 13 | Kiểm chứng tương đương |
| 8 | 4 | Quan sát layout A |
| 9 | 5 | Quan sát layout B |
| 10 | 6 | Đối chiếu trực quan layout |
| 11 | 14 | Đọc báo cáo vật lý và STA |
| 12 | 7 | Phân tích kết quả PPA |
| 13 | 8 | Kiểm tra phương án dự phòng |
| 14 | 0 | Kết thúc và lưu nhật ký |

Có thể sử dụng menu 9 hoặc 15 để kiểm tra tự động thay cho việc lặp lại các chức năng kiểm chứng tương ứng.

## 27. Kịch bản trình diễn bảo vệ

| Thời lượng dự kiến | Menu | Nội dung |
|---|---:|---|
| 30 giây | 10 | Giới thiệu đề tài |
| 45 giây | 11 | So sánh kiến trúc |
| 30 giây | 1 | Kiểm tra môi trường |
| 60 giây | 2 | Kiểm chứng chức năng |
| 60 giây | 3 | Quan sát dạng sóng |
| 60 giây | 6 | So sánh layout |
| 60 giây | 7 | So sánh PPA |
| 45 giây | 14 | Kiểm tra vật lý và STA |

Thời lượng trên là thời gian trình bày dự kiến, không phải thời gian thực thi được bảo đảm.

T16 và T17 có thể chạy trước hoặc chạy trực tiếp khi được yêu cầu.

Kịch bản chi tiết:

[DEFENSE_RUNBOOK.md](DEFENSE_RUNBOOK.md)

## 28. Xử lý các lỗi thường gặp

| Hiện tượng | Nguyên nhân có thể | Cách xử lý |
|---|---|---|
| command not found | Thiếu công cụ | Chạy script cài đặt tương ứng |
| ENVIRONMENT_CHECK_FAIL | Thiếu công cụ hoặc file | Đọc các dòng MISSING |
| DEMO_A_FAIL | Mô phỏng A thất bại | Kiểm tra log và OUTPUT_DIR |
| DEMO_B_FAIL | Mô phỏng B thất bại | Kiểm tra log và OUTPUT_DIR |
| T16 thất bại | Lỗi kiểm chứng tham số | Đọc matrix.log |
| T17 thất bại | Lỗi kiểm chứng tương đương | Đọc matrix.log |
| GTKWave không mở | Thiếu GUI hoặc VCD | Kiểm tra DISPLAY và file |
| KLayout không mở | Thiếu GUI hoặc GDSII | Kiểm tra GUI log |
| Metric not found | Không tìm thấy chỉ tiêu | Kiểm tra báo cáo nguồn |
| Missing file | Thiếu dữ liệu | Kiểm tra repository |
| Không thấy lịch sử Terminal | Giới hạn scrollback | Đọc demo.log bằng less |

### 28.1. Kiểm tra công cụ

```bash
command -v iverilog
command -v vvp
command -v gtkwave
command -v klayout
command -v yosys
command -v python3
```

### 28.2. Kiểm tra repository

```bash
git branch --show-current
git log -1 --oneline
git status --short
```

Không xóa hoặc ghi đè kết quả thực nghiệm để xử lý lỗi khi chưa xác định nguyên nhân.

### 28.3. Kiểm tra chương trình tự động

Nếu chức năng 9 thất bại, tìm:

```text
AUTOMATIC_CHECKS_FAIL
```

Nếu chức năng 15 thất bại, tìm:

```text
EXTENDED_CHECKS_FAIL
```

Đọc thông báo xuất hiện trước dòng FAIL để xác định bước gây lỗi.

## 29. Tiêu chí hoàn thành chương trình demo

- [ ] Kiểm tra môi trường đạt PASS.
- [ ] Hiểu đặc tả thiết kế FIFO.
- [ ] Hiểu sự khác nhau giữa hai kiến trúc.
- [ ] Mô phỏng mới FIFO A đạt PASS.
- [ ] Mô phỏng mới FIFO B đạt PASS.
- [ ] T16 đạt 16/16 lượt.
- [ ] T17 đạt 8/8 lượt.
- [ ] Tổng số lỗi kiểm chứng bằng 0.
- [ ] Quan sát được dạng sóng tham chiếu.
- [ ] Hiểu ba trường hợp biên tại 450 ns, 470 ns và 950 ns.
- [ ] Mở được GDSII tham chiếu của A.
- [ ] Mở được GDSII tham chiếu của B.
- [ ] Đọc được báo cáo DRC và LVS.
- [ ] Đọc được báo cáo STA.
- [ ] Hiểu các chỉ tiêu PPA.
- [ ] Ghi nhận đầy đủ các vi phạm clock fanout.
- [ ] Biết sử dụng phương án dự phòng.
- [ ] Xác định được nhật ký phiên demo.

Nếu chỉ sử dụng ảnh dự phòng, ghi rõ chức năng đồ họa trực tiếp chưa được xác nhận.

## 30. Tái lập toàn bộ đồ án trên máy tính độc lập

Sau khi đã hiểu chương trình demo, người sử dụng có thể thực hiện lại toàn bộ quy trình thiết kế.

### 30.1. Cài đặt môi trường EDA

Thực hiện cài đặt Docker theo hướng dẫn môi trường EDA trước khi chạy:

```bash
bash fifo.sh setup
```

### 30.2. Kiểm tra môi trường đầy đủ

```bash
bash fifo.sh check
```

### 30.3. Chạy toàn bộ quy trình

```bash
bash fifo.sh full
```

Chương trình thực hiện kiểm chứng RTL, tổng hợp, thiết kế vật lý, tạo GDSII, STA, mô phỏng mức cổng, phân tích công suất và đối chiếu kết quả.

### 30.4. Kết quả kỳ vọng

```text
FUNCTIONAL_EVIDENCE_PASS
REPRODUCTION_VALIDATION_PASS
FULL_RTL_TO_GDSII_REPRODUCTION_PASS
FIFO_AB_COMPLETE
```

### 30.5. Xác định thư mục kết quả mới

```bash
FULL_ROOT=$(cat "$HOME/fifo_latest_full_reproduction.txt")

echo "$FULL_ROOT"
ls -lh "$FULL_ROOT"
```

Kiểm tra hoàn thành:

```bash
grep -F 'FULL_RTL_TO_GDSII_REPRODUCTION_PASS' \
"$FULL_ROOT/logs/full_reproduction.log"
```

File fifo_latest_full_reproduction.txt chỉ xác định thư mục lần chạy mới nhất, không tự chứng minh lần chạy đó thành công.

### 30.6. Đọc báo cáo đối chiếu

```bash
less "$FULL_ROOT/reproduction_summary/reproduction_validation.log"
```

Kết quả kỳ vọng là các chỉ tiêu đối chiếu đạt yêu cầu theo bộ kiểm tra của dự án.

### 30.7. Mở layout mới

```bash
bash fifo.sh view
```

Chương trình mở GDSII từ lần tái lập mới nhất.

### 30.8. Thời gian thực nghiệm tham chiếu

Lần kiểm tra clean clone cuối ghi nhận hoàn thành trong 327 giây với 22/22 chỉ tiêu MATCH. Đây là lần thứ tư trên cùng máy phát triển; tổng cộng 88/88 lượt đối chiếu theo A11.

Thời gian này không bao gồm toàn bộ quá trình cài đặt hệ điều hành, tải Docker image và tải PDK từ đầu.

Thời gian thực tế trên máy khác phụ thuộc cấu hình phần cứng, phiên bản môi trường và điều kiện thực thi.

## 31. Giới hạn và phạm vi xác nhận

- Chương trình demo không thay thế quy trình tái lập toàn bộ.
- Các chức năng LIVE thực hiện mô phỏng mới.
- Các chức năng SAVED sử dụng dữ liệu đã lưu.
- Các chức năng REPORT sử dụng báo cáo tham chiếu.
- Kết quả PASS của chương trình demo không chứng minh đã tạo lại GDSII.
- T17 là kiểm chứng dựa trên mô phỏng; B01 bổ sung phép chứng minh hình thức ở cấu hình 16 × 8 bit.
- Fmax trong đầu ra demo gốc là giới hạn thanh ghi – thanh ghi từ STA; xem A05 để đối chiếu khi xét I/O.
- Công suất được ước lượng theo workload và điều kiện phân tích đã lựa chọn.
- Mỗi kiến trúc còn 6 vi phạm giới hạn fanout trên mạng clock.
- Thiết kế chưa được xác nhận sẵn sàng chế tạo.
- Quy trình clean clone đã được kiểm tra trên môi trường thực nghiệm của dự án.
- Việc xác nhận trên một máy tính vật lý độc lập cần được thực hiện và ghi nhận riêng.

## 32. Tài liệu liên quan

### Hướng dẫn cài đặt và tái lập

- [Trang chủ đồ án](../README.md)
- [Hướng dẫn bắt đầu](../BAT_DAU.md)
- [Môi trường EDA](../docs/EDA_ENVIRONMENT.md)
- [Quy trình RTL đến GDSII](../docs/RTL_TO_GDSII_REPRODUCTION.md)
- [Đặc tả thiết kế](../docs/specification.md)

### Hướng dẫn trình diễn

- [Kịch bản bảo vệ](DEFENSE_RUNBOOK.md)
- [Layout và PPA](DEMO3_LAYOUT_PPA.md)
- [Phương án dự phòng](FALLBACK.md)

### Báo cáo kết quả

- [Báo cáo PPA](../results/ppa_summary/ppa_comparison.md)
- [Báo cáo STA](../results/sta_summary/sta_comparison.md)
- [Báo cáo công suất](../results/power_summary/power_comparison.md)
- [Báo cáo vật lý](../results/physical_summary/physical_comparison.md)
- [Kết quả tái lập](../results/reproduction_summary/REPRODUCTION_RESULTS.md)

---

**Kết luận:** Chương trình demo cung cấp các chức năng kiểm chứng, quan sát và giải thích kết quả thiết kế FIFO A/B. Để tái lập toàn bộ đồ án trên máy tính độc lập, người sử dụng cần kết hợp tài liệu cài đặt môi trường EDA và chương trình tự động RTL đến GDSII được cung cấp trong repository.
