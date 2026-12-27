# TÓM TẮT

Bộ đệm FIFO là một khối chức năng phổ biến trong hệ thống số, thực hiện lưu trữ tạm thời và bảo toàn thứ tự dữ liệu. Đồ án nghiên cứu ảnh hưởng của lựa chọn kiến trúc RTL đến công suất, hiệu năng và diện tích thông qua thiết kế hai IP FIFO đồng bộ có cùng dung lượng 16 × 8 bit, trong đó kiến trúc A sử dụng bộ đếm số phần tử và kiến trúc B sử dụng con trỏ mở rộng.

Hai kiến trúc được kiểm chứng chức năng, kiểm chứng tương đương và triển khai từ RTL đến GDSII bằng quy trình EDA mã nguồn mở trên công nghệ SKY130A. Kết quả kiểm chứng không ghi nhận lỗi trong các trường hợp khảo sát. Cả hai thiết kế đáp ứng yêu cầu setup và hold tại tần số 50 MHz trong chín tổ hợp điều kiện công nghệ, điện áp, nhiệt độ và ký sinh đường nối.

Tại cấu hình tham chiếu, FIFO B giảm 4,50% số lượng cell và 3,18% diện tích cell sau tổng hợp so với FIFO A. Trong chế độ đọc và ghi liên tục, tổng công suất ước lượng của hai kiến trúc gần tương đương, lần lượt đạt 0,716 mW và 0,712 mW. Tại cấu hình tham chiếu, tần số giới hạn thanh ghi – thanh ghi của FIFO B thấp hơn FIFO A 5,89%. Kết quả khảo sát năm cấu hình triển khai của mỗi kiến trúc cho thấy các khoảng biến thiên công suất và tần số giới hạn có phần chồng lấp, chưa xác lập được ưu thế rõ ràng về hai chỉ tiêu này.

Cả hai thiết kế có kết quả Magic DRC và LVS bằng 0, nhưng mỗi kiến trúc còn sáu vi phạm giới hạn fanout trên mạng clock. Bốn lần kiểm nghiệm trên cùng hệ thống máy tính đều đạt 22/22 chỉ tiêu đối chiếu với kết quả tham chiếu.

## 5.1. Kết luận theo mục tiêu nghiên cứu

Đồ án đã hoàn thành thiết kế, kiểm chứng và đánh giá hai kiến trúc IP FIFO đồng bộ từ RTL đến GDSII bằng quy trình EDA mã nguồn mở trên công nghệ SKY130A, sử dụng thư viện cell chuẩn sky130_fd_sc_hd. Hai kiến trúc được xây dựng trên cùng đặc tả chức năng, với độ rộng dữ liệu 8 bit, độ sâu bộ nhớ 16 phần tử, cùng giao diện điều khiển và quy tắc thực hiện giao dịch ghi, đọc.

**Về kiểm chứng chức năng**, hai kiến trúc được đánh giá thông qua các trường hợp reset, ghi, đọc, đầy, rỗng, ghi và đọc đồng thời, quay vòng con trỏ và kích thích giả ngẫu nhiên.

Kiểm chứng hồi quy đạt 12/12 lượt với 366.000 phép kiểm tra. Kiểm chứng tham số và kiểm chứng tương đương đạt lần lượt 16/16 và 8/8 lượt, với tổng cộng 365.809 phép kiểm tra, không ghi nhận lỗi. Bộ kiểm thử phát hiện toàn bộ 12 trường hợp lỗi được tạo có chủ đích, tương ứng 24/24 lượt mô phỏng. Kiểm chứng hình thức xác nhận tính tương đương chức năng ở mức RTL tại cấu hình FIFO 16 × 8 bit trong các điều kiện kiểm chứng đã thiết lập.

**Về triển khai vật lý**, cả hai kiến trúc được triển khai thành công từ RTL đến layout GDSII. Quá trình khảo sát năm cấu hình triển khai của mỗi kiến trúc ghi nhận cả mười lượt triển khai có kết quả Magic DRC và LVS bằng 0.

Tại cấu hình tham chiếu, mỗi kiến trúc còn sáu vi phạm giới hạn fanout trên mạng phân phối clock. FIFO A ghi nhận thêm ba vi phạm giới hạn thời gian chuyển mức tín hiệu tại góc công nghệ SS với ký sinh RC Max.

**Về tài nguyên phần cứng**, FIFO A sử dụng 600 cell với diện tích cell sau tổng hợp đạt 7.130,589 µm², trong khi FIFO B sử dụng 573 cell với diện tích đạt 6.904,122 µm². FIFO B giảm 4,50% số lượng cell và 3,18% diện tích cell sau tổng hợp.

Số lượng flip-flop giảm từ 151 xuống 148, phù hợp với mức giảm ba bit trạng thái điều khiển của kiến trúc con trỏ mở rộng. Kết quả tổng hợp tại các độ sâu bộ nhớ 8, 16 và 32 phần tử ghi nhận FIFO B giảm diện tích cell lần lượt 1,64%, 3,18% và 2,99%.

**Về hiệu năng**, tại cấu hình tham chiếu, cả hai kiến trúc đáp ứng các ràng buộc setup và hold tại tần số 50 MHz trong toàn bộ chín tổ hợp PVT và ký sinh RC đã khảo sát.

Tần số giới hạn thanh ghi – thanh ghi của FIFO A và FIFO B lần lượt đạt 352,34 MHz và 331,60 MHz. Khi xét độ trễ giao tiếp đầu vào và đầu ra cố định ở 4 ns, các giá trị tương ứng đạt 151,08 MHz và 151,85 MHz. Trong điều kiện độ trễ giao tiếp bằng 20% chu kỳ clock, tần số giới hạn tương ứng đạt 305,44 MHz và 309,41 MHz.

Kết quả khảo sát năm cấu hình triển khai cho thấy tần số giới hạn thanh ghi – thanh ghi của FIFO A nằm trong khoảng 352,34–378,64 MHz, trong khi FIFO B nằm trong khoảng 327,09–360,19 MHz. Các khoảng biến thiên tần số của hai kiến trúc có phần chồng lấp, chưa xác lập được ưu thế rõ ràng về giới hạn tần số trong phạm vi khảo sát.

**Về công suất**, tại cấu hình tham chiếu, quá trình phân tích được thực hiện ở tần số 50 MHz, góc công nghệ TT, nhiệt độ 25 °C và điện áp nguồn 1,80 V.

Trong chế độ đọc và ghi liên tục, tổng công suất ước lượng của FIFO A và FIFO B lần lượt đạt 0,716 mW và 0,712 mW, với mức chênh lệch 0,49%. Trong chế độ nạp đầy – xả cạn, FIFO B giảm 2,83% tổng công suất ước lượng; trong chế độ nghỉ, mức giảm đạt 2,03%.

Kết quả phân tích theo từng cell xác định các thành phần công suất của mạng clock, thanh ghi và logic còn lại. Khi khảo sát năm cấu hình triển khai trong chế độ đọc và ghi liên tục, công suất của FIFO A nằm trong khoảng 0,714–0,721 mW và FIFO B nằm trong khoảng 0,712–0,738 mW. Các khoảng biến thiên có phần chồng lấp, do đó kết quả chưa xác lập được ưu thế rõ ràng về công suất giữa hai kiến trúc.

**Về khả năng tái lập**, đồ án đã thực hiện bốn lần kiểm nghiệm quy trình thiết kế từ RTL đến GDSII trên cùng hệ thống máy tính phát triển. Mỗi lần kiểm nghiệm đạt 22/22 chỉ tiêu phù hợp với số liệu tham chiếu trong dung sai quy định, tương ứng 88/88 lượt đối chiếu. Bộ mã nguồn, cấu hình EDA, script thực thi và các nhật ký thực nghiệm được lưu trữ trong kho GitHub của đồ án.

Tổng hợp các kết quả, FIFO B được lựa chọn đối với cấu hình tham chiếu 16 × 8 bit hoạt động tại 50 MHz và ưu tiên giảm diện tích cell sau tổng hợp. Cả hai kiến trúc đều đáp ứng các yêu cầu chức năng và thời gian trong phạm vi thực nghiệm.

Đồ án hoàn thành mục tiêu thiết kế, triển khai và đánh giá IP số bằng quy trình EDA mã nguồn mở, cung cấp bộ mã nguồn RTL, kết quả kiểm chứng, layout GDSII, dữ liệu PPA và tài liệu hỗ trợ thực hiện lại quy trình thiết kế.
