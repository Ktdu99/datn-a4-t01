# Chặng 11 – Tổng kết kỹ thuật, demo và khả năng tái lập

> Phạm vi: tài liệu này trình bày kết quả tham chiếu hoặc công đoạn đã thực hiện trước các khảo sát bổ sung. Xem [tổng hợp kết quả cập nhật](KET_QUA_TONG_HOP.md) để sử dụng kết luận hiện hành. Các số liệu và nhật ký gốc được bảo toàn.

## 1. Mục tiêu

Chặng 11 tổng hợp và kiểm tra các sản phẩm kỹ thuật cuối cùng của đồ án:

- Hoàn thiện thiết kế RTL FIFO A và FIFO B.
- Tổng hợp kết quả kiểm chứng chức năng.
- Tổng hợp kết quả triển khai RTL đến GDSII.
- Đánh giá kết quả STA và physical verification.
- So sánh PPA giữa hai kiến trúc.
- Hoàn thiện chương trình demo.
- Hoàn thiện hướng dẫn cài đặt môi trường và tái lập.
- Kiểm tra tính toàn vẹn của repository.

## 2. Cấu hình thực nghiệm

| Thuộc tính | Giá trị |
|---|---|
| Repository | datn-a4-t01 |
| Branch | feature/fifo-ip |
| Kiến trúc A | FIFO sử dụng bộ đếm |
| Kiến trúc B | FIFO sử dụng con trỏ mở rộng |
| Data width | 8 bit |
| FIFO depth | 16 |
| Clock mục tiêu | 50 MHz |
| Chu kỳ clock | 20 ns |
| PDK | SKY130A |
| Standard-cell library | sky130_fd_sc_hd |
| Chiến lược tổng hợp | AREA 0 |

## 3. Tổng kết các chặng kỹ thuật

| Chặng | Nội dung | Kết quả |
|---:|---|---|
| 1 | Đặc tả FIFO | PASS |
| 2 | Thiết kế kiến trúc A | PASS |
| 3 | Thiết kế RTL A | PASS |
| 4 | Kiểm chứng chức năng A | PASS |
| 5 | Synthesis và STA A | PASS |
| 6 | Physical implementation và GDSII A | PASS |
| 7 | Thiết kế kiến trúc và RTL B | PASS |
| 8 | Kiểm chứng chức năng B | PASS |
| 9 | Physical implementation và GDSII B | PASS |
| 10 | So sánh PPA A/B | PASS |

## 4. Kết quả kiểm chứng chức năng

| Nội dung | Kết quả tham chiếu |
|---|---|
| Regression A/B | 12/12 PASS |
| T16 – Parameter matrix | 16/16 PASS |
| T17 – Equivalence matrix | 8/8 PASS |
| Số phép kiểm tra T16 | 104824 |
| Số phép kiểm tra T17 | 260985 |
| Tổng số phép kiểm tra T16 và T17 | 365809 |
| Số lỗi T16 và T17 | 0 |

Các kết quả xác nhận hai kiến trúc đáp ứng đặc tả trong phạm vi các trường hợp đã kiểm thử.

T17 là kiểm chứng tương đương bằng mô phỏng, không phải chứng minh tương đương hình thức.

## 5. Kết quả triển khai vật lý

Cả hai kiến trúc đã được triển khai từ RTL đến GDSII trên SKY130A.

| Chỉ tiêu | FIFO A | FIFO B |
|---|---|---|
| GDSII | Có | Có |
| TritonRoute violations | 0 | 0 |
| Magic DRC violations | 0 | 0 |
| LVS errors | 0 | 0 |
| Antenna violations | 0 | 0 |
| Clock max-fanout violations | 6 | 6 |

Các vi phạm giới hạn fanout trên mạng clock được ghi nhận bằng ACCEPTED_QOR_WAIVER.

Không diễn giải kết quả này thành thiết kế không còn bất kỳ vi phạm nào hoặc đã đạt signoff công nghiệp.

## 6. Kết quả diện tích và routing

Mức giảm của FIFO B so với FIFO A:

| Chỉ tiêu | Mức giảm |
|---|---:|
| Die area | 2.8544% |
| Core area | 3.5050% |
| Synthesis cell count | 4.5000% |
| Physical cell count | 3.2990% |
| Wire length | 2.7146% |
| Via count | 6.0347% |

Báo cáo physical ghi nhận critical_path_ns của FIFO A là 2.37 ns và FIFO B là 2.34 ns.

Chỉ số này không được đồng nhất với minimum clock period hoặc Fmax trong báo cáo STA độc lập sau routing.

## 7. Kết quả STA sau routing

Điều kiện phân tích:

- Process corner: TT.
- Điện áp: 1.8 V.
- Nhiệt độ: 25°C.
- Clock mục tiêu: 50 MHz.
- Sử dụng nominal SPEF.

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Setup WNS | +13.380897 ns | +13.414628 ns |
| Setup TNS | 0 ns | 0 ns |
| Hold WNS | +0.340383 ns | +0.301747 ns |
| Hold TNS | 0 ns | 0 ns |
| Minimum clock period | 2.84 ns | 3.02 ns |
| Fmax thanh ghi – thanh ghi | 352.34 MHz | 331.60 MHz |

Cả hai kiến trúc đáp ứng yêu cầu setup và hold tại clock mục tiêu 50 MHz.

Kết quả chỉ áp dụng cho điều kiện phân tích đã lựa chọn, chưa đại diện cho multi-corner signoff.

## 8. Kết quả phân tích công suất

Điều kiện phân tích:

- TT, 25°C, 1.8 V.
- Clock 50 MHz.
- Workload streaming 10000 chu kỳ.
- Gate-level zero-delay VCD.
- Nominal SPEF.

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Internal power | 0.4939972 mW | 0.4885781 mW |
| Switching power | 0.2217526 mW | 0.2236671 mW |
| Leakage power | 5.460372 nW | 5.384078 nW |
| Total power | 0.7157553 mW | 0.7122506 mW |

Công suất được xác định bằng phương pháp ước lượng dựa trên hoạt động chuyển mạch.

Zero-delay VCD không phản ánh đầy đủ glitch switching. Đây không phải công suất đo trên silicon.

## 9. Tổng hợp so sánh PPA

| Chỉ tiêu | FIFO A | FIFO B | Mức giảm B so với A |
|---|---:|---:|---:|
| Mapped area | 7130.5888 µm² | 6904.1216 µm² | 3.18% |
| Estimated total power | 0.7157553 mW | 0.7122506 mW | 0.49% |
| Fmax thanh ghi – thanh ghi | 352.34 MHz | 331.60 MHz | 5.89% |

Mức giảm được tính theo công thức:

Reduction (%) = (A - B) / A × 100

Giá trị dương nghĩa là FIFO B có giá trị chỉ tiêu thấp hơn FIFO A.

FIFO B có lợi thế về diện tích cell sau tổng hợp; công suất streaming gần tương đương. Fmax thanh ghi – thanh ghi ở A cao hơn trong cấu hình tham chiếu, nhưng các giới hạn có xét I/O đảo thứ tự. Khảo sát A07 chưa xác lập ưu thế tổng thể về hiệu năng hoặc công suất.

Không có kiến trúc vượt trội tuyệt đối trên tất cả các chỉ tiêu PPA.

## 10. Chương trình demo

Chương trình demo cung cấp các chức năng:

- Kiểm tra môi trường.
- Kiểm chứng chức năng FIFO A/B.
- Hiển thị waveform.
- Hiển thị layout FIFO A.
- Hiển thị layout FIFO B.
- So sánh layout hai kiến trúc.
- Hiển thị báo cáo PPA.
- Kiểm chứng T16 và T17.
- Hiển thị kết quả physical verification và STA.
- Kiểm tra tự động.
- Sử dụng phương án demo dự phòng.

Tài liệu hướng dẫn: [demo/README.md](../demo/README.md).

## 11. Khả năng tái lập

Repository cung cấp chương trình điều phối và các script để:

1. Cài đặt công cụ.
2. Chuẩn bị môi trường EDA.
3. Kiểm tra môi trường và tính toàn vẹn mã nguồn.
4. Kiểm chứng chức năng.
5. Triển khai RTL đến GDSII cho FIFO A/B.
6. Thu thập kết quả physical verification.
7. Phân tích STA sau routing.
8. Tạo workload streaming.
9. Phân tích công suất.
10. Đối chiếu kết quả tái lập với kết quả tham chiếu.

A11 xác minh bốn lần kiểm nghiệm trên cùng hệ thống máy tính, mỗi lần đạt 22/22 chỉ tiêu, tổng cộng 88/88 lượt đối chiếu. Lần cuối dùng bản clone sạch tại commit 7c6c9fd.

Việc kiểm nghiệm này được thực hiện trên máy phát triển với môi trường EDA đã chuẩn bị. Khả năng tái lập trên máy vật lý độc lập cần được kiểm nghiệm riêng.

## 12. Danh sách tài liệu kỹ thuật

- [Trang chủ đồ án](../README.md).
- [Hướng dẫn bắt đầu](../BAT_DAU.md).
- [Hướng dẫn cài đặt môi trường](EDA_ENVIRONMENT.md).
- [Hướng dẫn tái lập RTL đến GDSII](RTL_TO_GDSII_REPRODUCTION.md).
- [Hướng dẫn chương trình demo](../demo/README.md).
- [Danh mục minh chứng](../EVIDENCE_LEDGER.md).
- [Chương trình điều phối tái lập](../fifo.sh).
- [Báo cáo physical](../results/physical_summary/physical_comparison.md).
- [Báo cáo STA](../results/sta_summary/sta_comparison.md).

## 13. Kết luận

Đồ án đã xây dựng hai kiến trúc IP số FIFO đồng bộ, kiểm chứng chức năng và triển khai từ RTL đến GDSII bằng quy trình EDA mã nguồn mở.

Các kết quả thực nghiệm cho phép đánh giá sự đánh đổi giữa diện tích, công suất ước lượng và hiệu năng của hai kiến trúc.

Repository tập trung lưu trữ mã nguồn, cấu hình, testbench, chương trình thực thi, kết quả kỹ thuật, minh chứng và tài liệu hướng dẫn tái lập.

Các kết quả tham chiếu cần được bảo toàn khi cập nhật hoặc dọn dẹp repository. Mọi thay đổi ảnh hưởng đến mã nguồn, cấu hình hoặc chương trình thực thi cần được kiểm chứng lại.
