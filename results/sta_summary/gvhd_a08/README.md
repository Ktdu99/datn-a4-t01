# GVHD A08 – Phân tích thời gian sau định tuyến tại nhiều góc công nghệ

## Nguồn dữ liệu

Các báo cáo kiểm tra cuối (signoff) gốc của OpenLane đã lưu trong Git.

Commit mã nguồn tham chiếu:
772a9d6a9d40e6ede00dc02c1c281ce354acaa03

## Điều kiện đánh giá

- PDK: SKY130A.
- Thư viện cell chuẩn: sky130_fd_sc_hd.
- Chu kỳ clock: 20 ns.
- Tần số clock: 50 MHz.
- Góc PVT: SS, TT, FF.
- Mức ký sinh: min, nom, max.
- Tổng số lượt đánh giá: 18 (chín tổ hợp cho mỗi kiến trúc).

## Kết quả

| PVT | Setup A (ns) | Setup B (ns) | Hold A (ns) | Hold B (ns) |
|---|---:|---:|---:|---:|
| SS | 10.88 | 11.28 | 0.88 | 0.81 |
| TT | 13.33 | 13.37 | 0.34 | 0.30 |
| FF | 14.22 | 14.20 | 0.13 | 0.09 |

Cả hai kiến trúc đáp ứng yêu cầu setup và hold tại 50 MHz trong toàn bộ chín tổ hợp PVT và RC.

FIFO A có ba vi phạm giới hạn thời gian chuyển mức tín hiệu tại góc SS với ký sinh RC Max. FIFO B không có vi phạm thời gian chuyển mức trong các tổ hợp đã đánh giá.

Cả hai kiến trúc có sáu vi phạm fanout tại mỗi tổ hợp. Không ghi nhận vi phạm điện dung tải tối đa.

## Tệp minh chứng

- a08_pvt_rc.csv: Toàn bộ 18 lượt đánh giá.
- a08_pvt_worst.csv: Slack nhỏ nhất theo từng góc PVT.
- a08_slew_violations.csv: Chi tiết vi phạm thời gian chuyển mức.
- extract_a08.py: Chương trình trích xuất báo cáo.
- a08_extraction.log: Nhật ký trích xuất và xác minh.
- a08_sources.sha256: Mã kiểm tra toàn vẹn của 26 tệp nguồn.
- source_commit.txt: Commit mã nguồn gốc.

## Trạng thái kiểm tra

A08_SETUP_HOLD_50MHZ_PASS
A08_EXTRACTION_PASS

Việc xác minh này sử dụng kết quả trích xuất từ các báo cáo OpenLane có sẵn, không phải một lượt triển khai vật lý mới hoặc chứng nhận hoàn thành toàn bộ quy trình kiểm tra cuối (signoff).
