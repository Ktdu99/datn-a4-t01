# HIỆU CHỈNH TÀI LIỆU THAM KHẢO VÀ NGUỒN HÌNH ẢNH

- Mã đề tài: A4-T01.
- Sinh viên: Khổng Thị Dung.
- Mã sinh viên: 21012374.
- Nội dung: Giải trình nhận xét A02 của GVHD.

## 1. Phân loại tài liệu

Mã nguồn, nhật ký kiểm chứng, báo cáo thực nghiệm
và kết quả tái lập của đồ án được phân loại là
dữ liệu nghiên cứu.

Các tài liệu nội bộ trước đây được đánh số [1],
[2] và [13] được chuyển sang phụ lục Mã nguồn
và dữ liệu trong phương án chỉnh sửa báo cáo.

## 2. Hiệu chỉnh nguồn lý thuyết

### FIFO và LIFO

P. Morin, Open Data Structures: An Introduction.
Athabasca University Press, 2013, mục 1.2.1,
trang 5-6.

https://www.aupress.ca/books/120226-open-data-structures/

DOI: 10.15215/aupress/9781927356388.01

### Biểu diễn số nguyên không dấu

J. C. Franchitti, Introduction to Computer Science.
OpenStax, 2024, mục 5.3.

https://openstax.org/books/introduction-computer-science/pages/5-3-machine-level-information-representation

Số bit cần thiết của bộ đếm FIFO được suy ra
từ số trạng thái cần biểu diễn, từ 0 đến DEPTH.

### Con trỏ mở rộng

C. E. Cummings, Simulation and Synthesis Techniques
for Asynchronous FIFO Design, SNUG San Jose, 2002.

https://www.researchgate.net/publication/252160343_Simulation_and_Synthesis_Techniques_for_Asynchronous_FIFO_Design

Bản tài liệu Rev. 1.2 được chính tác giả đăng tải
trên ResearchGate.

Nguyên lý phân biệt trạng thái đầy và rỗng bằng
bit vòng được trình bày tại trang 3.

## 3. Phiên bản tài liệu OpenLane

Commit sử dụng trong đồ án:

ff5509f65b17bfa4068d5336495ab1718987ff69

Tài liệu tham chiếu:

https://github.com/The-OpenROAD-Project/OpenLane/blob/ff5509f65b17bfa4068d5336495ab1718987ff69/docs/source/flow_overview.md

## 4. Nguồn hình ảnh thay thế

### Hình 2.1

Tên: Quy trình triển khai RTL đến GDSII bằng OpenLane.

Nguồn: The OpenROAD Project, OpenLane Architecture.

Tệp hình ảnh tại commit tham chiếu:

https://github.com/The-OpenROAD-Project/OpenLane/blob/ff5509f65b17bfa4068d5336495ab1718987ff69/docs/_static/flow_v1.png

### Hình 3.1

Tên: Sơ đồ nguyên lý FIFO đồng bộ sử dụng bộ đếm
số phần tử.

Nguồn: Xilinx, FIFOs Using Virtex-II Block RAM,
XAPP258, phiên bản 1.4, ngày 07/01/2005,
Figure 1, trang 1.

https://docs.amd.com/v/u/en-US/xapp258

Hình minh họa nguyên lý FIFO sử dụng bộ đếm,
không phải sơ đồ RTL chính xác của FIFO 16 x 8 bit
trong đồ án.

### Hình 3.2

Tên: Nguyên lý xác định trạng thái đầy và rỗng
bằng con trỏ mở rộng.

Nguồn: C. E. Cummings, SNUG San Jose, 2002,
Rev. 1.2, Figure 1, trang 3.

https://www.researchgate.net/figure/FIFO-full-and-empty-conditions_fig1_252160343

Đồ án vận dụng nguyên lý bit vòng trong kiến trúc
FIFO đồng bộ sử dụng một miền clock.

## 5. Nguồn gốc các sơ đồ ban đầu

Ba sơ đồ ban đầu trong docs/figures được tạo
với sự hỗ trợ của AI.

Các hình tham chiếu thay thế được xác định
theo nguồn tài liệu kỹ thuật và bài báo khoa học.

Các tệp SVG ban đầu được giữ lại để bảo toàn
lịch sử tài liệu của dự án.

## 6. Phạm vi chỉnh sửa

Nội dung A02 tập trung vào nguồn tài liệu, hình ảnh
và cách trình bày trích dẫn.

Không thay đổi RTL, testbench, cấu hình EDA
hoặc kết quả thực nghiệm.

Số thứ tự tài liệu tham khảo và số trang được
xác nhận ở bản báo cáo Word hoàn chỉnh.
