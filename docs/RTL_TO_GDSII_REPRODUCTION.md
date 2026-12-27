# HƯỚNG DẪN THỰC HÀNH TÁI LẬP FIFO IP TỪ RTL ĐẾN GDSII

> Các bảng tham chiếu và chương trình thực thi chính giữ nguyên định nghĩa chỉ tiêu: nhãn Fmax trong đầu ra cũ là Fmax thanh ghi – thanh ghi; công suất tham chiếu là chế độ đọc và ghi liên tục. Các thử nghiệm bổ sung được lưu riêng tại [tổng hợp kết quả cập nhật](KET_QUA_TONG_HOP.md).


## 1. Thông tin đề tài

**Tên đề tài:** Thiết kế và đánh giá IP số từ RTL đến GDSII bằng quy trình EDA mã nguồn mở.

- Mã đề tài: A4-T01.
- Sinh viên: Khổng Thị Dung.
- Mã sinh viên: 21012374.
- Giảng viên hướng dẫn: ThS. Đinh Văn Nam.
- Công nghệ: SKY130A.
- Thư viện: sky130_fd_sc_hd.

## 2. Mục đích tài liệu

Tài liệu hướng dẫn người thực hiện sử dụng một máy tính độc lập để tái lập toàn bộ quy trình thiết kế hai kiến trúc FIFO đồng bộ từ mã nguồn RTL đến layout GDSII.

Người thực hiện sẽ lần lượt:

- Tìm hiểu đặc tả và mã nguồn RTL.
- Biên dịch và mô phỏng thiết kế.
- Kiểm chứng chức năng.
- Quan sát dạng sóng.
- Tổng hợp logic.
- Triển khai thiết kế vật lý.
- Kiểm tra DRC và LVS.
- Quan sát layout GDSII.
- Phân tích thời gian tĩnh.
- Ước lượng công suất.
- So sánh PPA.
- Đối chiếu kết quả mới với kết quả tham chiếu.

Toàn bộ mã nguồn RTL, testbench, cấu hình OpenLane và chương trình tự động hóa đã được cung cấp trong repository GitHub.

Người thực hiện không cần tự tạo file mã nguồn, không cần viết lại chương trình và không cần chỉnh sửa cấu hình thiết kế.

Các câu lệnh trong tài liệu được thực hiện trực tiếp trong Ubuntu Terminal.

---

## 3. Quy trình thiết kế tổng thể

```text
Đặc tả thiết kế
       |
       v
Thiết kế RTL FIFO A/B
       |
       v
Functional Verification
       |
       v
Logic Synthesis - Yosys
       |
       v
Floorplanning
       |
       v
Placement
       |
       v
Clock Tree Synthesis
       |
       v
Routing
       |
       v
Parasitic Extraction
       |
       v
Physical Verification - DRC/LVS
       |
       v
GDSII Layout
       |
       v
Post-route STA
       |
       v
Gate-level Simulation
       |
       v
Power Analysis
       |
       v
PPA Comparison
       |
       v
Reproduction Validation
```

Các công đoạn triển khai vật lý được OpenLane điều phối tự động.

Người thực hiện không cần tự xây dựng các lệnh Tcl cho từng công đoạn.

---

## 4. Đặc tả hai kiến trúc FIFO

| Thông số | FIFO A | FIFO B |
|---|---|---|
| Kiến trúc | Count-based | Extended pointer |
| Top module | sync_fifo_count | sync_fifo_pointer |
| Độ rộng dữ liệu | 8 bit | 8 bit |
| Độ sâu | 16 phần tử | 16 phần tử |
| Dung lượng dữ liệu | 128 bit | 128 bit |
| Tần số mục tiêu | 50 MHz | 50 MHz |
| Chu kỳ clock | 20 ns | 20 ns |
| Công nghệ | SKY130A | SKY130A |
| Standard cell | sky130_fd_sc_hd | sky130_fd_sc_hd |
| Chiến lược tổng hợp | AREA 0 | AREA 0 |

FIFO A sử dụng bộ đếm để quản lý số lượng phần tử đang lưu trữ.

FIFO B sử dụng con trỏ mở rộng để xác định trạng thái đầy và rỗng.

Hai kiến trúc có cùng chức năng và được triển khai trong cùng điều kiện để phục vụ việc so sánh.

---

## 5. Chuẩn bị môi trường thực hành

### 5.1. Cài đặt môi trường

Trước khi thực hiện tài liệu này, hoàn thành:

[Hướng dẫn cài đặt môi trường EDA](EDA_ENVIRONMENT.md)

Các công cụ bắt buộc:

- Git.
- Python 3.
- Icarus Verilog.
- VVP.
- Docker.
- OpenLane.
- SKY130A PDK.

Các công cụ quan sát đồ họa:

- GTKWave.
- KLayout.

### 5.2. Tải repository

Nếu chưa tải đồ án, thực hiện:

```bash
cd ~
```

```bash
git clone --branch feature/fifo-ip --single-branch \
https://github.com/Ktdu99/datn-a4-t01.git
```

Đối với phiên bản hồ sơ nộp A04, thay đối số `feature/fifo-ip` của lệnh clone bằng tên tag ghi trong báo cáo. Sau khi tải, đối chiếu `git rev-parse HEAD` với mã commit chính thức. Ở tag, Git có thể ở trạng thái detached HEAD (tên nhánh trống); đây là trạng thái bình thường. Nhánh phát triển không thay thế phiên bản hồ sơ đã cố định.

Nếu đã tải repository trong quá trình cài đặt môi trường, bỏ qua bước clone.

Truy cập thư mục đồ án:

```bash
cd ~/datn-a4-t01
```

Các hướng dẫn tiếp theo sử dụng đường dẫn này.

Nếu repository được lưu ở vị trí khác, thay bằng đường dẫn thực tế.

### 5.3. Kiểm tra phiên bản đồ án

```bash
pwd
git branch --show-current
git log -1 --oneline
git status --short
```

Kết quả tên nhánh khi tải bản phát triển (khi tải tag, tên nhánh có thể trống):

```text
feature/fifo-ip
```

Ghi lại mã commit được hiển thị.

### 5.4. Kiểm tra môi trường

```bash
bash fifo.sh check
```

Kết quả yêu cầu:

```text
Errors   : 0
REPRODUCTION_ENVIRONMENT_PASS
```

### 5.5. Kiểm tra tính toàn vẹn mã nguồn

```bash
sha256sum -c reproducibility/input.sha256
```

Các file được kiểm tra phải hiển thị OK.

Nếu xuất hiện FAILED, cần xác định file bị thay đổi trước khi tiếp tục.

---

## 6. Tìm hiểu cấu trúc repository

### 6.1. Xem thư mục đồ án

```bash
ls -lh
```

### 6.2. Xem các nhóm file

```bash
ls -lh rtl/
ls -lh tb/
ls -lh scripts/
ls -lh openlane/
ls -lh reproducibility/
ls -lh demo/
ls -lh results/
ls -lh docs/
```

| Thư mục | Nội dung |
|---|---|
| rtl | Mã nguồn thiết kế FIFO |
| tb | Testbench |
| scripts | Chương trình kiểm chứng và triển khai |
| openlane | Cấu hình thiết kế vật lý |
| reproducibility | Cài đặt và kiểm tra môi trường |
| demo | Chương trình trình diễn |
| results | Kết quả và minh chứng tham chiếu |
| docs | Tài liệu kỹ thuật |

### 6.3. Các chương trình chính

| File | Chức năng |
|---|---|
| fifo.sh | Điều khiển các chức năng tái lập |
| scripts/run_sim_a.sh | Mô phỏng FIFO A |
| scripts/run_sim_b.sh | Mô phỏng FIFO B |
| scripts/run_t16_parameter_matrix.py | Kiểm chứng tham số |
| scripts/run_t17_equivalence_matrix.py | Kiểm chứng tương đương |
| scripts/run_rtl2gds_ab.sh | Điều phối toàn bộ quy trình |
| scripts/run_fifo_openlane.sh | Triển khai vật lý từng kiến trúc |
| scripts/collect_physical_a.py | Thu thập kết quả vật lý A |
| scripts/collect_physical_b.py | Thu thập kết quả vật lý B |
| scripts/run_postroute_sta.sh | Phân tích STA |
| scripts/run_power_streaming.sh | Mô phỏng mức cổng |
| scripts/run_power_analysis.sh | Ước lượng công suất |
| scripts/check_reproduced_results.py | Đối chiếu kết quả |
| reproducibility/view_results.sh | Mở layout mới |

### 6.4. Xem các chức năng điều khiển

```bash
bash fifo.sh help
```

| Lệnh | Chức năng |
|---|---|
| bash fifo.sh install | Cài công cụ cơ bản |
| bash fifo.sh gui | Cài công cụ đồ họa |
| bash fifo.sh setup | Thiết lập OpenLane và PDK |
| bash fifo.sh check | Kiểm tra môi trường |
| bash fifo.sh quick | Kiểm chứng nhanh |
| bash fifo.sh rtl | Kiểm chứng RTL mở rộng |
| bash fifo.sh full | Tái lập toàn bộ đồ án |
| bash fifo.sh view | Mở layout mới |
| bash fifo.sh info | Xem cấu hình tham chiếu |

---

## 7. Bài thực hành 1 – Khảo sát mã nguồn RTL

### 7.1. Mục đích

Hiểu thiết kế trước khi thực hiện mô phỏng và tổng hợp logic.

### 7.2. Đọc mã nguồn FIFO A

```bash
less rtl/sync_fifo_count.v
```

Terminal hiển thị mã nguồn Verilog của kiến trúc A.

Sử dụng:

- Phím mũi tên để di chuyển.
- Space để chuyển trang.
- Phím / để tìm kiếm.
- Phím q để thoát.

Quan sát các thành phần:

- Khai báo module.
- Tham số DATA_WIDTH và DEPTH.
- Bộ nhớ FIFO.
- Con trỏ đọc.
- Con trỏ ghi.
- Bộ đếm.
- Logic điều khiển đọc và ghi.
- Logic xác định trạng thái đầy và rỗng.

### 7.3. Đọc mã nguồn FIFO B

```bash
less rtl/sync_fifo_pointer.v
```

Quan sát:

- Bộ nhớ FIFO.
- Con trỏ đọc mở rộng.
- Con trỏ ghi mở rộng.
- Logic xác định trạng thái đầy và rỗng.
- Logic xử lý đọc và ghi.

### 7.4. So sánh mã nguồn

```bash
diff -u rtl/sync_fifo_count.v rtl/sync_fifo_pointer.v | less
```

Lệnh hiển thị sự khác biệt giữa hai file RTL.

Dấu trừ thể hiện dòng thuộc file A.

Dấu cộng thể hiện dòng thuộc file B.

Việc hai file khác nhau là bình thường vì sử dụng hai phương pháp thiết kế khác nhau.

### 7.5. Kết quả cần đạt

Người thực hiện hiểu được sự khác nhau giữa kiến trúc bộ đếm và kiến trúc con trỏ mở rộng.

Bước này chỉ đọc mã nguồn, không thực hiện mô phỏng và không tạo layout.

---

## 8. Bài thực hành 2 – Khảo sát testbench

### 8.1. Mục đích

Tìm hiểu cách kiểm tra chức năng của thiết kế RTL.

### 8.2. Đọc testbench FIFO A

```bash
less tb/tb_sync_fifo_count.sv
```

### 8.3. Đọc testbench FIFO B

```bash
less tb/tb_sync_fifo_pointer.sv
```

Testbench tạo tín hiệu kích thích, theo dõi phản hồi của DUT và kiểm tra kết quả.

Quan sát các nội dung kiểm tra:

- Reset.
- Ghi dữ liệu.
- Đọc dữ liệu.
- Trạng thái FIFO đầy.
- Trạng thái FIFO rỗng.
- Đọc và ghi đồng thời.
- Thứ tự dữ liệu.
- Các trường hợp ngẫu nhiên.

### 8.4. Công cụ sử dụng

Icarus Verilog thực hiện biên dịch RTL và testbench.

VVP thực thi chương trình mô phỏng.

GTKWave được sử dụng để quan sát kết quả dạng sóng.

---

## 9. Bài thực hành 3 – Mô phỏng chức năng FIFO A

### 9.1. File đầu vào

```text
rtl/sync_fifo_count.v
tb/tb_sync_fifo_count.sv
scripts/run_sim_a.sh
```

### 9.2. Thực hiện mô phỏng

Từ thư mục gốc repository:

```bash
cd ~/datn-a4-t01
```

```bash
SEED=1 RANDOM_CYCLES=300 bash scripts/run_sim_a.sh
```

SEED xác định chuỗi kích thích ngẫu nhiên.

RANDOM_CYCLES xác định số chu kỳ kiểm tra ngẫu nhiên.

### 9.3. Quá trình thực hiện

Terminal hiển thị:

```text
Compiling Architecture A...
Running Architecture A verification...
```

Chương trình thực hiện:

1. Tạo thư mục lưu kết quả.
2. Biên dịch RTL và testbench bằng Icarus Verilog.
3. Thực thi mô phỏng bằng VVP.
4. Tạo nhật ký.
5. Tạo dữ liệu dạng sóng.
6. Kiểm tra số lỗi.

Không có cửa sổ đồ họa tự động mở trong bước này.

### 9.4. Kết quả dự kiến

```text
Errors                 : 0
ALL TESTS PASSED
ARCHITECTURE A REGRESSION PASSED
```

### 9.5. Kiểm tra file đầu ra

```bash
ls -lh build/sim/tb_sync_fifo_count
```

Đây là chương trình mô phỏng đã biên dịch.

```bash
ls -lh sim/logs/sync_fifo_count_seed_1.log
```

Đây là nhật ký kiểm chứng.

```bash
ls -lh sim/waveforms/sync_fifo_count.vcd
```

Đây là dữ liệu dạng sóng.

### 9.6. Đọc kết quả kiểm chứng

```bash
less sim/logs/sync_fifo_count_seed_1.log
```

Xem phần tổng kết:

```bash
tail -n 40 sim/logs/sync_fifo_count_seed_1.log
```

Chỉ xác nhận bài thực hành đạt khi số lỗi bằng 0 và xuất hiện ALL TESTS PASSED.

---

## 10. Bài thực hành 4 – Mô phỏng chức năng FIFO B

### 10.1. File đầu vào

```text
rtl/sync_fifo_pointer.v
tb/tb_sync_fifo_pointer.sv
scripts/run_sim_b.sh
```

### 10.2. Thực hiện

```bash
SEED=1 RANDOM_CYCLES=300 bash scripts/run_sim_b.sh
```

### 10.3. Quá trình thực hiện

```text
Compiling Architecture B...
Running Architecture B verification...
```

Chương trình biên dịch và kiểm chứng kiến trúc con trỏ mở rộng.

### 10.4. Kết quả dự kiến

```text
Errors                 : 0
ALL TESTS PASSED
ARCHITECTURE B REGRESSION PASSED
```

### 10.5. Kiểm tra file đầu ra

```bash
ls -lh build/sim/tb_sync_fifo_pointer
ls -lh sim/logs/sync_fifo_pointer_seed_1.log
ls -lh sim/waveforms/sync_fifo_pointer.vcd
```

### 10.6. Đọc kết quả

```bash
tail -n 40 sim/logs/sync_fifo_pointer_seed_1.log
```

Cả FIFO A và FIFO B phải vượt qua kiểm chứng chức năng trước khi chuyển sang triển khai vật lý.

---

## 11. Bài thực hành 5 – Kiểm chứng nhanh hai kiến trúc

### 11.1. Chương trình sử dụng

```text
fifo.sh
demo/run_demo_verification.sh
```

### 11.2. Thực hiện

```bash
bash fifo.sh quick
```

Lệnh tự động thực hiện kiểm chứng nhanh A/B với SEED=1 và RANDOM_CYCLES=300.

### 11.3. Kết quả dự kiến

```text
DEMO_A_PASS
DEMO_B_PASS
DEMO_LOG_VALIDATION_PASS
FIFO_AB_DEMO_PASS
```

Bước này thuận tiện khi cần kiểm tra nhanh hoạt động của cả hai thiết kế.

Không thay thế toàn bộ kiểm chứng tham số và tương đương.

---

## 12. Bài thực hành 6 – Quan sát dạng sóng bằng GTKWave

### 12.1. Mục đích

Quan sát trực tiếp sự thay đổi tín hiệu trong quá trình đọc và ghi FIFO.

### 12.2. Mở dạng sóng FIFO A

```bash
gtkwave sim/waveforms/sync_fifo_count.vcd &
```

Một cửa sổ GTKWave xuất hiện.

File VCD được nạp vào phần mềm.

### 12.3. Thao tác trên GTKWave

1. Quan sát cây phân cấp module tại vùng SST.
2. Mở testbench.
3. Mở module DUT.
4. Chọn các tín hiệu cần quan sát.
5. Sử dụng Append hoặc kéo tín hiệu vào vùng Signals.
6. Sử dụng Zoom Fit để quan sát toàn bộ thời gian mô phỏng.

Các tín hiệu cần tìm gồm clock, reset, tín hiệu yêu cầu đọc, yêu cầu ghi, dữ liệu vào, dữ liệu ra, trạng thái đầy, trạng thái rỗng và các biến quản lý FIFO.

Tên tín hiệu cụ thể được xác định theo mã nguồn RTL.

### 12.4. Các trường hợp cần quan sát

| Trường hợp | Kết quả mong đợi |
|---|---|
| Reset | FIFO trở về trạng thái khởi tạo |
| Ghi dữ liệu hợp lệ | Dữ liệu được đưa vào FIFO |
| Đọc dữ liệu hợp lệ | Dữ liệu được lấy ra theo thứ tự |
| FIFO đầy | Không ghi thêm trái với đặc tả |
| FIFO rỗng | Không đọc thêm trái với đặc tả |
| Đọc và ghi đồng thời | Hoạt động theo đặc tả |
| Quay vòng con trỏ | FIFO tiếp tục hoạt động đúng |

### 12.5. Mở dạng sóng FIFO B

```bash
gtkwave sim/waveforms/sync_fifo_pointer.vcd &
```

Cửa sổ GTKWave thứ hai xuất hiện.

Thực hiện các thao tác tương tự FIFO A.

Quan sát sự thay đổi của con trỏ mở rộng và trạng thái FIFO.

### 12.6. Kết quả cần đạt

Hai kiến trúc có thể sử dụng trạng thái nội bộ khác nhau nhưng phải đáp ứng cùng đặc tả chức năng.

Dạng sóng hỗ trợ giải thích hoạt động của thiết kế.

Kết luận PASS cần dựa trên kết quả testbench tự kiểm tra, không chỉ dựa vào quan sát bằng mắt.

---

## 13. Bài thực hành 7 – Kiểm chứng tham số T16

### 13.1. Mục đích

Kiểm tra khả năng hoạt động của thiết kế với nhiều cấu hình tham số.

### 13.2. Chương trình sử dụng

```text
scripts/run_t16_parameter_matrix.py
```

### 13.3. Xem chương trình kiểm chứng

```bash
less scripts/run_t16_parameter_matrix.py
```

Nhấn q để thoát.

### 13.4. Thực hiện

```bash
python3 scripts/run_t16_parameter_matrix.py
```

Chương trình tự động lựa chọn cấu hình, biên dịch và thực thi các trường hợp kiểm chứng.

Người thực hiện không cần thay đổi DATA_WIDTH hoặc DEPTH trong RTL bằng tay.

### 13.5. Kết quả dự kiến

```text
T16_PARAMETER_MATRIX_PASS
```

| Chỉ tiêu tham chiếu | Giá trị |
|---|---:|
| Số trường hợp | 16 |
| Số trường hợp đạt | 16 |
| Số trường hợp thất bại | 0 |

### 13.6. Xem kết quả

```bash
ls -lt results/verification_t16/
```

Terminal hiển thị các thư mục kiểm chứng theo thời gian.

Chọn thư mục vừa được tạo trong lần chạy hiện tại.

---

## 14. Bài thực hành 8 – Kiểm chứng tương đương T17

### 14.1. Mục đích

Đánh giá sự tương đương về chức năng giữa FIFO A và FIFO B thông qua mô phỏng.

### 14.2. Chương trình sử dụng

```text
scripts/run_t17_equivalence_matrix.py
```

### 14.3. Thực hiện

```bash
python3 scripts/run_t17_equivalence_matrix.py
```

Chương trình tự động biên dịch và kiểm tra các trường hợp tương đương.

### 14.4. Kết quả dự kiến

```text
T17_EQUIVALENCE_MATRIX_PASS
```

| Chỉ tiêu tham chiếu | Giá trị |
|---|---:|
| Số trường hợp | 8 |
| Số trường hợp đạt | 8 |
| Số trường hợp thất bại | 0 |

### 14.5. Xem kết quả

```bash
ls -lt results/verification_t17/
```

### 14.6. Tổng kết kiểm chứng mở rộng

| Nội dung | Kết quả tham chiếu |
|---|---:|
| T16 | 16/16 PASS |
| T17 | 8/8 PASS |
| Tổng phép kiểm tra T16 và T17 | 365.809 |
| Số lỗi | 0 |

T17 là kiểm chứng tương đương bằng mô phỏng, không phải chứng minh tương đương hình thức cho mọi trạng thái có thể xảy ra.

### 14.7. Phương án chạy gộp

Có thể thực hiện kiểm chứng nhanh, T16 và T17 bằng:

```bash
bash fifo.sh rtl
```

Kết quả cuối:

```text
RTL_MATRIX_COMPLETE
```

Nếu đã thực hiện từng bài thực hành trước đó, không bắt buộc chạy lại lệnh này.

---

## 15. Bài thực hành 9 – Khảo sát cấu hình OpenLane

### 15.1. Mục đích

Xác định các điều kiện triển khai vật lý của hai kiến trúc.

### 15.2. Xem cấu hình FIFO A

```bash
cat openlane/sync_fifo_count_phys/config.json
```

### 15.3. Xem cấu hình FIFO B

```bash
cat openlane/sync_fifo_pointer_phys/config.json
```

### 15.4. Giải thích tham số

| Tham số | Giá trị | Ý nghĩa |
|---|---|---|
| CLOCK_PORT | clk | Cổng clock |
| CLOCK_PERIOD | 20.0 | Chu kỳ clock 20 ns |
| PDK | sky130A | Công nghệ thiết kế |
| STD_CELL_LIBRARY | sky130_fd_sc_hd | Thư viện cell |
| SYNTH_PARAMETERS | DATA_WIDTH=8 DEPTH=16 | Cấu hình FIFO |
| SYNTH_STRATEGY | AREA 0 | Chiến lược tổng hợp |
| SYNTH_CLOCK_UNCERTAINTY | 0.25 | Độ bất định clock |
| SYNTH_CLOCK_TRANSITION | 0.15 | Thời gian chuyển tiếp clock |
| SYNTH_TIMING_DERATE | 0.05 | Hệ số derate |
| FP_CORE_UTIL | 35 | Mức sử dụng core mục tiêu |
| FP_ASPECT_RATIO | 1.0 | Tỷ lệ hình dạng core |
| PL_TARGET_DENSITY | 0.45 | Mật độ placement mục tiêu |
| RUN_MAGIC_DRC | true | Thực hiện Magic DRC |
| RUN_LVS | true | Thực hiện LVS |
| RUN_KLAYOUT | true | Sử dụng KLayout trong flow |
| RUN_KLAYOUT_XOR | true | Bật kiểm tra XOR layout |

### 15.5. So sánh cấu hình

```bash
diff -u \
openlane/sync_fifo_count_phys/config.json \
openlane/sync_fifo_pointer_phys/config.json
```

Kết quả dự kiến cho thấy khác biệt ở tên thiết kế và đường dẫn RTL.

Các điều kiện triển khai còn lại giống nhau.

Không chỉnh sửa các file config.json khi mục tiêu là tái lập kết quả tham chiếu.

---

## 16. Bài thực hành 10 – Khởi động quy trình RTL đến GDSII

### 16.1. Mục đích

Tạo mới toàn bộ kết quả thiết kế vật lý và phân tích PPA cho hai kiến trúc.

### 16.2. Chương trình sử dụng

```text
fifo.sh
scripts/run_rtl2gds_ab.sh
scripts/run_fifo_openlane.sh
```

### 16.3. Thực hiện

Mở Ubuntu Terminal.

```bash
cd ~/datn-a4-t01
```

Chạy:

```bash
bash fifo.sh full
```

Đây là lệnh chính được khuyến nghị để tái lập toàn bộ đồ án.

Không cần tự tạo workspace hoặc file setup_env.sh.

### 16.4. Các công việc được thực hiện

| Bước | Nội dung |
|---:|---|
| 1 | Kiểm tra môi trường |
| 2 | Tạo workspace độc lập |
| 3 | Kiểm chứng chức năng |
| 4 | Kiểm chứng T16 |
| 5 | Kiểm chứng T17 |
| 6 | Triển khai vật lý FIFO A |
| 7 | Triển khai vật lý FIFO B |
| 8 | Thu thập kết quả vật lý |
| 9 | Chuẩn bị dữ liệu phân tích |
| 10 | Phân tích STA |
| 11 | Mô phỏng Streaming |
| 12 | Phân tích công suất |
| 13 | Kiểm tra tính toàn vẹn |
| 14 | Đối chiếu kết quả |

Các bước được thực hiện tự động theo thứ tự.

Không chạy thêm một lệnh full khác trong khi lần chạy hiện tại chưa hoàn thành.

### 16.5. Thời gian thực hiện

Lần kiểm nghiệm clone sạch ngày 25/12/2026 có thời gian thực hiện tham chiếu khoảng 327 giây trên môi trường đã chuẩn bị.

Thời gian này không bao gồm việc cài đặt Ubuntu và tải mới toàn bộ Docker image, OpenLane, PDK.

Máy tính khác có thể cần nhiều thời gian hơn.

---

## 17. Theo dõi công đoạn 1 và 2 – Chuẩn bị workspace

### 17.1. Kiểm tra môi trường

Terminal hiển thị:

```text
STEP 1 - ENVIRONMENT CHECK
```

Kết quả:

```text
ENVIRONMENT_VALIDATION_PASS
```

### 17.2. Tạo workspace độc lập

Terminal hiển thị:

```text
STEP 2 - CREATE ISOLATED WORKSPACE
```

Chương trình tự động:

- Tạo thư mục thực nghiệm mới.
- Clone mã nguồn theo commit hiện tại.
- Chuẩn bị chương trình triển khai.
- Tạo file biến môi trường.
- Ghi thông tin phiên bản công cụ.
- Tạo checksum mã nguồn.

Kết quả:

```text
ISOLATED_WORKSPACE_PASS
```

### 17.3. Ý nghĩa

Mã nguồn thiết kế được lấy từ commit đã xác định.

Các kết quả mới được tạo trong workspace riêng, không ghi đè kết quả tham chiếu của repository gốc.

---

## 18. Theo dõi công đoạn 3, 4 và 5 – Kiểm chứng RTL

Terminal lần lượt hiển thị:

```text
STEP 3 - FUNCTIONAL VERIFICATION
STEP 4 - T16 PARAMETER VERIFICATION
STEP 5 - T17 EQUIVALENCE VERIFICATION
```

Kết quả dự kiến:

```text
FUNCTIONAL_VERIFICATION_PASS
T16_REPRODUCTION_PASS
T17_REPRODUCTION_PASS
```

Chương trình thực hiện lại kiểm chứng trong workspace mới.

Kết quả được lưu vào thư mục reproduction_summary/verification của lần chạy hiện tại.

Các bài thực hành mô phỏng trước đó có thể được bỏ qua nếu người thực hiện chỉ muốn chạy tự động toàn bộ đồ án.

---

## 19. Theo dõi công đoạn 6 – Triển khai vật lý FIFO A

### 19.1. Chương trình được gọi

```text
run_fifo_openlane.sh A
```

Chương trình chính đã tự động chuẩn bị môi trường cần thiết cho script này.

Không chạy trực tiếp script từ repository gốc khi chưa có môi trường làm việc tương ứng.

### 19.2. File đầu vào

```text
rtl/sync_fifo_count.v
openlane/sync_fifo_count_phys/config.json
```

### 19.3. Công cụ thực hiện

- Docker.
- OpenLane.
- Yosys.
- ABC.
- OpenROAD.
- Magic.
- Netgen.
- KLayout.

### 19.4. Quá trình xử lý

Terminal hiển thị:

```text
STEP 6 - RTL TO GDSII A
```

Sau đó chương trình thực hiện:

1. INPUT VALIDATION.
2. SOURCE INFORMATION.
3. OPENLANE FLOW.
4. OUTPUT VALIDATION.
5. SOURCE INTEGRITY.
6. PHYSICAL RESULT COLLECTION.
7. GDSII INTEGRITY.
8. KEY METRICS.

### 19.5. Kết quả dự kiến

```text
CONFIGURATION_PASS
RTL_TO_GDSII_A_PASS
GDSII_A_GENERATED
```

Layout FIFO A được tạo mới.

Chương trình tự động chuyển sang triển khai FIFO B.

---

## 20. Theo dõi công đoạn 7 – Triển khai vật lý FIFO B

### 20.1. File đầu vào

```text
rtl/sync_fifo_pointer.v
openlane/sync_fifo_pointer_phys/config.json
```

### 20.2. Quá trình thực hiện

Terminal hiển thị:

```text
STEP 7 - RTL TO GDSII B
```

OpenLane thực hiện cùng quy trình thiết kế vật lý như FIFO A.

### 20.3. Kết quả dự kiến

```text
CONFIGURATION_PASS
RTL_TO_GDSII_B_PASS
GDSII_B_GENERATED
```

Sau bước này, hai kiến trúc đều có kết quả thiết kế vật lý mới.

Thông báo PASS của script triển khai không đồng nghĩa với việc mọi chỉ tiêu signoff đều đạt. Các báo cáo vật lý và timing vẫn cần được kiểm tra riêng.

---

## 21. Tìm vị trí kết quả vừa được tạo

### 21.1. Mở Terminal thứ hai

Có thể sử dụng Terminal thứ hai để theo dõi kết quả mà không làm gián đoạn quá trình đang chạy.

### 21.2. Xác định workspace

```bash
FULL_ROOT="$(cat "$HOME/fifo_latest_full_reproduction.txt")"
```

```bash
echo "$FULL_ROOT"
```

Đường dẫn có dạng:

```text
~/fifo-full-reproduction-XXXXXXXX
```

Tên thực tế được chương trình tạo ngẫu nhiên.

Không sao chép đường dẫn workspace của máy tác giả.

### 21.3. Xem cấu trúc workspace

```bash
ls -lh "$FULL_ROOT"
```

| Thư mục | Nội dung |
|---|---|
| project | Bản clone mã nguồn thực nghiệm |
| environment | Biến môi trường và đường dẫn |
| logs | Nhật ký |
| analysis | Dữ liệu STA và công suất |
| comparison | Kết quả đối chiếu |
| reproduction_summary | Minh chứng tổng hợp |

Một số thư mục chỉ xuất hiện sau khi công đoạn tương ứng bắt đầu.

### 21.4. Theo dõi nhật ký trực tiếp

```bash
tail -f "$FULL_ROOT/logs/full_reproduction.log"
```

Terminal hiển thị các dòng nhật ký mới.

Nhấn Ctrl+C tại Terminal đang chạy tail để dừng theo dõi.

Thao tác này không dừng chương trình full đang chạy tại Terminal ban đầu.

### 21.5. Xác định các đường dẫn vật lý

Chỉ thực hiện sau khi cả FIFO A và FIFO B đã triển khai xong.

```bash
RUN_A="$(cat "$FULL_ROOT/environment/latest_run_A.txt")"
RUN_B="$(cat "$FULL_ROOT/environment/latest_run_B.txt")"
```

```bash
OUT_A="$(cat "$FULL_ROOT/environment/latest_output_A.txt")"
OUT_B="$(cat "$FULL_ROOT/environment/latest_output_B.txt")"
```

```bash
echo "$RUN_A"
echo "$RUN_B"
echo "$OUT_A"
echo "$OUT_B"
```

RUN_A và RUN_B chứa kết quả trực tiếp của OpenLane.

OUT_A và OUT_B chứa kết quả được chương trình thu thập.

Các biến này chỉ tồn tại trong Terminal hiện tại. Nếu mở Terminal mới, cần thực hiện lại các lệnh khai báo.

---

## 22. Bài thực hành 11 – Đọc kết quả tổng hợp logic

### 22.1. Mục đích

Hiểu cách chuyển mã nguồn RTL thành netlist standard cell.

### 22.2. Công cụ

Yosys thực hiện tổng hợp logic.

ABC hỗ trợ tối ưu và ánh xạ công nghệ.

### 22.3. Quá trình thực hiện

Trong OpenLane, RTL được phân tích, chuyển thành mạng logic và ánh xạ sang thư viện sky130_fd_sc_hd.

Quá trình này đã được thực hiện trong công đoạn 6 và 7.

Không cần chạy thêm một chương trình tổng hợp riêng.

### 22.4. Xem báo cáo tổng hợp

Sau khi chương trình hoàn thành bước thu thập kết quả:

```bash
less "$FULL_ROOT/reproduction_summary/synthesis/A_synthesis_stat.rpt"
```

```bash
less "$FULL_ROOT/reproduction_summary/synthesis/B_synthesis_stat.rpt"
```

### 22.5. Trích xuất thông tin

```bash
grep -E 'Number of cells|Chip area for module' \
"$FULL_ROOT"/reproduction_summary/synthesis/*.rpt
```

### 22.6. Kết quả tham chiếu

| Metric | FIFO A | FIFO B |
|---|---:|---:|
| Synthesis cells | 600 | 573 |
| Mapped area (µm²) | 7130.5888 | 6904.1216 |

### 22.7. Nhận xét

FIFO B giảm 27 cell sau tổng hợp.

Mức giảm số lượng cell là 4,50%.

Mức giảm mapped area là 3,18%.

Mapped area là tổng diện tích cell sau ánh xạ công nghệ, không phải diện tích toàn bộ die.

---

## 23. Bài thực hành 12 – Khảo sát Floorplanning

### 23.1. Mục đích

Xác định vùng thiết kế và chuẩn bị bố trí vật lý.

### 23.2. Công cụ

OpenLane và OpenROAD.

### 23.3. Công việc thực hiện

- Xác định kích thước vùng thiết kế.
- Xác định core và die.
- Bố trí các chân tín hiệu.
- Chuẩn bị mạng phân phối nguồn.
- Tạo dữ liệu vật lý ban đầu.

### 23.4. Xem kết quả FIFO A

```bash
ls -lh "$RUN_A/results/floorplan/"
ls -lh "$RUN_A/reports/floorplan/"
```

### 23.5. Xem kết quả FIFO B

```bash
ls -lh "$RUN_B/results/floorplan/"
ls -lh "$RUN_B/reports/floorplan/"
```

### 23.6. Tìm file DEF

```bash
find "$RUN_A/results/floorplan" -type f -name '*.def'
```

```bash
find "$RUN_B/results/floorplan" -type f -name '*.def'
```

Terminal hiển thị các file DEF được tạo trong công đoạn floorplan.

Tên file có thể chứa chỉ số công đoạn.

### 23.7. Kết quả cần đạt

Công đoạn floorplan tạo được dữ liệu vật lý để chuyển sang placement.

FP_CORE_UTIL được đặt bằng 35%.

Không nhầm giá trị cấu hình mục tiêu với mức sử dụng diện tích thực tế được báo cáo.

---

## 24. Bài thực hành 13 – Khảo sát Placement

### 24.1. Mục đích

Bố trí các standard cell vào vùng thiết kế.

### 24.2. Công việc thực hiện

- Global placement.
- Tối ưu vị trí cell.
- Tối ưu timing và khả năng đi dây.
- Detailed placement.

### 24.3. Xem kết quả

```bash
ls -lh "$RUN_A/results/placement/"
ls -lh "$RUN_B/results/placement/"
```

```bash
ls -lh "$RUN_A/reports/placement/"
ls -lh "$RUN_B/reports/placement/"
```

### 24.4. Tìm nhật ký

```bash
find "$RUN_A/logs/placement" -type f
```

```bash
find "$RUN_B/logs/placement" -type f
```

### 24.5. Ý nghĩa kết quả

Các cell đã được xác định vị trí vật lý.

PL_TARGET_DENSITY được đặt bằng 0.45 cho cả hai kiến trúc.

Công đoạn placement tạo dữ liệu đầu vào cho các bước tối ưu và xây dựng mạng clock.

---

## 25. Bài thực hành 14 – Khảo sát Clock Tree Synthesis

### 25.1. Mục đích

Xây dựng mạng phân phối tín hiệu clock đến các phần tử tuần tự.

### 25.2. Công việc thực hiện

- Xác định các điểm nhận clock.
- Bổ sung clock buffer khi cần.
- Xây dựng mạng phân phối clock.
- Tối ưu độ trễ và độ lệch clock.

### 25.3. Xem kết quả

```bash
ls -lh "$RUN_A/results/cts/"
ls -lh "$RUN_B/results/cts/"
```

```bash
ls -lh "$RUN_A/reports/cts/"
ls -lh "$RUN_B/reports/cts/"
```

### 25.4. Lưu ý

Kết quả tham chiếu của mỗi kiến trúc còn 6 vi phạm giới hạn clock fanout.

Các vi phạm này phải được ghi nhận trong báo cáo.

Không kết luận toàn bộ ràng buộc clock đã đạt chỉ vì CTS hoàn thành.

---

## 26. Bài thực hành 15 – Khảo sát Routing

### 26.1. Mục đích

Tạo các kết nối vật lý giữa các standard cell.

### 26.2. Công việc thực hiện

- Global routing.
- Detailed routing.
- Xác định đường đi trên các lớp kim loại.
- Tạo via giữa các lớp.
- Kiểm tra các vi phạm đi dây.

### 26.3. Xem kết quả

```bash
ls -lh "$RUN_A/results/routing/"
ls -lh "$RUN_B/results/routing/"
```

```bash
ls -lh "$RUN_A/reports/routing/"
ls -lh "$RUN_B/reports/routing/"
```

### 26.4. Kiểm tra dữ liệu vật lý

```bash
ls -lh "$OUT_A/final/def/"
ls -lh "$OUT_B/final/def/"
```

File DEF cuối cùng chứa thông tin bố trí và kết nối vật lý của thiết kế.

### 26.5. Kết quả tham chiếu

Số vi phạm TritonRoute của cả hai kiến trúc bằng 0.

Kết quả routing cần được đánh giá cùng các báo cáo DRC và LVS.

### 26.6. Lưu ý chung về thư mục OpenLane

Nếu một thư mục trung gian không tồn tại, sử dụng:

```bash
find "$RUN_A/results" -maxdepth 2 -type d
```

```bash
find "$RUN_A/reports" -maxdepth 2 -type d
```

Thực hiện tương tự với RUN_B.

Sử dụng cấu trúc thư mục thực tế của lần chạy, không tự tạo thư mục còn thiếu.

---

## 27. Bài thực hành 16 – Kiểm tra trích xuất ký sinh

### 27.1. Mục đích

Chuẩn bị dữ liệu điện trở và điện dung ký sinh phục vụ phân tích sau đi dây.

### 27.2. Kiểm tra file SPEF

```bash
ls -lh "$OUT_A/final/spef/"
ls -lh "$OUT_B/final/spef/"
```

### 27.3. Đọc dữ liệu FIFO A

```bash
head -n 30 "$OUT_A/final/spef/sync_fifo_count.spef"
```

### 27.4. Đọc dữ liệu FIFO B

```bash
head -n 30 "$OUT_B/final/spef/sync_fifo_pointer.spef"
```

SPEF chứa dữ liệu ký sinh của các kết nối vật lý.

Dữ liệu này được sử dụng trong phân tích STA và công suất.

Không chỉnh sửa file SPEF.

---

## 28. Bài thực hành 17 – Kiểm tra DRC, LVS và antenna

### 28.1. DRC

Design Rule Check kiểm tra sự phù hợp của layout với các quy tắc hình học công nghệ.

### 28.2. LVS

Layout Versus Schematic kiểm tra sự tương ứng giữa kết nối được trích xuất từ layout và thiết kế logic tham chiếu.

### 28.3. Antenna

Kiểm tra các vi phạm antenna liên quan đến quá trình chế tạo.

### 28.4. Đọc báo cáo FIFO A

```bash
cat "$FULL_ROOT/reproduction_summary/physical/A_manufacturability.rpt"
```

```bash
cat "$FULL_ROOT/reproduction_summary/physical/A_key_metrics.txt"
```

### 28.5. Đọc báo cáo FIFO B

```bash
cat "$FULL_ROOT/reproduction_summary/physical/B_manufacturability.rpt"
```

```bash
cat "$FULL_ROOT/reproduction_summary/physical/B_key_metrics.txt"
```

### 28.6. Trích xuất chỉ tiêu

```bash
grep -Ei 'drc|lvs|antenna|fanout|tritonroute' \
"$FULL_ROOT"/reproduction_summary/physical/*_key_metrics.txt
```

### 28.7. Kết quả tham chiếu

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| TritonRoute violations | 0 | 0 |
| Magic DRC violations | 0 | 0 |
| LVS errors | 0 | 0 |
| Pin antenna violations | 0 | 0 |
| Net antenna violations | 0 | 0 |
| Clock fanout violations | 6 | 6 |

DRC và LVS đạt trong phạm vi bộ kiểm tra đã thực hiện.

Các vi phạm clock fanout vẫn tồn tại và phải được đánh giá riêng.

---

## 29. Bài thực hành 18 – Quan sát layout GDSII

### 29.1. Kiểm tra file layout

```bash
ls -lh "$OUT_A/final/gds/sync_fifo_count.gds"
```

```bash
ls -lh "$OUT_B/final/gds/sync_fifo_pointer.gds"
```

Hai file phải tồn tại và có kích thước lớn hơn 0.

### 29.2. Mở layout FIFO A

```bash
klayout "$OUT_A/final/gds/sync_fifo_count.gds" &
```

Cửa sổ KLayout hiển thị layout FIFO A vừa được tạo.

### 29.3. Mở layout FIFO B

```bash
klayout "$OUT_B/final/gds/sync_fifo_pointer.gds" &
```

Cửa sổ KLayout hiển thị layout FIFO B.

### 29.4. Mở đồng thời bằng chương trình có sẵn

Có thể thay thế hai lệnh mở riêng bằng:

```bash
cd ~/datn-a4-t01
bash fifo.sh view
```

Chương trình tự động:

1. Xác định workspace gần nhất.
2. Tìm hai file GDSII.
3. Kiểm tra file.
4. Hiển thị SHA-256.
5. Kiểm tra trạng thái tái lập.
6. Mở hai cửa sổ KLayout.

Kết quả khi lần chạy đã hoàn thành:

```text
FULL_REPRODUCTION_CONFIRMED
Opening both layouts...
```

Đóng cả hai cửa sổ để chương trình kết thúc.

```text
LAYOUT_VIEW_COMPLETED
```

### 29.5. Thao tác trên KLayout

- Quan sát top cell.
- Sử dụng Zoom Fit để hiển thị toàn bộ layout.
- Cuộn chuột để phóng to hoặc thu nhỏ.
- Quan sát các lớp trong vùng Layers.
- Bật hoặc tắt lớp để khảo sát cấu trúc.
- Quan sát các standard cell, đường kim loại và via.

### 29.6. Kết quả cần đạt

Người thực hiện quan sát được hai layout mới trên chính máy tính của mình.

Không sử dụng ảnh chụp hoặc file GDSII tham chiếu thay thế cho kết quả mới khi xác nhận tái lập.

---

## 30. Theo dõi công đoạn 8 và 9 – Chuẩn bị dữ liệu phân tích

### 30.1. Thu thập kết quả vật lý

Terminal hiển thị:

```text
STEP 8 - COLLECT PHYSICAL EVIDENCE
```

Chương trình thu thập:

- Báo cáo tổng hợp.
- Báo cáo vật lý.
- Báo cáo manufacturability.
- Metrics CSV.
- Checksum GDSII.

Kết quả:

```text
PHYSICAL_EVIDENCE_PASS
```

### 30.2. Chuẩn bị dữ liệu mới

Terminal hiển thị:

```text
STEP 9 - PREPARE REPRODUCED PHYSICAL INPUTS
```

Chương trình tự động sao chép kết quả vật lý vừa tạo vào thư mục analysis.

Các dữ liệu được đối chiếu bằng diff và SHA-256.

Kết quả:

```text
PHYSICAL_INPUT_MATCH_PASS
```

### 30.3. Kiểm tra thư mục phân tích

```bash
ls -lh "$FULL_ROOT/analysis/"
```

```bash
ls -lh "$FULL_ROOT/analysis/results/physical_a/PHYS_A_50MHZ/final/"
```

```bash
ls -lh "$FULL_ROOT/analysis/results/physical_b/PHYS_B_50MHZ/final/"
```

Mặc dù thư mục có tên PHYS_A_50MHZ và PHYS_B_50MHZ, đây là dữ liệu mới được chương trình chuẩn bị trong workspace thực nghiệm.

Không nhầm với các thư mục cùng tên trong repository gốc.

---

## 31. Bài thực hành 19 – Phân tích thời gian tĩnh STA

### 31.1. Mục đích

Kiểm tra khả năng đáp ứng ràng buộc thời gian sau triển khai vật lý.

### 31.2. Công cụ và chương trình

- OpenROAD/OpenSTA.
- scripts/run_postroute_sta.sh.
- scripts/run_postroute_sta.tcl.

### 31.3. File đầu vào

- DEF sau đi dây.
- SDC chứa ràng buộc timing.
- SPEF chứa ký sinh.
- Technology LEF.
- Standard cell LEF.
- Liberty tại TT, 1.80 V và 25°C.

### 31.4. Theo dõi quá trình

Trong chương trình full, Terminal hiển thị:

```text
STEP 10 - POST-ROUTE STATIC TIMING ANALYSIS
```

Tiếp theo:

```text
RUN STA A
RUN STA B
```

Kết quả:

```text
STA_REPRODUCTION_PASS
```

### 31.5. Đọc báo cáo

```bash
less "$FULL_ROOT/reproduction_summary/sta/A_sta.log"
```

```bash
less "$FULL_ROOT/reproduction_summary/sta/B_sta.log"
```

### 31.6. Trích xuất chỉ tiêu

```bash
grep -H -E \
'period_min|SETUP_WNS_NS|SETUP_TNS_NS|HOLD_WNS_NS|HOLD_TNS_NS' \
"$FULL_ROOT"/reproduction_summary/sta/*.log
```

### 31.7. Kết quả tham chiếu

| Metric | FIFO A | FIFO B |
|---|---:|---:|
| Setup WNS (ns) | 13.380897 | 13.414628 |
| Hold WNS (ns) | 0.340383 | 0.301747 |
| Setup TNS (ns) | 0 | 0 |
| Hold TNS (ns) | 0 | 0 |
| Fmax thanh ghi – thanh ghi (MHz) | 352.34 | 331.60 |

### 31.8. Giải thích

WNS thể hiện độ dư thời gian xấu nhất.

TNS thể hiện tổng độ dư thời gian âm của các đường vi phạm.

Setup WNS và Hold WNS không âm, đồng thời TNS bằng 0, cho thấy hai thiết kế đáp ứng các kiểm tra setup và hold đã thực hiện tại 50 MHz.

Fmax của báo cáo tham chiếu là giới hạn thanh ghi – thanh ghi do lệnh report_clock_min_period không xét đường qua I/O. Đây không phải tần số đo trực tiếp trên chip.

### 31.9. Tính Fmax

```text
Fmax (MHz) = 1000 / period_min (ns)
```

Sử dụng period_min từ báo cáo STA.

Không thay thế period_min bằng phép lấy chu kỳ clock trừ Setup WNS khi phương pháp báo cáo của công cụ không tương đương.

### 31.10. Chạy riêng STA khi cần

Chỉ thực hiện sau khi workspace analysis đã được chương trình full chuẩn bị.

```bash
FULL_ROOT="$(cat "$HOME/fifo_latest_full_reproduction.txt")"
source "$FULL_ROOT/environment/setup_env.sh"
export FIFO_PDK="$PDK_ROOT/sky130A"
```

```bash
cd "$FULL_ROOT/analysis"
bash scripts/run_postroute_sta.sh
```

Chương trình tạo thư mục STA mới và hiển thị OUTPUT ở cuối.

Đây là bước tùy chọn để khảo sát riêng STA.

Không bắt buộc chạy lại nếu chương trình full đã hoàn thành.

---

## 32. Bài thực hành 20 – Mô phỏng mức cổng Streaming

### 32.1. Mục đích

Tạo dữ liệu hoạt động chuyển mạch phục vụ ước lượng công suất.

### 32.2. Chương trình sử dụng

```text
scripts/run_power_streaming.sh
tb/tb_fifo_power.sv
```

### 32.3. File đầu vào

- Gate-level netlist của FIFO A.
- Gate-level netlist của FIFO B.
- Mô hình Verilog standard cell.
- Testbench công suất.

### 32.4. Theo dõi quá trình

Terminal hiển thị:

```text
STEP 11 - GATE-LEVEL STREAMING SIMULATION
```

Chương trình thực hiện biên dịch và mô phỏng lần lượt A/B.

Kết quả dự kiến:

```text
POWER_WORKLOAD_PASS
A/B STREAMING SIMULATION PASSED
STREAMING_REPRODUCTION_PASS
```

### 32.5. Xem kết quả

```bash
cat "$FULL_ROOT/reproduction_summary/power/A_streaming.txt"
```

```bash
cat "$FULL_ROOT/reproduction_summary/power/B_streaming.txt"
```

### 32.6. Xác định thư mục VCD mới

```bash
STREAM_DIR="$(sed -n 's/^OUTPUT: //p' \
"$FULL_ROOT/logs/power_streaming.log" | tail -n 1)"
```

```bash
echo "$STREAM_DIR"
ls -lh "$STREAM_DIR"
```

Các file chính:

```text
A_streaming.vcd
B_streaming.vcd
A_streaming.txt
B_streaming.txt
```

### 32.7. Quan sát dạng sóng mức cổng

```bash
gtkwave "$STREAM_DIR/A_streaming.vcd" &
```

```bash
gtkwave "$STREAM_DIR/B_streaming.vcd" &
```

Dạng sóng này được tạo từ gate-level netlist, khác với dạng sóng mô phỏng RTL ở các bài thực hành trước.

### 32.8. Điều kiện tham chiếu

- Clock: 50 MHz.
- Workload: Streaming.
- Số chu kỳ khảo sát: 10.000.
- Mô hình: Gate-level zero-delay VCD.

### 32.9. Chạy riêng mô phỏng mức cổng khi cần

Sau khi workspace analysis đã được chuẩn bị:

```bash
FULL_ROOT="$(cat "$HOME/fifo_latest_full_reproduction.txt")"
source "$FULL_ROOT/environment/setup_env.sh"
export FIFO_PDK="$PDK_ROOT/sky130A"
cd "$FULL_ROOT/analysis"
bash scripts/run_power_streaming.sh
```

Ghi lại đường dẫn OUTPUT của lần chạy mới nếu muốn sử dụng VCD này cho phân tích công suất riêng.

---

## 33. Bài thực hành 21 – Phân tích công suất

### 33.1. Mục đích

Ước lượng công suất tiêu thụ của hai kiến trúc trong cùng điều kiện hoạt động.

### 33.2. Chương trình sử dụng

```text
scripts/run_power_analysis.sh
scripts/analyze_power_streaming.tcl
```

### 33.3. Dữ liệu đầu vào

- VCD từ mô phỏng mức cổng.
- Liberty.
- Dữ liệu vật lý.
- SPEF danh định.

### 33.4. Theo dõi quá trình

Terminal hiển thị:

```text
STEP 12 - POWER ANALYSIS
```

Chương trình chuẩn hóa mốc thời gian VCD về 0, giữ nguyên khoảng cách giữa các sự kiện và thực hiện phân tích công suất cho từng kiến trúc.

Kết quả:

```text
POWER_REPORT_COMPLETED
POWER_REPRODUCTION_PASS
```

### 33.5. Xem báo cáo

```bash
less "$FULL_ROOT/reproduction_summary/power/A_power.txt"
```

```bash
less "$FULL_ROOT/reproduction_summary/power/B_power.txt"
```

### 33.6. Trích xuất thông tin

```bash
grep -H -E '^Total|Annotated' \
"$FULL_ROOT"/reproduction_summary/power/*_power.txt
```

### 33.7. Điều kiện đánh giá

| Thông số | Giá trị |
|---|---|
| Process | TT |
| Voltage | 1.80 V |
| Temperature | 25°C |
| Clock | 50 MHz |
| Workload | Streaming |
| Số chu kỳ | 10000 |
| Activity | Gate-level zero-delay VCD |
| Parasitics | Nominal SPEF |

### 33.8. Kết quả tham chiếu

| Kiến trúc | Total power (mW) |
|---|---:|
| FIFO A | 0.7157553 |
| FIFO B | 0.7122506 |

FIFO B giảm khoảng 0,49% công suất so với FIFO A trong điều kiện khảo sát.

### 33.9. Chạy riêng phân tích công suất khi cần

```bash
FULL_ROOT="$(cat "$HOME/fifo_latest_full_reproduction.txt")"
source "$FULL_ROOT/environment/setup_env.sh"
export FIFO_PDK="$PDK_ROOT/sky130A"
cd "$FULL_ROOT/analysis"
```

Sử dụng thư mục VCD hợp lệ đã xác định:

```bash
bash scripts/run_power_analysis.sh "$STREAM_DIR"
```

Nếu vừa chạy một lần mô phỏng Streaming riêng, cần cập nhật STREAM_DIR theo OUTPUT của lần chạy đó.

Không sử dụng nhầm dữ liệu VCD của lần thực nghiệm khác.

### 33.10. Giới hạn

Công suất là giá trị ước lượng bằng công cụ EDA.

Không phải công suất đo trực tiếp trên chip thực tế.

Kết quả phụ thuộc vào workload, thư viện, điều kiện PVT và mô hình chuyển mạch.

---

## 34. Theo dõi công đoạn 13 – Kiểm tra tính toàn vẹn

Terminal hiển thị:

```text
STEP 13 - INPUT INTEGRITY CHECK
```

Chương trình kiểm tra SHA-256 của dữ liệu vật lý và mã nguồn RTL.

Kết quả:

```text
PHYSICAL_INPUT_INTEGRITY_PASS
```

Đọc nhật ký:

```bash
less "$FULL_ROOT/logs/physical_integrity.log"
```

Các file được kiểm tra cần hiển thị OK.

Mục đích là xác nhận dữ liệu phân tích không bị thay đổi ngoài dự kiến trong quá trình thực nghiệm.

---

## 35. Bài thực hành 22 – So sánh PPA

### 35.1. Mục đích

Đánh giá sự khác biệt giữa hai kiến trúc FIFO.

PPA gồm:

- Power: Công suất.
- Performance: Hiệu năng.
- Area: Diện tích.

### 35.2. Nguồn dữ liệu

| Metric | Nguồn |
|---|---|
| Synthesis cells | Báo cáo Yosys |
| Mapped area | Báo cáo Yosys |
| Fmax | Báo cáo STA |
| Total power | Báo cáo Power Analysis |

### 35.3. Mở báo cáo mới

```bash
cat "$FULL_ROOT/reproduction_summary/REPRODUCTION_RESULTS.md"
```

Chỉ thực hiện sau khi chương trình hoàn thành bước đối chiếu cuối cùng.

### 35.4. Bảng tham chiếu

| Metric | FIFO A | FIFO B | Mức giảm của B |
|---|---:|---:|---:|
| Synthesis cells | 600 | 573 | 4.50% |
| Mapped area (µm²) | 7130.5888 | 6904.1216 | 3.18% |
| Fmax thanh ghi – thanh ghi (MHz) | 352.34 | 331.60 | 5.89% |
| Total power (mW) | 0.7157553 | 0.7122506 | 0.49% |

### 35.5. Công thức so sánh

```text
Mức giảm (%) = (A - B) / A × 100
```

Giá trị dương thể hiện metric của FIFO B thấp hơn FIFO A.

### 35.6. Nhận xét

FIFO B có số lượng cell và mapped area thấp hơn FIFO A.

FIFO B có công suất streaming gần tương đương FIFO A. Fmax thanh ghi – thanh ghi của B thấp hơn A tại cấu hình tham chiếu; khi xét I/O thì thứ tự thay đổi. Khảo sát A07 cho thấy các khoảng công suất và tần số giới hạn có phần chồng lấp.

Không kết luận FIFO B tốt hơn FIFO A về mọi mặt.

### 35.7. Lưu ý về chương trình compare_ppa_ab.py

Chương trình scripts/compare_ppa_ab.py khảo sát các chỉ tiêu vật lý từ những thư mục PHYS_A_50MHZ và PHYS_B_50MHZ cố định trong repository chứa script.

Chương trình này không thực hiện so sánh công suất Streaming mới.

Không sử dụng riêng chương trình này để xác nhận bảng PPA tái lập cuối cùng.

Đối với lần thực nghiệm mới, sử dụng báo cáo do scripts/check_reproduced_results.py tạo trong workspace hiện tại.

---

## 36. Bài thực hành 23 – Đối chiếu tự động 22 chỉ tiêu

### 36.1. Chương trình sử dụng

```text
scripts/check_reproduced_results.py
```

### 36.2. Theo dõi quá trình

Terminal hiển thị:

```text
STEP 14 - REPRODUCTION VALIDATION
```

Chương trình đọc các báo cáo vừa được tạo và so sánh với số liệu tham chiếu.

### 36.3. Xem nhật ký đối chiếu

```bash
cat "$FULL_ROOT/reproduction_summary/reproduction_validation.log"
```

### 36.4. Các chỉ tiêu tham chiếu

| Metric | FIFO A | FIFO B |
|---|---:|---:|
| Cells | 600 | 573 |
| Area | 7130.5888 | 6904.1216 |
| Fmax thanh ghi – thanh ghi (MHz) | 352.34 | 331.60 |
| Power | 0.7157553 | 0.7122506 |
| Setup WNS | 13.380897 | 13.414628 |
| Hold WNS | 0.340383 | 0.301747 |
| Setup TNS | 0 | 0 |
| Hold TNS | 0 | 0 |
| DRC | 0 | 0 |
| LVS | 0 | 0 |
| Clock fanout | 6 | 6 |

Mỗi kiến trúc có 11 chỉ tiêu.

Tổng cộng có 22 chỉ tiêu đối chiếu.

### 36.5. Đếm số chỉ tiêu MATCH

```bash
grep -c '| MATCH |' \
"$FULL_ROOT/reproduction_summary/REPRODUCTION_RESULTS.md"
```

Kết quả dự kiến:

```text
22
```

### 36.6. Kiểm tra riêng khi cần

```bash
python3 "$FULL_ROOT/check_reproduced_results.py" \
"$FULL_ROOT/reproduction_summary"
```

Lệnh sử dụng bản chương trình kiểm tra được chuẩn bị cho workspace hiện tại.

Kết quả dự kiến:

```text
FUNCTIONAL_EVIDENCE_PASS
REPRODUCTION_VALIDATION_PASS
```

MATCH được xác định theo giá trị tham chiếu và sai số cho phép của từng metric.

MATCH đối với clock fanout nghĩa là số vi phạm khớp tham chiếu, không có nghĩa là vi phạm đã được loại bỏ.

---

## 37. Xác nhận toàn bộ quy trình hoàn thành

### 37.1. Kết quả cuối cùng

Terminal thực hiện chương trình full cần hiển thị:

```text
AUTOMATIC REPRODUCTION COMPLETED
FULL_RTL_TO_GDSII_REPRODUCTION_PASS
FIFO_AB_COMPLETE
Command completed successfully.
```

### 37.2. Kiểm tra nhật ký

```bash
tail -n 60 "$FULL_ROOT/logs/full_reproduction.log"
```

```bash
grep '^FULL_RTL_TO_GDSII_REPRODUCTION_PASS$' \
"$FULL_ROOT/logs/full_reproduction.log"
```

### 37.3. Xem toàn bộ thông báo kiểm tra

```bash
grep -E 'PASS|FAIL|ERROR' \
"$FULL_ROOT/logs/full_reproduction.log"
```

Đọc các thông báo trong ngữ cảnh của từng công đoạn.

Không đánh giá chỉ dựa trên việc một dòng có chứa từ PASS.

### 37.4. Kiểm tra báo cáo cuối

```bash
cat "$FULL_ROOT/reproduction_summary/REPRODUCTION_RESULTS.md"
```

Báo cáo phải chứa kết quả đối chiếu và trạng thái REPRODUCTION_VALIDATION_PASS.

---

## 38. Phân biệt kết quả mới và kết quả tham chiếu

### 38.1. Kết quả tham chiếu

Được lưu trong repository GitHub:

```text
results/reproduction_summary/
```

Đây là dữ liệu đã được công bố để đối chiếu.

### 38.2. Kết quả tái lập mới

Được lưu tại:

```text
$FULL_ROOT/reproduction_summary/
```

Đây là dữ liệu được tạo trên máy người thực hiện.

### 38.3. Nguyên tắc xác nhận

Không sử dụng báo cáo tham chiếu để thay thế cho báo cáo mới.

Không sử dụng file GDSII có sẵn trên GitHub để chứng minh đã chạy thành công quy trình RTL đến GDSII.

Không sửa số liệu báo cáo hoặc checksum để ép kết quả MATCH.

---

## 39. Sử dụng chương trình demo

Sau khi hoàn thành các bài thực hành, có thể khảo sát chương trình demo:

```bash
cd ~/datn-a4-t01
bash demo/run_demo.sh
```

Chương trình cung cấp các chức năng kiểm tra môi trường, kiểm chứng, mở waveform, mở layout, xem PPA và trình diễn dự phòng.

Tham khảo:

[Hướng dẫn chương trình demo](../demo/README.md)

Các chức năng demo có thể sử dụng minh chứng đã lưu trong repository.

Để quan sát layout mới của lần tái lập hiện tại, sử dụng:

```bash
bash fifo.sh view
```

Demo dự phòng không thay thế quy trình tái lập đầy đủ.

---

## 40. Xử lý lỗi thường gặp

### 40.1. Không tìm thấy chương trình

```bash
pwd
ls -lh fifo.sh
git branch --show-current
```

Quay lại thư mục repository:

```bash
cd ~/datn-a4-t01
```

### 40.2. Môi trường không đạt

```bash
bash fifo.sh check
```

Tham khảo tài liệu EDA_ENVIRONMENT.md để xử lý lỗi cụ thể.

### 40.3. Không tìm thấy workspace

```bash
ls -lh "$HOME/fifo_latest_full_reproduction.txt"
```

File này chỉ được tạo khi chương trình full bắt đầu.

### 40.4. Không tìm thấy GDSII

```bash
tail -n 100 "$FULL_ROOT/logs/full_reproduction.log"
```

Kiểm tra FIFO A và FIFO B đã hoàn thành hay chưa.

### 40.5. OpenLane gặp lỗi

```bash
ls -lt "$FULL_ROOT/logs/"
```

Mở nhật ký tương ứng với kiến trúc bị lỗi.

Kiểm tra Docker, PDK, phiên bản công cụ và dung lượng ổ đĩa.

### 40.6. STA gặp lỗi

```bash
tail -n 100 "$FULL_ROOT/logs/postroute_sta.log"
```

Kiểm tra sự tồn tại của DEF, SDC, SPEF và Liberty.

### 40.7. Streaming gặp lỗi

```bash
tail -n 100 "$FULL_ROOT/logs/power_streaming.log"
```

Kiểm tra gate-level netlist, mô hình standard cell và testbench.

### 40.8. Power Analysis gặp lỗi

```bash
tail -n 100 "$FULL_ROOT/logs/power_analysis.log"
```

Kiểm tra VCD, workload, Liberty và dữ liệu vật lý.

### 40.9. Kết quả PPA không khớp

```bash
cat "$FULL_ROOT/reproduction_summary/reproduction_validation.log"
```

Kiểm tra:

- Commit mã nguồn.
- Phiên bản OpenLane.
- Docker image ID.
- PDK revision.
- Cấu hình A/B.
- Điều kiện phân tích.
- Metric không khớp.

Không sửa giá trị tham chiếu chỉ để nhận PASS.

### 40.10. Không mở được giao diện đồ họa

```bash
command -v gtkwave
command -v klayout
echo "$DISPLAY"
echo "$WAYLAND_DISPLAY"
```

Nếu không có môi trường đồ họa, vẫn có thể kiểm tra báo cáo bằng Terminal.

### 40.11. Chạy lại sau khi khắc phục lỗi

```bash
cd ~/datn-a4-t01
bash fifo.sh full
```

Chương trình tạo workspace mới.

Các workspace trước được giữ lại để phục vụ kiểm tra nguyên nhân lỗi.

---

## 41. Lưu minh chứng thực nghiệm

Sau khi hoàn thành, người thực hiện cần lưu lại:

- Commit mã nguồn.
- Thông tin môi trường.
- Nhật ký tái lập.
- Báo cáo tổng hợp.
- Báo cáo STA.
- Báo cáo công suất.
- Báo cáo DRC và LVS.
- Layout GDSII A/B.
- Báo cáo đối chiếu 22 metric.

Xác định thư mục cần lưu:

```bash
echo "$FULL_ROOT"
```

```bash
ls -lh "$FULL_ROOT/reproduction_summary/"
```

Có thể nén toàn bộ workspace bằng công cụ tar nếu cần chuyển minh chứng sang máy khác.

Cần kiểm tra dung lượng trước vì workspace có thể chứa nhiều file trung gian lớn.

Không bắt buộc đưa toàn bộ workspace lên GitHub.

---

## 42. Tiêu chí hoàn thành

- [ ] Tải đúng repository và nhánh.
- [ ] Kiểm tra môi trường đạt.
- [ ] Kiểm tra SHA-256 mã nguồn đạt.
- [ ] Kiểm chứng chức năng FIFO A đạt.
- [ ] Kiểm chứng chức năng FIFO B đạt.
- [ ] T16 đạt 16/16.
- [ ] T17 đạt 8/8.
- [ ] Tổng hợp logic A/B hoàn thành.
- [ ] Floorplan hoàn thành.
- [ ] Placement hoàn thành.
- [ ] CTS hoàn thành.
- [ ] Routing hoàn thành.
- [ ] GDSII A được tạo mới.
- [ ] GDSII B được tạo mới.
- [ ] DRC bằng 0.
- [ ] LVS errors bằng 0.
- [ ] STA setup và hold đạt tại 50 MHz.
- [ ] Streaming workload đạt.
- [ ] Báo cáo công suất A/B được tạo.
- [ ] Đối chiếu 22/22 metric MATCH.
- [ ] Ghi nhận các vi phạm clock fanout.
- [ ] FULL_RTL_TO_GDSII_REPRODUCTION_PASS.
- [ ] FIFO_AB_COMPLETE.
- [ ] Lưu minh chứng của lần chạy hiện tại.

---

## 43. Giới hạn và phạm vi xác nhận

Quy trình được xây dựng nhằm tăng khả năng tái lập kết quả thiết kế FIFO IP trên môi trường EDA mã nguồn mở.

Các kết quả tham chiếu đã được kiểm nghiệm trên môi trường Ubuntu/WSL của tác giả, bao gồm thực nghiệm từ bản clone sạch của repository.

Việc cài đặt và tái lập từ đầu trên một máy tính vật lý độc lập cần được xác nhận bằng kết quả thực nghiệm của chính máy đó.

Hai kiến trúc còn 6 vi phạm clock fanout mỗi thiết kế.

Công suất là giá trị ước lượng trong điều kiện workload đã khảo sát.

Fmax trong bộ chỉ tiêu tham chiếu là giới hạn thanh ghi – thanh ghi. Đã bổ sung phân tích I/O và chín tổ hợp PVT/RC trong các hồ sơ A05–A08.

T17 là kiểm chứng tương đương bằng mô phỏng; B01 bổ sung phép chứng minh hình thức bằng Yosys tại cấu hình 16 × 8 bit.

Bốn lần kiểm nghiệm A11 đều thực hiện trên cùng một máy tính, đạt 88/88 lượt đối chiếu; không đồng nghĩa với việc mỗi lần chạy chương trình chính lặp lại mọi thực nghiệm bổ sung.

Các kết quả hiện có không xác nhận thiết kế đã sẵn sàng chế tạo.

---

## 44. Tóm tắt các lệnh thực hành

Sau khi hoàn thành cài đặt môi trường:

```bash
cd ~/datn-a4-t01
bash fifo.sh check
```

Mô phỏng riêng FIFO A:

```bash
SEED=1 RANDOM_CYCLES=300 bash scripts/run_sim_a.sh
```

Mô phỏng riêng FIFO B:

```bash
SEED=1 RANDOM_CYCLES=300 bash scripts/run_sim_b.sh
```

Kiểm chứng T16:

```bash
python3 scripts/run_t16_parameter_matrix.py
```

Kiểm chứng T17:

```bash
python3 scripts/run_t17_equivalence_matrix.py
```

Tái lập toàn bộ đồ án:

```bash
bash fifo.sh full
```

Mở layout mới:

```bash
bash fifo.sh view
```

Xem báo cáo mới:

```bash
FULL_ROOT="$(cat "$HOME/fifo_latest_full_reproduction.txt")"
cat "$FULL_ROOT/reproduction_summary/REPRODUCTION_RESULTS.md"
```

Các lệnh mô phỏng và kiểm chứng riêng phục vụ học tập từng công đoạn.

Lệnh full đã bao gồm các công đoạn kiểm chứng và triển khai cần thiết, do đó không bắt buộc chạy lại tất cả các lệnh riêng nếu chỉ muốn tái lập tự động.

---

## 45. Tài liệu liên quan

- [Trang chủ đồ án](../README.md)
- [Hướng dẫn bắt đầu](../BAT_DAU.md)
- [Hướng dẫn cài đặt môi trường EDA](EDA_ENVIRONMENT.md)
- [Chương trình demo](../demo/README.md)
- [Kịch bản bảo vệ](../demo/DEFENSE_RUNBOOK.md)
- [Phương án dự phòng](../demo/FALLBACK.md)
- [Chương trình điều khiển](../fifo.sh)
- [Chương trình tái lập toàn bộ](../scripts/run_rtl2gds_ab.sh)
- [Chương trình triển khai OpenLane](../scripts/run_fifo_openlane.sh)
- [Chương trình đối chiếu](../scripts/check_reproduced_results.py)
- [Kết quả tham chiếu](../results/reproduction_summary/REPRODUCTION_RESULTS.md)
- [Minh chứng kiểm nghiệm clone sạch](../results/reproduction_summary/github_final_validation/README.md)

---

**KẾT THÚC HƯỚNG DẪN THỰC HÀNH RTL ĐẾN GDSII**
