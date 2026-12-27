# Báo cáo tiến độ đồ án theo tuần

- Mã đề tài: A4-T01.
- Sinh viên: Khổng Thị Dung.
- Nhánh mã nguồn: feature/fifo-ip.
- Đối chiếu bổ sung ngày: 27/12/2026.

Tuần 1 bắt đầu ngày 07/09/2026. Các mốc dưới đây được
đối chiếu với lịch sử Git. Ngày commit là ngày ghi nhận
mã nguồn hoặc tài liệu, không mặc nhiên là ngày bắt đầu công việc.

| Tuần | Thời gian | Nội dung ghi nhận | Minh chứng |
|---|---|---|---|
| 1 | 07–13/09 | Tìm hiểu lý thuyết logic số, mạch tuần tự và FIFO đồng bộ. | Nội dung tự ghi nhận trong nhật ký cũ. |
| 2 | 14–20/09 | Tìm hiểu kiến trúc FIFO và quy trình EDA; khởi tạo kho mã nguồn ngày 18/09. | 6842ed6; phần tìm hiểu lý thuyết theo nhật ký cũ. |
| 3 | 21–27/09 | Bổ sung đặc tả, kế hoạch kiểm thử và RTL FIFO A ngày 24/09. | 4870052, c4ebaa1. |
| 4 | 28/09–04/10 | Không xác định mốc hoàn thành riêng cho RTL hoặc testbench A trong tuần này từ lịch sử commit đã đối chiếu. | Không suy diễn ngày thực hiện. |
| 5 | 05–11/10 | Hoàn thành kiểm chứng, tổng hợp logic, STA và triển khai vật lý FIFO A ngày 08/10. | 898b96b, 5fec9ea, 302d038. |
| 6 | 12–18/10 | Bổ sung dạng sóng FIFO A; thiết kế, kiểm chứng và triển khai vật lý FIFO B; so sánh PPA. | e9ff2ad, a3bb0ec, faaf8db, 6cb1bc0. |
| 7 | 19–25/10 | Kiểm chứng hồi quy A/B, công suất streaming, STA sau định tuyến, kiểm chứng T16 và T17. | e7330b5, dae62cc, 3af2ebc, b08ea72. |
| 8–10 | 26/10–15/11 | Rà soát luận văn, hình thức báo cáo, slide và demo. | Nội dung tự ghi nhận trong báo cáo tiến độ cũ; không gán ngày hoàn thành cụ thể khi thiếu minh chứng. |
| 11 | 16–22/11 | Cập nhật hướng dẫn, đường dẫn và tài liệu dự án. | 4704cfe, 7866df0, 339cbda. |

## Các công việc bổ sung sau tuần 11

- Hoàn thiện chương trình tự động tái lập RTL đến GDSII.
- Hoàn thiện hướng dẫn cài đặt môi trường và demo.
- Phân tích bổ sung STA, công suất và biến thiên PPA.
- Kiểm chứng hình thức và kiểm chứng lỗi có chủ đích.
- Khảo sát diện tích theo độ sâu bộ nhớ.
- Khảo sát mạng phân phối clock và các vi phạm fanout.

Chi tiết ngày ghi nhận và mã commit được lưu trong
[DECISION_LOG.md](DECISION_LOG.md).

Báo cáo tiến độ này được cập nhật bổ sung sau khi
đối chiếu lịch sử Git, không phải nhật ký được lập
đồng thời tại tất cả các ngày thực hiện công việc.
