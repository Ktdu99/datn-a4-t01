# FIFO IP - Kết quả tái lập RTL đến GDSII

## 1. Đối chiếu kết quả gốc và kết quả tái lập

| Kiến trúc | Metric | Gốc | Tái lập | Đánh giá |
|---|---|---:|---:|---|
| A | cells | 600 | 600 | MATCH |
| A | area | 7130.5888 | 7130.5888 | MATCH |
| A | fmax | 352.34 | 352.34 | MATCH |
| A | power | 0.7157553 | 0.7157553 | MATCH |
| A | setup_wns | 13.380896769350827 | 13.3808967694 | MATCH |
| A | hold_wns | 0.34038317572421795 | 0.340383175724 | MATCH |
| A | setup_tns | 0.0 | 0 | MATCH |
| A | hold_tns | 0.0 | 0 | MATCH |
| A | drc | 0 | 0 | MATCH |
| A | lvs | 0 | 0 | MATCH |
| A | fanout | 6 | 6 | MATCH |
| B | cells | 573 | 573 | MATCH |
| B | area | 6904.1216 | 6904.1216 | MATCH |
| B | fmax | 331.6 | 331.6 | MATCH |
| B | power | 0.7122506 | 0.7122506 | MATCH |
| B | setup_wns | 13.414628010328183 | 13.4146280103 | MATCH |
| B | hold_wns | 0.30174674724073486 | 0.301746747241 | MATCH |
| B | setup_tns | 0.0 | 0 | MATCH |
| B | hold_tns | 0.0 | 0 | MATCH |
| B | drc | 0 | 0 | MATCH |
| B | lvs | 0 | 0 | MATCH |
| B | fanout | 6 | 6 | MATCH |

## 2. So sánh PPA

| Metric | FIFO A | FIFO B | Mức giảm của B |
|---|---:|---:|---:|
| Synthesis cells | 600 | 573 | 4.50% |
| Mapped area (um2) | 7130.5888 | 6904.1216 | 3.18% |
| Fmax (MHz) | 352.34 | 331.60 | 5.89% |
| Total power (mW) | 0.7157553 | 0.7122506 | 0.49% |

## 3. Điều kiện đánh giá

- Công nghệ SKY130A.
- Thư viện sky130_fd_sc_hd.
- DATA_WIDTH bằng 8 bit.
- DEPTH bằng 16 phần tử.
- Clock mục tiêu 50 MHz.
- Chu kỳ clock 20 ns.
- Chiến lược tổng hợp AREA 0.
- Công suất tại TT, 1.80 V và 25°C.
- Workload streaming 10000 chu kỳ.
- Gate-level zero-delay VCD.
- Nominal SPEF cho phân tích công suất.

## 4. Phương pháp đối chiếu

Giá trị tái lập được trích xuất từ báo cáo tổng hợp, thiết kế vật lý, STA và công suất.

Giá trị tham chiếu được khai báo trong chương trình kiểm tra theo báo cáo gốc.

Sai số tuyệt đối cho phép được xác định theo độ chính xác hiển thị của từng metric.

## 5. Giới hạn

Mức giảm Fmax thể hiện sự đánh đổi hiệu năng.

Công suất là giá trị ước lượng trong điều kiện workload đã khảo sát.

FIFO A còn 6 vi phạm clock fanout.

FIFO B còn 6 vi phạm clock fanout.

Việc khớp số liệu không xác nhận thiết kế đã đủ điều kiện chế tạo.

## 6. Kết quả kiểm tra

**REPRODUCTION_VALIDATION_PASS**
