# HƯỚNG DẪN DEMO ĐỒ ÁN FIFO IP

## 1. Thông tin đề tài

**Tên đề tài:** Thiết kế và đánh giá IP số FIFO từ RTL đến GDSII bằng quy trình EDA mã nguồn mở.

- Sinh viên: Khổng Thị Dung
- Mã sinh viên: 21012374
- Giảng viên hướng dẫn: ThS. Đinh Văn Nam

## 2. Mục tiêu demo

- Kiểm chứng chức năng hai kiến trúc FIFO A/B.
- Quan sát dạng sóng mô phỏng bằng GTKWave.
- Quan sát layout GDSII bằng KLayout.
- So sánh công suất, hiệu năng và diện tích PPA.
- Đảm bảo khả năng tái lập kết quả.

## 3. Cấu hình thiết kế

| Thông số | Giá trị |
|---|---|
| Loại FIFO | Synchronous FIFO |
| DATA_WIDTH | 8 bit |
| DEPTH | 16 phần tử |
| Dung lượng | 128 bit |
| Clock | 50 MHz |
| Chu kỳ | 20 ns |
| PDK | SKY130A |
| Thư viện | sky130_fd_sc_hd |
| FIFO A | Count-based |
| FIFO B | Extended-pointer |

## 4. Cài đặt môi trường

Sử dụng Ubuntu hoặc Ubuntu trên WSL có hỗ trợ giao diện đồ họa.

```bash
sudo apt update
sudo apt install -y git iverilog gtkwave klayout yosys python3
```

Tải dự án về máy:

```bash
git clone --branch feature/fifo-ip https://github.com/Ktdu99/datn-a4-t01.git
cd datn-a4-t01
```

## 5. Kiểm tra môi trường

```bash
bash demo/check_environment.sh
```

Kết quả kỳ vọng:

```text
ENVIRONMENT_CHECK_PASS
```

## 6. Khởi động menu demo

```bash
bash demo/run_demo.sh
```

| Lựa chọn | Chức năng |
|---|---|
| 1 | Kiểm tra môi trường |
| 2 | Kiểm chứng chức năng A/B |
| 3 | Quan sát waveform |
| 4 | Mở layout FIFO A |
| 5 | Mở layout FIFO B |
| 6 | Mở đồng thời hai layout |
| 7 | So sánh PPA |
| 8 | Phương án dự phòng |
| 9 | Kiểm tra tự động |
| 0 | Thoát |

## 7. Demo kiểm chứng chức năng

```bash
SEED=1 RANDOM_CYCLES=300 bash demo/run_demo_verification.sh
```

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Tổng chu kỳ | 466 | 466 |
| Số phép kiểm tra | 1402 | 1402 |
| Số lỗi | 0 | 0 |
| Kết quả | PASS | PASS |

Thông báo kết thúc:

```text
FIFO_AB_DEMO_PASS
```

## 8. Demo dạng sóng

```bash
bash demo/run_demo_waveform.sh
```

| Thời điểm | Trạng thái | Kết quả |
|---|---|---|
| 450 ns | FIFO đầy | Chỉ đọc, overflow = 1 |
| 470 ns | Bình thường | Đọc và ghi đồng thời |
| 950 ns | FIFO rỗng | Chỉ ghi, underflow = 1 |

## 9. Demo layout GDSII

Mở FIFO A:

```bash
bash demo/run_demo_layout.sh A
```

Mở FIFO B:

```bash
bash demo/run_demo_layout.sh B
```

Mở đồng thời hai kiến trúc:

```bash
bash demo/run_demo_layout.sh AB
```

## 10. Demo so sánh PPA

```bash
python3 demo/run_demo_ppa.py
```

| Metric | FIFO A | FIFO B | Mức giảm của B |
|---|---:|---:|---:|
| Synthesis cells | 600 | 573 | 4,50% |
| Mapped area (µm²) | 7130,5888 | 6904,1216 | 3,18% |
| Fmax (MHz) | 352,34 | 331,60 | 5,89% |
| Total power (mW) | 0,7157553 | 0,7122506 | 0,49% |

Công thức tính mức giảm:

Mức giảm (%) = (A − B) / A × 100.

Điều kiện phân tích công suất:

- Tần số 50 MHz.
- Corner TT, nhiệt độ 25°C, điện áp 1,80 V.
- Workload streaming 10.000 chu kỳ.
- Gate-level zero-delay VCD.
- Nominal SPEF.

Nguồn số liệu:

- results/ppa_root_cause/cell_and_timing_comparison.md
- results/sta_summary/sta_comparison.md
- results/power_summary/A_power.txt
- results/power_summary/B_power.txt

## 11. Kết quả kiểm tra vật lý

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Magic DRC violations | 0 | 0 |
| LVS errors | 0 | 0 |
| Antenna violations | 0 | 0 |
| Max fanout violations | 6 | 6 |

Mỗi thiết kế còn 6 vi phạm fanout trên mạng clock,
đã được ghi nhận ngoại lệ.

## 12. Kiểm tra tự động

Khởi động menu và chọn mục 9.

Kết quả kỳ vọng:

```text
AUTOMATIC_CHECKS_PASS
```

## 13. Phương án dự phòng

```bash
bash demo/run_demo_backup.sh
```

Sử dụng ảnh chụp và báo cáo thực nghiệm đã lưu khi
không thể chạy trực tiếp công cụ.

## 14. Phạm vi tái lập

Demo cho phép chạy lại kiểm chứng RTL và đọc các kết quả
thiết kế vật lý đã lưu.

Việc tái tạo toàn bộ GDSII cần môi trường OpenLane,
OpenROAD và PDK SKY130A tương ứng.

## 15. Tài liệu liên quan

- [Kịch bản bảo vệ](DEFENSE_RUNBOOK.md)
- [Layout và PPA](DEMO3_LAYOUT_PPA.md)
- [Phương án dự phòng](FALLBACK.md)
