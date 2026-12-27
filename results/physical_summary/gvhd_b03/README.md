# GVHD B03 – Khảo sát mạng phân phối clock (CTS)

## Mục tiêu

Khảo sát các vi phạm giới hạn fanout trên mạng clock của hai kiến trúc FIFO đồng bộ A và B, đồng thời giữ nguyên giới hạn fanout tối đa bằng 10.

## Điều kiện thực nghiệm

- Độ rộng dữ liệu: 8 bit.
- Độ sâu FIFO: 16 phần tử.
- Chu kỳ clock: 20 ns.
- Công nghệ: SKY130A.
- Thư viện cell chuẩn: sky130_fd_sc_hd.
- Chiến lược tổng hợp: AREA 0.
- Mật độ đặt cell: 0.45.
- Kích thước nhóm tải CTS: 25, 10 và 5.
- Tổng số lượt triển khai vật lý: 6.

## Kết quả

Cả sáu lượt triển khai vật lý đều hoàn thành.

Bộ đệm clock gốc điều khiển 16 bộ đệm clock nhánh và không điều khiển trực tiếp thanh ghi nào.

Mỗi thiết kế có 17 bộ đệm CTS và sáu vi phạm fanout.

Việc giảm CTS_SINK_CLUSTERING_SIZE từ 25 xuống 10 và 5 không làm thay đổi cây clock sau ánh xạ, netlist cuối, DEF, diện tích cell, độ lệch clock hoặc công suất ước lượng.

Độ lệch clock danh định: 0.06 ns.

Kết quả tương ứng của FIFO A và FIFO B:

- Setup slack nhỏ nhất: 10.88 và 11.28 ns.
- Hold slack nhỏ nhất: 0.13 và 0.09 ns.
- Diện tích cell không thuộc nhóm cell thuần vật lý: 8873.5104 và 8744.6368 µm².
- Diện tích bộ đệm CTS: 245.2352 µm² cho mỗi thiết kế.
- Công suất bộ đệm CTS: 176.257347 và 174.716555 µW.
- Tổng công suất ở chế độ đọc và ghi liên tục: 0.7157553 và 0.7122506 mW.

Cả sáu layout đều có số vi phạm Magic DRC, LVS và định tuyến bằng 0.

Cả 18 báo cáo tổng hợp STA đa góc với các mức ký sinh RC đều đáp ứng setup và hold.

Thực nghiệm công suất sử dụng dữ liệu hoạt động mức cổng không trễ, 10000 lượt ghi hợp lệ, 10000 lượt đọc hợp lệ, khoảng đo 200 µs, tần số 50 MHz, góc TT, nhiệt độ 25 °C và điện áp 1.80 V.

## Minh chứng

- evidence/b03_clock_tree_summary.csv
- evidence/b03_clock_tree_detail.csv
- evidence/b03_area_summary.csv
- evidence/b03_signoff_summary.csv
- evidence/b03_power_summary.csv
- evidence/b03_final_validation.log
- openlane/: Cấu hình và các tệp triển khai cuối.
- scripts/: Chương trình thực nghiệm và xác minh.
- analysis/: Các tệp Tcl phân tích công suất đã hiệu chỉnh.

## Kiểm tra kết quả

Chạy:

    python3 scripts/validate_b03_final.py

Kết quả dự kiến:

    B03_FINAL_VALIDATION_PASS

## Hạn chế

Mỗi thiết kế vẫn còn sáu vi phạm fanout.

Kết quả khảo sát không xác nhận mạng clock đã hết vi phạm hoặc đã hoàn thành toàn bộ quy trình kiểm tra điện cuối cùng (signoff).

Giới hạn fanout vẫn được giữ nguyên bằng 10.
