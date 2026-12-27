# GVHD A09 – Phân tích công suất theo nhiều chế độ hoạt động

## Nguồn dữ liệu

Commit mã nguồn tham chiếu:
f0b460e632d644a7bdca23ef5805e3297c22d0df

## Điều kiện thực nghiệm

- SKY130A, sky130_fd_sc_hd.
- Cấu hình FIFO: 16 × 8 bit.
- TT, 25 °C, 1.80 V.
- Dữ liệu SPEF danh định.
- Tần số clock: 50 MHz.
- Khoảng đo: 10000 chu kỳ, 200 µs.
- VCD từ mô phỏng mức cổng không trễ.

## Kết quả ước lượng công suất

| Chế độ hoạt động | FIFO A (mW) | FIFO B (mW) | Mức giảm của B (%) |
|---|---:|---:|---:|
| Đọc và ghi liên tục (streaming) | 0.7157553 | 0.7122506 | 0.4897 |
| Nạp đầy – xả cạn (fill-drain) | 0.6133444 | 0.5959647 | 2.8336 |
| Nghỉ (idle) | 0.5729963 | 0.5613795 | 2.0274 |

Các tỷ lệ phần trăm được tính từ số liệu chưa làm tròn trong báo cáo công suất gốc.

## Minh chứng

- Các bảng tổng hợp CSV chứa sáu kết quả ước lượng công suất.
- Nhật ký mô phỏng và phân tích công suất gốc.
- Các tệp VCD đã chuẩn hóa và nén.
- Thông tin dữ liệu hoạt động và định danh Docker image.
- Testbench và chương trình thực thi các chế độ tải bổ sung.
- Mã kiểm tra toàn vẹn dữ liệu đầu vào.
- Báo cáo công suất OpenLane với ký sinh RC danh định, không sử dụng VCD.

## Tái lập thực nghiệm

Sử dụng commit mã nguồn gốc và môi trường EDA đã cố định phiên bản. Chế độ đọc và ghi liên tục sử dụng chương trình gốc của đồ án.

Đối với các chế độ tải bổ sung, chạy prepare_a09.py rồi fix_a09_mode.py trong một thư mục làm việc riêng chứa dữ liệu đầu vào gốc, hoặc sử dụng trực tiếp testbench đã chuẩn bị và các chương trình A09 đi kèm.

## Trạng thái kiểm tra

A09_STREAMING_REFERENCE_MATCH
A09_ACTIVITY_HASH_VALIDATION_PASS
A09_ALL_WORKLOADS_PASS

## Phạm vi kết luận

Các giá trị là kết quả ước lượng công suất dựa trên mô hình, áp dụng cho các chế độ tải và kết quả triển khai vật lý đã khảo sát. Các kết quả này không chứng minh ưu thế công suất trong mọi điều kiện.
