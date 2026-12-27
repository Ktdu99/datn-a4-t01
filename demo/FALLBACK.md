# PHƯƠNG ÁN DỰ PHÒNG KHI DEMO ĐỒ ÁN FIFO IP

> Các bảng tham chiếu và chương trình thực thi chính giữ nguyên định nghĩa chỉ tiêu: nhãn Fmax trong đầu ra cũ là Fmax thanh ghi – thanh ghi; công suất tham chiếu là chế độ đọc và ghi liên tục. Các thử nghiệm bổ sung được lưu riêng tại [tổng hợp kết quả cập nhật](../docs/KET_QUA_TONG_HOP.md).


## 1. Mục đích

Đảm bảo quá trình trình diễn có thể tiếp tục khi
các công cụ mô phỏng, giao diện đồ họa hoặc môi trường
thiết kế gặp sự cố.

Các minh chứng dự phòng được lấy từ kết quả thực nghiệm
đã thực hiện và lưu trong repository.

## 2. Khởi động chế độ dự phòng

Chạy từ thư mục gốc dự án:

    bash demo/run_demo_backup.sh

Hoặc khởi động menu chính:

    bash demo/run_demo.sh

Sau đó chọn mục 8.

## 3. Các tình huống và phương án xử lý

| Sự cố | Phương án dự phòng |
|---|---|
| Thiếu Icarus Verilog | Sử dụng nhật ký kiểm chứng đã lưu |
| Mô phỏng gặp lỗi | Kiểm tra thông báo lỗi và trình bày kết quả tham chiếu |
| GTKWave không hoạt động | Sử dụng ảnh dạng sóng |
| KLayout không hoạt động | Sử dụng ảnh layout FIFO A/B |
| Không có Docker | Sử dụng kết quả triển khai vật lý đã lưu |
| Không có OpenLane | Trình bày GDSII và báo cáo thực nghiệm |
| Không có Internet | Sử dụng bản dự án đã sao chép đầy đủ |
| Script PPA gặp lỗi | Đọc trực tiếp các báo cáo tổng hợp |

## 4. Minh chứng kiểm chứng chức năng

### 4.1. Kết quả hồi quy cơ sở

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Số lượt kiểm thử | 6 | 6 |
| Tổng chu kỳ | 60.992 | 60.992 |
| Tổng phép kiểm tra | 183.000 | 183.000 |
| Số lỗi | 0 | 0 |
| Kết quả | PASS | PASS |

### 4.2. Kiểm chứng mở rộng

| Nhóm | Lượt đạt | Phép kiểm tra | Lỗi |
|---|---:|---:|---:|
| T16 | 16/16 | 104.824 | 0 |
| T17 | 8/8 | 260.985 | 0 |
| Tổng | 24/24 | 365.809 | 0 |

Xem báo cáo kiểm chứng:

    cat results/verification_summary/verification_summary.md

Xem báo cáo kiểm toán T16 và T17:

    cat results/verification_summary/T16_T17_INDEPENDENT_AUDIT.md

## 5. Minh chứng dạng sóng

Ảnh dạng sóng kiểm chứng hai kiến trúc FIFO.

![Waveform FIFO A/B](screenshots/01_gtkwave_fifo_ab.png)

Các trường hợp cần trình bày:

- Reset.
- Ghi dữ liệu.
- Đọc dữ liệu.
- FIFO đầy và rỗng.
- Overflow và underflow.
- Đọc ghi đồng thời.
- Quay vòng con trỏ.

## 6. Minh chứng layout GDSII

### 6.1. Kiến trúc FIFO A

![Layout FIFO A](screenshots/02_klayout_fifo_a.png)

### 6.2. Kiến trúc FIFO B

![Layout FIFO B](screenshots/03_klayout_fifo_b.png)

### 6.3. Kết quả kiểm tra vật lý

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Magic DRC violations | 0 | 0 |
| LVS errors | 0 | 0 |
| Antenna violations | 0 | 0 |
| Max fanout violations | 6 | 6 |

Các vi phạm fanout trên mạng clock đã được ghi nhận
dưới dạng ngoại lệ chất lượng thiết kế.

## 7. Minh chứng so sánh PPA

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Synthesis cells | 600 | 573 |
| Mapped area (µm²) | 7130,5888 | 6904,1216 |
| Fmax thanh ghi – thanh ghi (MHz) | 352,34 | 331,60 |
| Total power (mW) | 0,7157553 | 0,7122506 |

So với FIFO A, FIFO B có:

- Số cell sau tổng hợp giảm 4,50%.
- Diện tích cell sau tổng hợp giảm 3,18%.
- Công suất ước lượng giảm khoảng 0,49% trong tải đọc và ghi liên tục.
- Fmax thanh ghi – thanh ghi giảm khoảng 5,89% ở cấu hình tham chiếu.

Điều kiện đánh giá công suất gồm TT, 25°C, 1,80 V,
50 MHz, tải streaming 10.000 chu kỳ,
gate-level zero-delay VCD và nominal SPEF.

## 8. Các báo cáo dự phòng

- [Kiểm chứng chức năng](../results/verification_summary/verification_summary.md)
- [Thiết kế vật lý](../results/physical_summary/physical_comparison.md)
- [Phân tích thời gian](../results/sta_summary/sta_comparison.md)
- [Phân tích công suất](../results/power_summary/power_comparison.md)
- [So sánh PPA](../results/ppa_summary/ppa_comparison.md)
- [Phân tích diện tích cell](../results/ppa_root_cause/cell_and_timing_comparison.md)

## 9. Nguyên tắc sử dụng minh chứng

- Thông báo rõ khi sử dụng kết quả đã lưu.
- Không công bố một lần chạy mới đạt PASS khi chưa chạy thành công.
- Ảnh layout chỉ phục vụ minh họa.
- Kết luận DRC và LVS phải dựa trên báo cáo tương ứng.
- Kết quả công suất chỉ áp dụng cho tải thử đã khảo sát.
- Fmax trong bảng dự phòng là giới hạn thanh ghi – thanh ghi, chưa phải kết quả đo trên chip hoặc Fmax có xét I/O.

## 10. Danh sách kiểm tra trước buổi bảo vệ

- [ ] Kiểm tra môi trường Ubuntu.
- [ ] Kiểm tra Icarus Verilog và VVP.
- [ ] Chạy thử mô phỏng FIFO A/B.
- [ ] Mở thử GTKWave.
- [ ] Mở thử hai layout GDSII.
- [ ] Chạy chương trình so sánh PPA.
- [ ] Kiểm tra ảnh dự phòng.
- [ ] Kiểm tra báo cáo thực nghiệm.
- [ ] Chuẩn bị bản dự án ngoại tuyến.
- [ ] Kiểm tra menu demo tổng hợp.
