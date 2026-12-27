# PHẠM VI ĐÓNG GÓP CỦA ĐỒ ÁN A4-T01

Sinh viên thực hiện: Khổng Thị Dung.

## 1. Kiến thức và công cụ có sẵn

- Nguyên lý hoạt động của bộ nhớ FIFO.
- Phương pháp quản lý FIFO bằng bộ đếm số phần tử.
- Phương pháp sử dụng con trỏ mở rộng để xác định
  trạng thái đầy và rỗng.
- Quy trình thiết kế vi mạch số từ RTL đến GDSII.
- Các công cụ EDA mã nguồn mở.
- PDK SKY130A, thư viện standard cell và bộ luật
  kiểm tra thiết kế vật lý.

Đồ án sử dụng các kiến thức, công nghệ và công cụ
đã có để xây dựng và đánh giá hai kiến trúc FIFO.

## 2. Nội dung tham khảo

- Nguyên lý tổ chức vùng nhớ và quản lý con trỏ FIFO.
- Tài liệu hướng dẫn sử dụng Yosys, OpenLane,
  OpenROAD, OpenSTA, Magic và Netgen.
- Phương pháp phân tích thời gian, công suất và
  đánh giá tài nguyên phần cứng.
- Thông tin kỹ thuật liên quan đến xử lý cảnh báo
  tổng hợp từ OpenLane Issue #2098 và Pull Request #2099.

Theo xác nhận của sinh viên, mã nguồn được xây dựng
với sự hỗ trợ của AI, kết hợp tham khảo nguyên lý
và phương pháp sử dụng công cụ.

## 3. Nội dung thực hiện trong đồ án

- Xây dựng đặc tả chức năng thống nhất cho hai FIFO.
- Xây dựng RTL FIFO A sử dụng bộ đếm và FIFO B sử
  dụng con trỏ mở rộng.
- Xây dựng testbench và mô hình tham chiếu.
- Thực hiện kiểm chứng chức năng, hồi quy,
  kiểm chứng tham số và kiểm chứng tương đương.
- Xây dựng cấu hình và chương trình thực thi EDA.
- Triển khai hai kiến trúc FIFO trên SKY130A.
- Phân tích diện tích, thời gian và công suất.
- Khảo sát ảnh hưởng của các tham số triển khai.
- Khảo sát tài nguyên theo độ sâu bộ nhớ.
- Xây dựng chương trình demo và quy trình tái lập.
- Tổng hợp, giải thích và đối chiếu dữ liệu thực nghiệm.

Phạm vi sử dụng AI được trình bày trong tài liệu
docs/AI_USE_DECLARATION.md.

## 4. Đóng góp chính

Đóng góp của đồ án là xây dựng và đánh giá hai kiến
trúc FIFO đồng bộ có cùng đặc tả chức năng, cùng
điều kiện công nghệ và cùng phương pháp triển khai.

Kết quả thực nghiệm cung cấp số liệu định lượng về
diện tích, hiệu năng và công suất của hai kiến trúc
trong phạm vi cấu hình đã khảo sát.

Đồ án không đề xuất nguyên lý FIFO mới.

## 5. Minh chứng

- rtl/sync_fifo_count.v
- rtl/sync_fifo_pointer.v
- tb/
- scripts/
- openlane/
- results/
- reproducibility/
- demo/
- DECISION_LOG.md
- docs/AI_USE_DECLARATION.md

Lịch sử phát triển được lưu trong Git.

Việc kiểm tra lịch sử và chú thích nguồn hỗ trợ
truy vết quá trình thực hiện, không thay thế
kiểm tra tương đồng mã nguồn.
