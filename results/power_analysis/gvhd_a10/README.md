# GVHD A10 – Phân tích công suất theo từng cell

## Điều kiện thực nghiệm

- Công nghệ: SKY130A.
- Thư viện cell chuẩn: sky130_fd_sc_hd.
- PVT: TT, 25 °C, 1.80 V.
- Tần số clock: 50 MHz.
- Chế độ tải: đọc và ghi liên tục (streaming).
- Khoảng thời gian quan sát: 200 µs.
- Dữ liệu ký sinh: SPEF danh định.
- Dữ liệu hoạt động: các tệp VCD của A09 đã được xác minh.
- Commit mã nguồn: xem source_commit.txt.

## Phương pháp phân loại

Các cell được phân loại dựa trên kết nối trong DEF và báo cáo công suất theo từng cell của OpenSTA.

Các nhóm:

1. Mạng phân phối clock.
2. Thanh ghi.
3. Logic còn lại.
4. Cell thuần vật lý.

Các bộ đệm clock được xác định dựa trên kết nối mạng clock, không chỉ dựa vào tên cell chuẩn.

## Kết quả chính

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Số bộ đệm clock | 17 | 17 |
| Số thanh ghi | 151 | 148 |
| Công suất chuyển mạch mạng clock (µW) | 96.174 | 94.700 |
| Tỷ trọng công suất chuyển mạch mạng clock (%) | 47.39 | 44.77 |
| Công suất nội tại của thanh ghi (µW) | 315.745 | 309.002 |
| Tổng công suất thanh ghi (µW) | 334.575 | 321.164 |
| Tổng công suất logic còn lại (µW) | 204.922 | 216.369 |

Đường tín hiệu read_pointer[0] được truy vết trong hai tệp DEF.

Trong FIFO B, bộ đệm _426_ đóng góp 5.785 µW công suất chuyển mạch.

Mức đóng góp ước tính do giảm số thanh ghi là 6.264 µW, dựa trên công suất nội tại trung bình của mỗi thanh ghi trong FIFO B.

Đây là giá trị ước tính, không phải phép đo riêng biệt.

## Minh chứng

- streaming/: Báo cáo công suất theo từng cell gốc của OpenSTA.
- a10_instance_classification.csv: Kết quả phân loại cell.
- a10_power_groups.csv: Tổng công suất theo nhóm.
- a10_power_comparison.csv: So sánh A/B.
- a10_power_validation.csv: Đối chiếu công suất.
- a10_read_pointer_path.csv: Minh chứng đường tín hiệu con trỏ đọc.
- a10_summary.log: Tổng hợp quá trình thực thi và xác minh.
- environment/: Minh chứng môi trường.
- scripts/: Chương trình phân tích và trích xuất.

## Kiểm tra kết quả

Toàn bộ 24 phép đối chiếu công suất đều đạt yêu cầu. Kết quả trùng khớp với báo cáo tổng công suất gốc của A09.

Trạng thái cuối: A10_ALL_VALIDATION_PASS

## Tái lập thực nghiệm

Sử dụng commit ghi trong source_commit.txt.

Kiểm tra source_inputs.sha256 từ thư mục gốc của kho mã nguồn. Chuẩn bị một thư mục làm việc riêng chứa các dữ liệu đầu vào cần thiết.

Giải nén các tệp VCD chế độ streaming của A09 vào activity/streaming/, giữ nguyên tên tệp trước khi nén.

Kiểm tra activity.sha256.

Sao chép các chương trình đi kèm vào thư mục scripts của thư mục làm việc.

Thiết lập FIFO_IMAGE và FIFO_PDK theo môi trường đã cố định phiên bản.

Chạy scripts/run_a10_power.sh và scripts/summarize_a10.py.

Đối chiếu các tệp CSV được tạo và trạng thái kiểm tra.
