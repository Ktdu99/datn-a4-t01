# GVHD A11 – Minh chứng kiểm nghiệm tái lập

## Phạm vi

Hồ sơ ghi nhận bốn lần thực hiện lại quy trình từ RTL đến GDSII trên cùng máy tính phát triển vào ngày 25/12/2026.

| Lần chạy | Commit mã nguồn | Thời gian (s) | Số chỉ tiêu trùng khớp |
|-----|---------------|-------------|-----------------|
| 1 | da04036 | 463 | 22/22 |
| 2 | da04036 | 351 | 22/22 |
| 3 | da04036 | 292 | 22/22 |
| 4 | 7c6c9fd | 327 | 22/22 |

Cả bốn lần chạy sử dụng cùng phiên bản OpenLane, Docker image, PDK SKY130A và thư viện cell chuẩn đã cố định.

## Minh chứng

- runs/run_1: Lần kiểm nghiệm tái lập đầu tiên.
- runs/run_2: Lần kiểm nghiệm tái lập thứ hai.
- runs/run_3: Kiểm nghiệm sử dụng OpenLane và PDK được tải riêng.
- runs/run_4: Kiểm nghiệm từ bản clone sạch trên GitHub.
- a11_runs.csv: Tổng hợp các lần chạy.
- a11_metric_checks.csv: Toàn bộ kết quả đối chiếu chỉ tiêu.
- validate_a11.py: Chương trình kiểm tra lại minh chứng.
- a11_summary.log: Kết quả kiểm tra lại.
- manifest.sha256: Mã kiểm tra toàn vẹn gói minh chứng.

Nhật ký và báo cáo gốc được giữ nguyên, không chỉnh sửa.

Mỗi lần chạy chứa chương trình xác minh gốc và mã SHA-256 của dữ liệu minh chứng đã lưu.

Việc kiểm tra lại bao gồm 22 chỉ tiêu mỗi lần chạy, tương ứng 88 lượt đối chiếu qua bốn lần.

Kết quả xác nhận khả năng thực hiện lại quy trình trong môi trường phát triển đã kiểm nghiệm. Chưa kiểm nghiệm tái lập trên một máy tính vật lý độc lập do không có thiết bị kiểm nghiệm thứ hai.

Chỉ tiêu Fmax trùng khớp là tần số giới hạn thanh ghi – thanh ghi. Việc trùng khớp số liệu tham chiếu không xác nhận thiết kế đã sẵn sàng chế tạo.
