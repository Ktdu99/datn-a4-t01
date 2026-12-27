# GVHD A07 – Khảo sát biến thiên PPA

## Phạm vi thực nghiệm

Năm cấu hình triển khai được đánh giá cho mỗi kiến trúc FIFO, sử dụng cùng đặc tả RTL, PDK SKY130A, thư viện cell chuẩn và chiến lược tổng hợp AREA 0.

| Cấu hình | Chu kỳ clock (ns) | Mật độ đặt cell |
|------|-------------------|-------------------|
| C0   | 20                | 0.45              |
| C1   | 20                | 0.40              |
| C2   | 20                | 0.50              |
| C3   | 5                 | 0.45              |
| C4   | 4                 | 0.45              |

Cả mười lượt triển khai đều hoàn thành quy trình từ RTL đến GDSII.

## Điều kiện phân tích

- SKY130A, sky130_fd_sc_hd.
- TT, 25 °C, 1.80 V.
- SPEF danh định.
- Tần số đánh giá chung: 50 MHz.
- Độ trễ I/O cố định: 4 ns.
- Độ bất định clock: 0.25 ns.
- Khoảng thời gian thu dữ liệu hoạt động ở chế độ đọc và ghi liên tục: 200 µs.
- 10000 lượt ghi hợp lệ và 10000 lượt đọc hợp lệ.

Phân tích thời gian với độ trễ I/O tỷ lệ thuận với chu kỳ clock sử dụng tỷ lệ 20 phần trăm của chu kỳ tương ứng.

## Minh chứng

- source_commit.txt: Phiên bản mã nguồn.
- environment/: Môi trường và mã kiểm tra toàn vẹn dữ liệu đầu vào.
- openlane/: Cấu hình và sản phẩm triển khai.
- logs/: Nhật ký triển khai vật lý.
- analysis/: Dữ liệu đầu vào phân tích sau định tuyến.
- scripts/: Chương trình thực nghiệm.
- evidence/a07_matrix.csv: Ma trận thực nghiệm.
- evidence/a07_physical_summary.csv: Kết quả triển khai vật lý.
- evidence/a07_ppa_all.csv: Toàn bộ kết quả PPA.
- evidence/a07_ppa_ranges.csv: Giá trị nhỏ nhất và lớn nhất.
- evidence/a07_ppa_summary.log: Tổng hợp trạng thái xác minh.

Tệp thiết lập môi trường ghi lại đường dẫn trên máy thực nghiệm. Cần điều chỉnh các đường dẫn khi tái lập trên máy tính khác.

## Nhận xét

FIFO B duy trì mức giảm 3.18 phần trăm diện tích cell sau ánh xạ trong cả năm cấu hình.

Các khoảng biến thiên thời gian và công suất ở chế độ đọc và ghi liên tục có phần chồng lấp. Kết quả chưa xác lập ưu thế rõ ràng về thời gian hoặc công suất tổng thể của một kiến trúc.

Phạm vi phân tích giới hạn ở các cấu hình đã khảo sát.
