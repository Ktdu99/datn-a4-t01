# KỊCH BẢN DEMO BẢO VỆ ĐỒ ÁN TỐT NGHIỆP

> Các bảng tham chiếu và chương trình thực thi chính giữ nguyên định nghĩa chỉ tiêu: nhãn Fmax trong đầu ra cũ là Fmax thanh ghi – thanh ghi; công suất tham chiếu là chế độ đọc và ghi liên tục. Các thử nghiệm bổ sung được lưu riêng tại [tổng hợp kết quả cập nhật](../docs/KET_QUA_TONG_HOP.md).


## 1. Thông tin chung

**Đề tài:** Thiết kế và đánh giá IP số từ RTL đến GDSII bằng quy trình EDA mã nguồn mở.

**Sinh viên:** Khổng Thị Dung

**Thời lượng dự kiến:** 5 phút.

**Môi trường:** Ubuntu hoặc Ubuntu trên WSL.

## 2. Phân bổ thời gian

| Thời gian | Nội dung | Menu |
|---|---|---|
| 00:00–00:30 | Giới thiệu thiết kế | 1 |
| 00:30–01:30 | Kiểm chứng chức năng | 2 |
| 01:30–02:45 | Quan sát dạng sóng | 3 |
| 02:45–03:45 | Quan sát layout GDSII | 6 |
| 03:45–04:45 | So sánh PPA | 7 |
| 04:45–05:00 | Kết luận | 0 |

## 3. Chuẩn bị trước khi trình diễn

Mở Terminal tại thư mục gốc repository.

Kiểm tra môi trường:

    bash demo/check_environment.sh

Kết quả kỳ vọng:

    ENVIRONMENT_CHECK_PASS

Khởi động menu:

    bash demo/run_demo.sh

Trước buổi bảo vệ, chạy mục 9 để kiểm tra tự động.

Kết quả kỳ vọng:

    AUTOMATIC_CHECKS_PASS

## 4. Phần 1 – Giới thiệu thiết kế

### Thời gian

30 giây.

### Thao tác

Chọn mục 1 trên menu.

### Lời thuyết trình

Trong phần demo, em xin trình bày kết quả thiết kế
và đánh giá hai kiến trúc FIFO đồng bộ có độ rộng
dữ liệu 8 bit và độ sâu 16 phần tử.

Kiến trúc A sử dụng bộ đếm số phần tử, trong khi
kiến trúc B sử dụng con trỏ mở rộng để xác định
trạng thái đầy và rỗng.

Hai kiến trúc được triển khai trên cùng công nghệ
SKY130A, thư viện sky130_fd_sc_hd và tần số mục tiêu
50 MHz nhằm đảm bảo điều kiện so sánh nhất quán.

### Kết quả kỳ vọng

- Các công cụ cần thiết được phát hiện.
- Các tệp RTL, testbench và kết quả thực nghiệm tồn tại.
- Chương trình hiển thị ENVIRONMENT_CHECK_PASS.

## 5. Phần 2 – Kiểm chứng chức năng

### Thời gian

60 giây.

### Thao tác

Chọn mục 2 trên menu.

Lệnh tương ứng:

    SEED=1 RANDOM_CYCLES=300 bash demo/run_demo_verification.sh

### Lời thuyết trình

Em sử dụng Icarus Verilog để biên dịch và mô phỏng
hai kiến trúc FIFO.

Testbench được xây dựng bằng SystemVerilog và sử dụng
mô hình tham chiếu để kiểm tra dữ liệu cùng các cờ
trạng thái của thiết kế.

Các trường hợp kiểm thử bao gồm reset, ghi đọc dữ liệu,
trạng thái đầy và rỗng, overflow, underflow, đọc ghi
đồng thời và quay vòng con trỏ.

Trong phần trình diễn này, em thực hiện kiểm thử nhanh
với 300 chu kỳ ngẫu nhiên kết hợp các trường hợp
kiểm thử có chủ đích.

### Kết quả kỳ vọng

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Cycles | 466 | 466 |
| Checks | 1402 | 1402 |
| Errors | 0 | 0 |
| Result | PASS | PASS |

Thông báo cuối:

    FIFO_AB_DEMO_PASS

### Nội dung cần nhấn mạnh

Bài kiểm thử nhanh phục vụ trình diễn.

Trong kiểm thử mở rộng T16 và T17 đã thực hiện,
hai kiến trúc đạt tổng cộng 365.809 phép kiểm tra
với 0 lỗi.

### Phương án dự phòng

Chọn mục 8, sau đó chọn mục 1 để xem log đã lưu.

## 6. Phần 3 – Quan sát dạng sóng

### Thời gian

75 giây.

### Thao tác

Chọn mục 3 trên menu.

Lệnh tương ứng:

    bash demo/run_demo_waveform.sh

Phóng to khoảng thời gian từ 400 ns đến 1000 ns.

### Các tín hiệu quan sát

- clk
- rst_n
- wr_en
- rd_en
- wr_data
- a_data và b_data
- a_full và b_full
- a_empty và b_empty
- a_overflow và b_overflow
- a_underflow và b_underflow
- model_count

### Tình huống 1 – Tại 450 ns

FIFO đang đầy và nhận đồng thời yêu cầu đọc và ghi.

Kết quả kỳ vọng:

- Chỉ chấp nhận đọc.
- Overflow bằng 1.
- Số phần tử giảm từ 16 xuống 15.
- Dữ liệu đọc bằng 0xA5.

### Tình huống 2 – Tại 470 ns

FIFO hoạt động ở trạng thái bình thường.

Kết quả kỳ vọng:

- Chấp nhận cả đọc và ghi.
- Số phần tử duy trì ở mức 15.
- Overflow và underflow bằng 0.
- Dữ liệu đọc bằng 0xA6.

### Tình huống 3 – Tại 950 ns

FIFO đang rỗng và nhận đồng thời yêu cầu đọc và ghi.

Kết quả kỳ vọng:

- Chỉ chấp nhận ghi.
- Underflow bằng 1.
- Số phần tử tăng từ 0 lên 1.
- Dữ liệu đầu ra giữ giá trị 0xA6.

### Lời thuyết trình

Em sử dụng GTKWave để quan sát dạng sóng kiểm chứng
T17 đã lưu.

Hai kiến trúc nhận cùng chuỗi kích thích và được
đối chiếu với mô hình tham chiếu theo từng chu kỳ.

Tại ba thời điểm minh họa, có thể thấy hai kiến trúc
xử lý yêu cầu đọc ghi theo cùng đặc tả.

Điều này cho thấy hai phương pháp quản lý trạng thái
cho kết quả chức năng tương ứng trong các trường hợp
đã kiểm thử.

### Phương án dự phòng

Chọn mục 8, sau đó chọn mục 2 để xem ảnh dạng sóng.

## 7. Phần 4 – Quan sát layout GDSII

### Thời gian

60 giây.

### Thao tác

Chọn mục 6 trên menu.

Lệnh tương ứng:

    bash demo/run_demo_layout.sh AB

Đặt hai cửa sổ KLayout cạnh nhau.

### Các nội dung cần chỉ ra

- Top cell của từng kiến trúc.
- Vùng lõi thiết kế.
- Các hàng standard cell.
- Các lớp kim loại.
- Mạng kết nối giữa các cell.

### Lời thuyết trình

Đây là kết quả triển khai vật lý của hai kiến trúc
FIFO bằng quy trình EDA mã nguồn mở.

Thiết kế đã trải qua các bước tổng hợp logic,
quy hoạch mặt bằng, bố trí cell, tổng hợp cây
xung nhịp, định tuyến và kiểm tra vật lý.

Kết quả cuối cùng được xuất dưới định dạng GDSII
và quan sát bằng KLayout.

Theo báo cáo kiểm tra vật lý, cả hai kiến trúc đều
đạt DRC và LVS. Mỗi thiết kế vẫn còn sáu vi phạm
fanout trên mạng clock đã được ghi nhận ngoại lệ.

### Kết quả kỳ vọng

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Die area (mm²) | 0,025295 | 0,024573 |
| Physical cells | 2425 | 2345 |
| DRC violations | 0 | 0 |
| LVS errors | 0 | 0 |
| Max fanout violations | 6 | 6 |

### Phương án dự phòng

Chọn mục 8, sau đó chọn mục 3 và 4 để xem ảnh layout.

## 8. Phần 5 – So sánh PPA

### Thời gian

60 giây.

### Thao tác

Chọn mục 7 trên menu.

Lệnh tương ứng:

    python3 demo/run_demo_ppa.py

### Kết quả kỳ vọng

| Metric | FIFO A | FIFO B | Mức giảm của B |
|---|---:|---:|---:|
| Synthesis cells | 600 | 573 | 4,50% |
| Mapped area (µm²) | 7130,5888 | 6904,1216 | 3,18% |
| Fmax thanh ghi – thanh ghi (MHz) | 352,34 | 331,60 | 5,89% |
| Total power (mW) | 0,7157553 | 0,7122506 | 0,49% |

Thông báo kết thúc:

    PPA_REPORT_GENERATED

### Lời thuyết trình

Em sử dụng chương trình Python để trích xuất và
so sánh các thông số từ báo cáo thực nghiệm đã lưu.

So với kiến trúc A, kiến trúc B giảm 4,50% số lượng
cell và giảm 3,18% tổng diện tích cell sau tổng hợp.

Công suất ước lượng của B thấp hơn khoảng 0,49%
trong điều kiện tải streaming 10.000 chu kỳ ở
50 MHz, góc TT, nhiệt độ 25°C và điện áp 1,80 V.

Fmax thanh ghi – thanh ghi của B thấp hơn A 5,89% ở cấu hình tham chiếu. Khi xét I/O cố định 4 ns, A/B đạt 151,08/151,85 MHz; với I/O bằng 20% chu kỳ, đạt 305,44/309,41 MHz. Cả hai đáp ứng setup/hold tại 50 MHz trong chín tổ hợp PVT–RC. Khảo sát A07 chưa xác lập ưu thế rõ về công suất và tần số tổng thể.

### Phương án dự phòng

Chọn mục 8, sau đó chọn mục 5 để xem báo cáo PPA.

## 9. Phần 6 – Kết luận

### Thời gian

15 giây.

### Lời thuyết trình

Qua kết quả thực nghiệm, kiến trúc B phù hợp với
ứng dụng ưu tiên diện tích ở tần số 50 MHz.

Kiến trúc A có lợi thế về tần số hoạt động tối đa
theo STA và khả năng khai thác trực tiếp mức
chiếm dụng FIFO.

Việc lựa chọn kiến trúc phụ thuộc vào yêu cầu
cụ thể của hệ thống.

### Kết thúc

Chọn mục 0 để thoát chương trình.

## 10. Giới hạn của phần trình diễn

- T17 là kiểm chứng dựa trên mô phỏng; B01 bổ sung kiểm chứng hình thức ở 16 × 8 bit.
- PPA được đánh giá trên cấu hình 16 × 8 bit.
- Công suất là kết quả ước lượng theo tải thử.
- Fmax trong đầu ra demo gốc là giới hạn thanh ghi – thanh ghi; A05 đánh giá thêm các đường qua I/O.
- Mỗi kiến trúc còn 6 vi phạm fanout mạng clock.
- Demo sử dụng GDSII đã triển khai trước đó.
- Trình diễn không bao gồm chạy lại toàn bộ OpenLane.

## 11. Tài liệu liên quan

- [Hướng dẫn demo](README.md)
- [Phương án dự phòng](FALLBACK.md)
- [Layout và PPA](DEMO3_LAYOUT_PPA.md)
