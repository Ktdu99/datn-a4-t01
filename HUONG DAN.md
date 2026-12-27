# HƯỚNG DẪN XEM VÀ KIỂM TRA ĐỒ ÁN FIFO

> Các bảng tham chiếu và chương trình thực thi chính giữ nguyên định nghĩa chỉ tiêu: nhãn Fmax trong đầu ra cũ là Fmax thanh ghi – thanh ghi; công suất tham chiếu là chế độ đọc và ghi liên tục. Các thử nghiệm bổ sung được lưu riêng tại [tổng hợp kết quả cập nhật](docs/KET_QUA_TONG_HOP.md).


## 1. Giới thiệu

Đề tài: Thiết kế và đánh giá IP số từ RTL đến GDSII bằng quy trình EDA mã nguồn mở.

Repository: datn-a4-t01.

Nhánh: feature/fifo-ip.

Hai kiến trúc được nghiên cứu:

- FIFO A: Count-based.
- FIFO B: Extended-pointer.

Cấu hình thực nghiệm chính:

| Thông số | Giá trị |
|---|---|
| Data width | 8 bit |
| FIFO depth | 16 |
| Clock mục tiêu | 50 MHz |
| Chu kỳ clock | 20 ns |
| PDK | SKY130A |
| Standard-cell library | sky130_fd_sc_hd |
| Synthesis strategy | AREA 0 |

## 2. Hướng dẫn lựa chọn tài liệu

| Nhu cầu | Tài liệu |
|---|---|
| Xem tổng quan đồ án | [README.md](README.md) |
| Bắt đầu trên máy tính mới | [BAT_DAU.md](BAT_DAU.md) |
| Cài đặt môi trường | [EDA_ENVIRONMENT.md](docs/EDA_ENVIRONMENT.md) |
| Tái lập toàn bộ đồ án | [RTL_TO_GDSII_REPRODUCTION.md](docs/RTL_TO_GDSII_REPRODUCTION.md) |
| Chạy chương trình demo | [demo/README.md](demo/README.md) |
| Tổng kết kỹ thuật | [Chặng 11](docs/chang11_finalization.md) |
| Kiểm tra minh chứng | [EVIDENCE_LEDGER.md](EVIDENCE_LEDGER.md) |

## 3. Mã nguồn thiết kế

| File | Chức năng |
|---|---|
| rtl/sync_fifo_count.v | RTL FIFO A |
| rtl/sync_fifo_pointer.v | RTL FIFO B |
| tb/tb_sync_fifo_count.sv | Testbench FIFO A |
| tb/tb_sync_fifo_pointer.sv | Testbench FIFO B |
| tb/tb_fifo_equivalence.sv | Kiểm chứng tương đương A/B |
| tb/tb_fifo_power.sv | Workload phân tích công suất |

### Kiến trúc FIFO A

![FIFO A](docs/figures/fifo_a_architecture.svg)

### Kiến trúc FIFO B

![FIFO B](docs/figures/fifo_b_architecture.svg)

## 4. Quy trình triển khai

![RTL to GDSII](docs/figures/asic_rtl_to_gdsii_flow.svg)

Quy trình gồm:

1. Đặc tả thiết kế.
2. Thiết kế RTL.
3. Kiểm chứng chức năng.
4. Synthesis.
5. Floorplan.
6. Placement.
7. Clock Tree Synthesis.
8. Routing.
9. Xuất GDSII.
10. Physical verification.
11. Phân tích STA.
12. Phân tích công suất.
13. So sánh PPA.

## 5. Chương trình demo

Sau khi chuẩn bị môi trường theo BAT_DAU.md,
chạy lệnh tại thư mục gốc repository:

```bash
bash demo/run_demo.sh
```

Các chức năng:

| Mục | Nội dung |
|---:|---|
| 1 | Kiểm tra môi trường |
| 2 | Kiểm chứng chức năng A/B |
| 3 | Xem waveform |
| 4 | Xem layout FIFO A |
| 5 | Xem layout FIFO B |
| 6 | Mở đồng thời layout A/B |
| 7 | So sánh PPA |
| 8 | Demo dự phòng |
| 9 | Kiểm tra tự động cơ bản |
| 10 | Xem thông tin và đặc tả |
| 11 | So sánh kiến trúc |
| 12 | Kiểm chứng T16 |
| 13 | Kiểm chứng T17 |
| 14 | Xem kết quả physical và STA |
| 15 | Kiểm tra tự động mở rộng |
| 0 | Thoát |

Kiểm tra tự động cơ bản:

```bash
bash demo/run_demo.sh --quick
```

Kết quả kỳ vọng:

```text
AUTOMATIC_CHECKS_PASS
```

Kiểm tra tự động mở rộng:

```bash
bash demo/run_demo.sh --full
```

Kết quả kỳ vọng:

```text
EXTENDED_CHECKS_PASS
```

Chương trình demo sử dụng kết hợp mô phỏng trực tiếp,
kết quả layout đã lưu và báo cáo tham chiếu.

Demo không thực hiện lại toàn bộ quy trình RTL đến GDSII.

## 6. Tái lập đồ án trên máy tính độc lập

Thực hiện theo thứ tự trong BAT_DAU.md.

Các lệnh điều phối chính:

| Lệnh | Chức năng |
|---|---|
| bash fifo.sh install | Cài đặt công cụ cơ bản |
| bash fifo.sh gui | Cài đặt công cụ giao diện |
| bash fifo.sh setup | Chuẩn bị môi trường EDA |
| bash fifo.sh check | Kiểm tra môi trường |
| bash fifo.sh quick | Kiểm chứng nhanh A/B |
| bash fifo.sh rtl | Kiểm chứng RTL, T16 và T17 |
| bash fifo.sh full | Tái lập toàn bộ RTL đến GDSII |
| bash fifo.sh view | Xem kết quả tái lập |
| bash fifo.sh info | Xem thông tin cấu hình |

Đọc hướng dẫn cài đặt Docker và các điều kiện cần thiết
trong docs/EDA_ENVIRONMENT.md trước khi chạy.

Kết quả kỳ vọng khi tái lập toàn bộ thành công:

```text
FULL_RTL_TO_GDSII_REPRODUCTION_PASS
FIFO_AB_COMPLETE
```

## 7. Kết quả kiểm chứng chức năng

| Nội dung | Kết quả tham chiếu |
|---|---|
| Regression A/B | 12/12 PASS |
| T16 | 16/16 PASS |
| T17 | 8/8 PASS |
| Tổng số phép kiểm tra T16 và T17 | 365809 |
| Số lỗi T16 và T17 | 0 |

Báo cáo:

[Kiểm tra và đối chiếu kết quả T16/T17](results/verification_summary/T16_T17_INDEPENDENT_AUDIT.md)

### Waveform FIFO A

![Waveform A](docs/figures/fifo_a_waveform.png)

### Waveform FIFO B

![Waveform B](docs/figures/fifo_b_waveform.png)

## 8. Kết quả triển khai vật lý

| Chỉ tiêu | FIFO A | FIFO B |
|---|---|---|
| GDSII | Có | Có |
| DRC violations | 0 | 0 |
| LVS errors | 0 | 0 |
| Antenna violations | 0 | 0 |
| Clock max-fanout violations | 6 | 6 |

Các vi phạm clock max-fanout được ghi nhận
dưới dạng ngoại lệ QoR.

### Layout FIFO A

![Layout A](docs/figures/fifo_a_layout.png)

### Layout FIFO B

![Layout B](docs/figures/fifo_b_layout.png)

File GDSII:

- [FIFO A](results/physical_a/PHYS_A_50MHZ/final/gds/sync_fifo_count.gds).
- [FIFO B](results/physical_b/PHYS_B_50MHZ/final/gds/sync_fifo_pointer.gds).

## 9. Kết quả so sánh PPA

| Chỉ tiêu | FIFO A | FIFO B | Mức giảm B so với A |
|---|---:|---:|---:|
| Mapped area (µm²) | 7130.5888 | 6904.1216 | 3.18% |
| Estimated power (mW) | 0.7157553 | 0.7122506 | 0.49% |
| Fmax thanh ghi – thanh ghi (MHz) | 352.34 | 331.60 | 5.89% |

Giá trị giảm dương nghĩa là FIFO B có chỉ tiêu thấp hơn FIFO A.

FIFO B có lợi thế diện tích cell sau tổng hợp. Công suất streaming gần tương đương. Fmax thanh ghi – thanh ghi cao hơn ở A tại cấu hình tham chiếu, nhưng thứ tự thay đổi khi xét I/O. Khảo sát A07 chưa cho thấy ưu thế tổng thể rõ ràng về tần số và công suất.

Xem [tổng hợp các kết quả A05–A11 và B01–B03](docs/KET_QUA_TONG_HOP.md).

Điều kiện phân tích STA và power:
TT, 25°C, 1.8 V, clock mục tiêu 50 MHz.

Power sử dụng workload streaming 10000 chu kỳ,
gate-level zero-delay VCD và nominal SPEF.

## 10. Danh sách báo cáo kỹ thuật

- [Verification](results/verification_summary/verification_summary.md).
- [Physical](results/physical_summary/physical_comparison.md).
- [STA](results/sta_summary/sta_comparison.md).
- [Power](results/power_summary/power_comparison.md).
- [PPA](results/ppa_summary/ppa_comparison.md).
- [Reproduction](results/reproduction_summary/REPRODUCTION_RESULTS.md).
- [Danh mục minh chứng](EVIDENCE_LEDGER.md).

## 11. Giới hạn của kết quả

- T17 là kiểm chứng bằng mô phỏng; B01 đã bổ sung chứng minh hình thức tại cấu hình 16 × 8 bit.
- Đã kiểm tra setup/hold trong chín tổ hợp PVT/RC tại 50 MHz; chưa xác nhận signoff đầy đủ.
- Power là công suất ước lượng, không phải đo trên silicon.
- Mỗi kiến trúc còn 6 vi phạm clock max-fanout.
- Kết quả GDSII không đồng nghĩa với chip đã được chế tạo.
- Bốn lần kiểm nghiệm trên cùng máy phát triển đạt 22/22 chỉ tiêu mỗi lần, tương ứng 88/88 lượt đối chiếu.
- Chưa xác nhận tái lập trên một máy vật lý độc lập.

## 12. Kiểm tra phiên bản

```bash
git branch --show-current
git log -1 --oneline
git status --short
sha256sum -c reproducibility/input.sha256
```

Kết thúc hướng dẫn.
