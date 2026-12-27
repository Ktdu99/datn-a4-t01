# TỔNG HỢP KẾT QUẢ THỰC NGHIỆM SAU KHI HIỆU CHỈNH THEO NHẬN XÉT GVHD

Đề tài A4-T01: Thiết kế và đánh giá IP số từ RTL đến GDSII bằng quy trình EDA mã nguồn mở.

Hai kiến trúc FIFO đồng bộ cùng đặc tả: A sử dụng bộ đếm số phần tử, B sử dụng con trỏ mở rộng. Cấu hình tham chiếu 16 × 8 bit, SKY130A, sky130_fd_sc_hd, 50 MHz. Các phép đo dưới đây là kết quả mô phỏng và công cụ EDA, không phải phép đo trên chip đã chế tạo.

## 1. Kiểm chứng chức năng và tương đương

| Nội dung | Kết quả |
|---|---|
| Hồi quy T15 | 12/12 lượt, 366.000 phép kiểm tra, 0 lỗi |
| Kiểm chứng tham số T16 | 16/16 lượt |
| Kiểm chứng tương đương bằng mô phỏng T17 | 8/8 lượt |
| Tổng phép kiểm tra T16 và T17 | 365.809, 0 lỗi |
| Kiểm chứng lỗi có chủ đích B01 | Phát hiện 12/12 lỗi đã chọn, 24/24 lượt mô phỏng |
| Kiểm chứng hình thức B01 | Bước cơ sở và quy nạp đạt, tại cấu hình 16 × 8 bit |
| Hiệu chỉnh seed B01 | 12/12 cặp hồi quy và 12/12 cặp dạng sóng trùng khớp trước/sau |

T17 là kiểm chứng bằng mô phỏng; phép chứng minh hình thức bổ sung được thực hiện riêng bằng Yosys đối với full, empty, overflow, underflow và rd_data sau reset trong phạm vi mô hình RTL đã thiết lập.

Nguồn: [T15](../results/verification_summary/verification_summary.md), [T16/T17](../results/verification_summary/T16_T17_INDEPENDENT_AUDIT.md), [B01](../results/verification_summary/gvhd_b01/README.md).

## 2. Tài nguyên phần cứng và triển khai vật lý

| Chỉ tiêu tại cấu hình tham chiếu | FIFO A | FIFO B |
|---|---:|---:|
| Số cell sau tổng hợp | 600 | 573 |
| Số flip-flop | 151 | 148 |
| Diện tích cell sau tổng hợp (µm²) | 7130.589 | 6904.122 |
| Magic DRC | 0 | 0 |
| LVS | 0 | 0 |
| Vi phạm fanout | 6 | 6 |

FIFO B giảm 4.50% số cell và 3.18% diện tích cell sau tổng hợp. Không đồng nhất diện tích cell với core area hoặc die area.

B02: ở độ sâu 8, 16, 32 phần tử và độ rộng cố định 8 bit, B giảm lần lượt 2, 3, 4 flip-flop và giảm diện tích cell lần lượt 1.64%, 3.18%, 2.99%. Hai cấu hình độ sâu 8 và 32 chỉ được khảo sát ở bước tổng hợp.

B03: khảo sát sáu lượt triển khai với kích thước nhóm tải CTS 25, 10, 5. Cấu trúc cây clock duy trì 17 bộ đệm, bộ đệm gốc điều khiển 16 bộ đệm nhánh, clock skew danh định 0.06 ns. Mỗi thiết kế vẫn còn 6 vi phạm fanout; chưa xác nhận hoàn thành signoff điện.

Nguồn: [Kết quả vật lý](../results/physical_summary/physical_comparison.md), [B02](../results/ppa_analysis/gvhd_b02/README.md), [B03](../results/physical_summary/gvhd_b03/README.md).

## 3. Phân tích thời gian (A05, A06, A08)

Tại TT, 25 °C, 1.80 V, SPEF danh định và clock uncertainty 0.25 ns, ba phương pháp xác định giới hạn tần số cho kết quả:

| Phương pháp | FIFO A (MHz) | FIFO B (MHz) |
|---|---:|---:|
| Thanh ghi – thanh ghi | 352.34 | 331.60 |
| Có xét I/O cố định 4 ns | 151.08 | 151.85 |
| I/O bằng 20% chu kỳ clock | 305.44 | 309.41 |

Các giá trị 352.34 và 331.60 MHz trong báo cáo và script tham chiếu ban đầu là Fmax thanh ghi – thanh ghi, không gồm đường qua cổng I/O. Fmax với I/O tỷ lệ được xác định từ ngưỡng chu kỳ khảo sát đáp ứng cả setup và hold.

Đường tới hạn thanh ghi – thanh ghi của A nằm trong logic cập nhật bộ đếm (data_count[3] đến data_count[4]); của B nằm trong mạng lựa chọn dữ liệu đọc (read_pointer[0] đến thanh ghi rd_data[6]). Không quy toàn bộ chênh lệch tần số cho kiến trúc RTL.

Kết quả nhỏ nhất qua ba mức ký sinh RC tại 50 MHz:

| Góc PVT | Setup A (ns) | Setup B (ns) | Hold A (ns) | Hold B (ns) |
|---|---:|---:|---:|---:|
| SS | 10.88 | 11.28 | 0.88 | 0.81 |
| TT | 13.33 | 13.37 | 0.34 | 0.30 |
| FF | 14.22 | 14.20 | 0.13 | 0.09 |

Cả hai đáp ứng setup và hold trong chín tổ hợp PVT/RC. FIFO A còn ba vi phạm slew tại SS với RC Max; FIFO B không có vi phạm slew trong các tổ hợp khảo sát. Mỗi kiến trúc có sáu vi phạm fanout. Không đồng nhất đạt setup/hold với thiết kế sạch mọi giới hạn điện hoặc sẵn sàng chế tạo.

Nguồn: [A05/A06](../results/sta_summary/gvhd_a05_a06/README.md), [A08](../results/sta_summary/gvhd_a08/README.md).

## 4. Công suất (A09, A10)

Điều kiện: 50 MHz, TT, 25 °C, 1.80 V, 10.000 chu kỳ đo (200 µs), VCD mức cổng không trễ và SPEF danh định.

| Chế độ hoạt động | FIFO A (mW) | FIFO B (mW) | B giảm (%) |
|---|---:|---:|---:|
| Đọc và ghi liên tục | 0.716 | 0.712 | 0.49 |
| Nạp đầy – xả cạn | 0.613 | 0.596 | 2.83 |
| Nghỉ, clock vẫn hoạt động | 0.573 | 0.561 | 2.03 |

Tỷ lệ giảm được tính trên dữ liệu gốc chưa làm tròn. Báo cáo công suất không dùng VCD tại SS, TT và FF cho thấy không thể khẳng định B luôn tiêu thụ ít công suất hơn A.

Ở chế độ đọc và ghi liên tục, tổng công suất bộ đệm CTS của A/B lần lượt là 176.257/174.717 µW; công suất thanh ghi là 334.575/321.164 µW, và công suất logic còn lại là 204.922/216.369 µW. Ước tính mức đóng góp do giảm ba thanh ghi là 6.264 µW công suất nội tại; không phải đo riêng phần công suất đó.

Công suất là kết quả ước lượng phụ thuộc tải, mô hình ký sinh, bố trí và hoạt động chuyển mạch; VCD không trễ không phản ánh đầy đủ glitch.

Nguồn: [A09](../results/power_analysis/gvhd_a09/README.md), [A10](../results/power_analysis/gvhd_a10/README.md).

## 5. Khảo sát biến thiên PPA (A07)

Năm cấu hình mỗi kiến trúc, mười lượt RTL–GDSII; thay đổi mật độ đặt cell và chu kỳ clock thiết kế, giữ nguyên AREA 0. Tiêu chí đánh giá chung ở 50 MHz.

| Chỉ tiêu | Khoảng FIFO A | Khoảng FIFO B |
|---|---:|---:|
| Fmax thanh ghi – thanh ghi (MHz) | 352.34–378.64 | 327.09–360.19 |
| Fmax với I/O 4 ns (MHz) | 150.44–158.64 | 151.06–155.22 |
| Fmax với I/O bằng 20% chu kỳ (MHz) | 302.18–347.27 | 305.33–327.52 |
| Công suất streaming (mW) | 0.714–0.721 | 0.712–0.738 |

FIFO B duy trì lợi thế diện tích cell sau tổng hợp. Các khoảng biến thiên tần số giới hạn và công suất có phần chồng lấp; chưa xác lập ưu thế tổng thể rõ ràng về hai chỉ tiêu này trong phạm vi cấu hình khảo sát.

Nguồn: [A07](../results/ppa_analysis/gvhd_a07/README.md).

## 6. Kiểm nghiệm tái lập (A11)

| Lần chạy | Commit | Thời gian (s) | Chỉ tiêu phù hợp |
|---|---|---:|---:|
| 1 | da04036 | 463 | 22/22 |
| 2 | da04036 | 351 | 22/22 |
| 3 | da04036 | 292 | 22/22 |
| 4 | 7c6c9fd | 327 | 22/22 |

Bốn lần kiểm nghiệm trên cùng máy tính phát triển đạt 88/88 lượt đối chiếu. Lần cuối sử dụng bản clone sạch; thời gian thực nghiệm không bao gồm toàn bộ thời gian cài đặt hệ điều hành và tải công cụ từ đầu. Chưa kiểm nghiệm trên máy tính vật lý độc lập.

Chương trình tái lập chính (fifo.sh) và demo vẫn đối chiếu bộ chỉ tiêu tham chiếu; việc chạy thành công không tự động chứng minh đã chạy lại toàn bộ thực nghiệm bổ sung A05–A11 và B01–B03. Các gói minh chứng và chương trình thực nghiệm bổ sung được lưu riêng.

Nguồn: [A11](../results/reproduction_summary/gvhd_a11/README.md), [Hướng dẫn tái lập](RTL_TO_GDSII_REPRODUCTION.md).

## 7. Kết luận và phạm vi

FIFO B phù hợp hơn khi ưu tiên giảm diện tích cell sau tổng hợp tại cấu hình tham chiếu 16 × 8 bit, 50 MHz. Cả hai đạt yêu cầu chức năng và setup/hold trong phạm vi kiểm chứng đã thực hiện. Không kết luận B luôn tiết kiệm công suất hơn hoặc A luôn có tần số giới hạn cao hơn.

Xem [tóm tắt và kết luận A13](A13_ABSTRACT_CONCLUSION.md) và [danh mục dữ liệu](PROJECT_DATA_INDEX.md).
