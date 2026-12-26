# Kết quả kiểm nghiệm bổ sung STA - A05 và A06

## 1. Mục đích

Bổ sung phân tích Fmax có xét đường qua cổng
và xác định đường tới hạn thanh ghi–thanh ghi
theo nhận xét của giảng viên hướng dẫn.

Commit dữ liệu tham chiếu:

7c6c9fdfceadf814899c78b295306e0946a2b05b

## 2. Điều kiện phân tích

- Công nghệ SKY130A.
- Thư viện sky130_fd_sc_hd.
- FIFO 16 phần tử, độ rộng 8 bit.
- PVT: TT, 25 °C, 1.80 V.
- SPEF danh định.
- Clock uncertainty: 0.25 ns.
- Giữ nguyên dữ liệu triển khai vật lý.

## 3. Kết quả A05

| Phương pháp | FIFO A (MHz) | FIFO B (MHz) |
|---|---:|---:|
| Fmax thanh ghi–thanh ghi | 352.34 | 331.60 |
| Fmax có I/O cố định 4 ns | 151.08 | 151.85 |
| Fmax có I/O bằng 20% chu kỳ | 305.44 | 309.41 |

### Kiểm nghiệm I/O bằng 20% chu kỳ

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Chu kỳ không đạt (ns) | 3.273682 | 3.231689 |
| Chu kỳ đạt (ns) | 3.273926 | 3.231934 |
| Setup WNS (ns) | 0.000036637 | 0.000174083 |
| Hold WNS (ns) | 0.316479019 | 0.282894383 |
| Setup và hold | PASS | PASS |

Giá trị Fmax là kết quả ước lượng STA trong
điều kiện ràng buộc đã khảo sát, không phải
tần số đo trên chip thực tế.

## 4. Kết quả A06

| Chỉ tiêu | FIFO A | FIFO B |
|---|---|---|
| Startpoint | _1045_ | _983_ |
| Endpoint | _1046_ | _879_ |
| Tín hiệu bắt đầu | data_count[3] | read_pointer[0] |
| Thanh ghi kết thúc | data_count[4] | Thanh ghi rd_data[6] |
| Data arrival time (ns) | 2.978344 | 3.154650 |
| Data required time (ns) | 20.140215 | 20.138968 |
| Setup slack (ns) | 17.161873 | 16.984318 |

FIFO A có đường tới hạn thanh ghi–thanh ghi
nằm trong logic cập nhật bộ đếm.

FIFO B có đường tới hạn thanh ghi–thanh ghi
nằm trong mạng phân phối tín hiệu con trỏ đọc
và logic lựa chọn dữ liệu đọc.

## 5. Minh chứng

- A_baseline_sta.log, B_baseline_sta.log:
  STA gốc.
- A_extended_sta.log, B_extended_sta.log:
  STA có xét cổng và đường thanh ghi–thanh ghi.
- critical_path_mapping.txt:
  Đối chiếu instance với netlist.
- sweep_20pct/sweep_results.csv:
  Toàn bộ kết quả quét chu kỳ clock.
- sweep_20pct/sweep_summary.txt:
  Kết quả cuối cùng.
- sweep_20pct/trial_logs/:
  SDC và log của từng lượt phân tích.
- input.sha256:
  Mã kiểm tra dữ liệu đầu vào.
- environment.txt:
  Cấu hình môi trường thực nghiệm.

## 6. Kết luận

Thứ tự Fmax của hai kiến trúc phụ thuộc vào
phạm vi đường thời gian và điều kiện ràng buộc
I/O.

Các kết quả không đủ cơ sở để khẳng định
một kiến trúc luôn có ưu thế về tần số hoạt động
trong mọi điều kiện triển khai.
