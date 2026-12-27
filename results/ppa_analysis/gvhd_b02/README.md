# GVHD B02 – Khảo sát diện tích FIFO theo độ sâu bộ nhớ

## Điều kiện thực nghiệm

- Độ rộng dữ liệu: 8 bit.
- Độ sâu FIFO: 8, 16 và 32 phần tử.
- Công nghệ: SKY130A.
- Thư viện cell chuẩn: sky130_fd_sc_hd.
- Chiến lược tổng hợp: AREA 0.
- Chu kỳ clock: 20 ns.
- Tần số mục tiêu: 50 MHz.
- Phiên bản OpenLane và PDK được cố định.

Đã thực hiện sáu lượt tổng hợp logic.

## Công thức số bit trạng thái quản lý

Với D = 2^n:

- FIFO A sử dụng bộ đếm: 3n + 1 bit quản lý.
- FIFO B sử dụng con trỏ mở rộng: 2n + 2 bit quản lý.
- Số bit quản lý giảm: n - 1.

## Kết quả tổng hợp

| Độ sâu | Flip-flop A | Flip-flop B | Cell A | Cell B | Diện tích A (µm²) | Diện tích B (µm²) | Mức giảm diện tích |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8 | 84 | 82 | 336 | 329 | 3972.5600 | 3907.4976 | 1.64% |
| 16 | 151 | 148 | 600 | 573 | 7130.5888 | 6904.1216 | 3.18% |
| 32 | 282 | 278 | 1170 | 1098 | 13467.9168 | 13065.0304 | 2.99% |

## Kiểm tra kết quả

- Số lượt tổng hợp: 6/6 hoàn thành.
- Đối chiếu netlist và báo cáo thống kê: 6/6 trùng khớp (MATCH).
- Đối chiếu số flip-flop dự đoán và thực tế: 6/6 trùng khớp (MATCH).
- Đối chiếu số cell và diện tích cấu hình tham chiếu D16: MATCH.
- Dữ liệu mã nguồn gốc: không thay đổi.

## Nhận xét

FIFO B giảm diện tích cell sau ánh xạ tại cả ba độ sâu đã khảo sát.

Mức giảm diện tích tuyệt đối tăng theo độ sâu.

Tỷ lệ giảm diện tích không giảm đơn điệu:
1.64%, 3.18% và 2.99%.

Thực nghiệm chỉ đánh giá kết quả tổng hợp. Không đưa ra kết luận bổ sung về triển khai vật lý hoặc công suất tại độ sâu 8 và 32.

## Minh chứng

Nhật ký tổng hợp gốc, netlist sau ánh xạ, cấu hình, tệp CSV và báo cáo được lưu trong results/gvhd_b02.

## Tái lập thực nghiệm

Sao chép toàn bộ gói minh chứng này sang thư mục làm việc riêng có quyền ghi.

Kiểm tra manifest.sha256 và results/gvhd_b02/source_inputs.sha256.

Chương trình tổng hợp sử dụng môi trường EDA đã cố định phiên bản thông qua $HOME/fifo_latest_full_reproduction.txt.

Chạy:

    python3 scripts/prepare_b02.py
    bash scripts/run_b02_synth.sh 16
    bash scripts/run_b02_synth.sh 8
    bash scripts/run_b02_synth.sh 32
    python3 scripts/collect_b02.py
    python3 scripts/analyze_b02_cells.py
