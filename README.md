# DATN-A4-T01 — THIẾT KẾ VÀ ĐÁNH GIÁ IP SỐ TỪ RTL ĐẾN GDSII BẰNG QUY TRÌNH EDA MÃ NGUỒN MỞ

**Tên tiếng Anh:** Design and Evaluation of a Digital IP from RTL to GDSII Using an Open-Source ASIC Flow

| Thông tin | Nội dung |
|---|---|
| Mã đề tài | A4-T01 |
| Sinh viên | Khổng Thị Dung |
| Mã sinh viên | 21012374 |
| Giảng viên hướng dẫn | ThS. Đinh Văn Nam |
| Năm học | 2026–2027 |
| Loại đề tài | Đồ án tốt nghiệp |
| Công nghệ | SKY130A |
| Thư viện | sky130_fd_sc_hd |
| Nhánh triển khai | feature/fifo-ip |

---

## 1. BẮT ĐẦU TẠI ĐÂY

Repository cung cấp đầy đủ mã nguồn RTL, testbench, cấu hình thiết kế ASIC, chương trình kiểm chứng, chương trình tái lập tự động, chương trình demo và các báo cáo kết quả của đồ án.

Người sử dụng có thể thực hiện lại toàn bộ quy trình thiết kế trên một máy tính độc lập mà không cần tự viết RTL, testbench hoặc script thực thi.

### 1.1. Dành cho người lần đầu tiếp cận đồ án

Nếu chưa từng sử dụng Ubuntu, Docker, OpenLane hoặc công cụ thiết kế vi mạch, hãy thực hiện theo thứ tự:

| Thứ tự | Tài liệu | Nội dung |
|---:|---|---|
| 1 | [BAT_DAU.md](BAT_DAU.md) | Hướng dẫn bắt đầu dành cho người mới |
| 2 | [EDA_ENVIRONMENT.md](docs/EDA_ENVIRONMENT.md) | Cài đặt hệ điều hành, công cụ và môi trường EDA |
| 3 | [RTL_TO_GDSII_REPRODUCTION.md](docs/RTL_TO_GDSII_REPRODUCTION.md) | Thực hành kiểm chứng và tái lập toàn bộ thiết kế |
| 4 | [demo/README.md](demo/README.md) | Hướng dẫn sử dụng từng chức năng demo |
| 5 | [REPRODUCTION_RESULTS.md](results/reproduction_summary/REPRODUCTION_RESULTS.md) | Đọc kết quả tham chiếu |

### 1.2. Dành cho người đã có kinh nghiệm

Có thể sử dụng trực tiếp phần hướng dẫn chạy nhanh tại mục 9 của tài liệu này.

### 1.3. Dành cho giảng viên và người đánh giá

- [Hướng dẫn giảng viên xem đồ án](HUONG%20DAN.md).
- [Báo cáo tiến độ các tuần](BAO_CAO_TIEN_DO_CAC_TUAN.md).
- [Kịch bản trình diễn bảo vệ](demo/DEFENSE_RUNBOOK.md).
- [Báo cáo minh chứng tái lập từ GitHub](results/reproduction_summary/github_final_validation/README.md).
- [Báo cáo tổng hợp PPA](results/ppa_summary/ppa_comparison.md).

### 1.4. Nguyên tắc thực hiện

Người tái lập chỉ cần:

- Chuẩn bị hệ điều hành.
- Tải repository từ GitHub.
- Cài đặt công cụ bằng các hướng dẫn và script có sẵn.
- Chạy các chương trình đã được cung cấp.
- Quan sát kết quả.
- Đối chiếu kết quả mới với kết quả tham chiếu.
- Lưu minh chứng thực nghiệm.

Không cần tạo thêm file mã nguồn hoặc sao chép RTL từ tài liệu hướng dẫn.

---

## 2. GIỚI THIỆU ĐỀ TÀI

FIFO (First In First Out) là một khối lưu trữ dữ liệu hoạt động theo nguyên tắc dữ liệu được ghi vào trước sẽ được đọc ra trước.

FIFO được sử dụng trong các hệ thống số để lưu trữ tạm thời, điều phối dữ liệu và hỗ trợ trao đổi dữ liệu giữa các khối chức năng.

Đề tài tập trung thiết kế và đánh giá hai kiến trúc FIFO đồng bộ có cùng giao diện, cùng dung lượng lưu trữ và cùng điều kiện triển khai ASIC.

Hai kiến trúc gồm:

- FIFO A — Count-based FIFO.
- FIFO B — Extended-pointer FIFO.

Hai kiến trúc được kiểm chứng chức năng và triển khai từ RTL đến GDSII bằng các công cụ EDA mã nguồn mở.

Kết quả được sử dụng để đánh giá sự đánh đổi giữa diện tích, hiệu năng và công suất.

---

## 3. MỤC TIÊU VÀ PHẠM VI NGHIÊN CỨU

### 3.1. Mục tiêu

- Xây dựng đặc tả FIFO đồng bộ.
- Thiết kế hai kiến trúc RTL.
- Kiểm chứng chức năng bằng testbench.
- Kiểm chứng các trường hợp biên.
- Kiểm chứng khả năng thay đổi tham số.
- Kiểm chứng tương đương chức năng giữa A và B.
- Triển khai thiết kế ASIC trên SKY130A.
- Tạo layout GDSII cho cả hai kiến trúc.
- Kiểm tra DRC, LVS và antenna.
- Phân tích thời gian tĩnh sau đi dây.
- Ước lượng công suất.
- So sánh các chỉ tiêu PPA.
- Xây dựng chương trình demo.
- Xây dựng quy trình tái lập tự động.

### 3.2. Phạm vi

Đề tài tập trung đánh giá PPA cho FIFO đồng bộ có độ rộng dữ liệu 8 bit, độ sâu 16 phần tử và tần số mục tiêu 50 MHz.

Các cấu hình khác được khảo sát trong kiểm chứng tham số và kiểm chứng tương đương chức năng.

Kết quả PPA của cấu hình 8 bit, sâu 16 phần tử không được suy rộng trực tiếp cho các cấu hình khác.

---

## 4. ĐẶC TẢ THIẾT KẾ

| Thông số | Giá trị |
|---|---|
| Loại IP | Synchronous FIFO |
| DATA_WIDTH | 8 bit |
| DEPTH | 16 phần tử |
| Dung lượng lưu trữ | 128 bit |
| Tần số mục tiêu | 50 MHz |
| Chu kỳ clock | 20 ns |
| Reset | Đồng bộ, tích cực mức thấp |
| Cạnh kích hoạt | Cạnh lên |
| Đầu ra đọc | Registered output |
| PDK | SKY130A |
| Standard-cell library | sky130_fd_sc_hd |
| Synthesis strategy | AREA 0 |

Đặc tả đầy đủ:

[docs/specification.md](docs/specification.md)

### 4.1. Giao diện tín hiệu

| Tín hiệu | Hướng | Chức năng |
|---|---|---|
| clk | Input | Xung clock |
| rst_n | Input | Reset |
| wr_en | Input | Yêu cầu ghi |
| rd_en | Input | Yêu cầu đọc |
| wr_data | Input | Dữ liệu ghi |
| rd_data | Output | Dữ liệu đọc |
| full | Output | Báo FIFO đầy |
| empty | Output | Báo FIFO rỗng |
| overflow | Output | Yêu cầu ghi không hợp lệ khi đầy |
| underflow | Output | Yêu cầu đọc không hợp lệ khi rỗng |

### 4.2. Quy tắc hoạt động

- Dữ liệu được ghi khi có yêu cầu ghi và FIFO chưa đầy.
- Dữ liệu được đọc khi có yêu cầu đọc và FIFO chưa rỗng.
- Khi FIFO đầy, yêu cầu ghi không được chấp nhận.
- Khi FIFO rỗng, yêu cầu đọc không được chấp nhận.
- Khi FIFO không đầy và không rỗng, có thể thực hiện đọc và ghi đồng thời.
- Hai kiến trúc sử dụng cùng quy tắc hoạt động để bảo đảm điều kiện so sánh.

---

## 5. HAI KIẾN TRÚC FIFO

### 5.1. FIFO A — Count-based

Mã nguồn:

[rtl/sync_fifo_count.v](rtl/sync_fifo_count.v)

Kiến trúc sử dụng con trỏ ghi, con trỏ đọc và bộ đếm số phần tử đang lưu trữ.

Trạng thái đầy và rỗng được xác định dựa trên giá trị bộ đếm.

![FIFO A Architecture](docs/figures/fifo_a_architecture.svg)

### 5.2. FIFO B — Extended-pointer

Mã nguồn:

[rtl/sync_fifo_pointer.v](rtl/sync_fifo_pointer.v)

Kiến trúc sử dụng con trỏ ghi và con trỏ đọc mở rộng với bit pha.

Trạng thái đầy và rỗng được xác định bằng cách so sánh hai con trỏ.

![FIFO B Architecture](docs/figures/fifo_b_architecture.svg)

### 5.3. So sánh cấu trúc

| Thành phần | FIFO A | FIFO B |
|---|---:|---:|
| Dung lượng lưu trữ | 128 bit | 128 bit |
| Con trỏ ghi | 4 bit | 5 bit |
| Con trỏ đọc | 4 bit | 5 bit |
| Bộ đếm occupancy | 5 bit | Không sử dụng |
| Tổng bit con trỏ và bộ đếm | 13 bit | 10 bit |

Số bit trên chỉ xét các thành phần con trỏ và bộ đếm, không phải tổng số bit trạng thái của toàn bộ thiết kế.

Hai kiến trúc có cùng giao diện và chức năng nhưng khác nhau về phương pháp quản lý trạng thái đầy và rỗng.

---

## 6. QUY TRÌNH THIẾT KẾ TỔNG THỂ

![ASIC RTL to GDSII Flow](docs/figures/asic_rtl_to_gdsii_flow.svg)

Quy trình triển khai gồm:

1. Xây dựng đặc tả.
2. Thiết kế RTL.
3. Xây dựng testbench.
4. Kiểm chứng chức năng.
5. Kiểm chứng tham số T16.
6. Kiểm chứng tương đương T17.
7. Tổng hợp logic.
8. Floorplanning.
9. Placement.
10. Clock Tree Synthesis.
11. Routing.
12. Trích xuất ký sinh.
13. Kiểm tra DRC, LVS và antenna.
14. Xuất layout GDSII.
15. Phân tích STA sau đi dây.
16. Mô phỏng mức cổng.
17. Phân tích công suất.
18. So sánh PPA.
19. Đối chiếu kết quả tham chiếu.

Các bước được tích hợp trong chương trình tái lập tự động.

---

## 7. CẤU TRÚC REPOSITORY

| Thư mục hoặc file | Chức năng |
|---|---|
| rtl/ | Mã nguồn RTL FIFO A/B |
| tb/ | Testbench và mô hình tham chiếu |
| sim/ | Nhật ký và waveform mô phỏng |
| constraints/ | Ràng buộc thiết kế |
| synthesis/ | Dữ liệu liên quan đến tổng hợp |
| openlane/ | Cấu hình triển khai ASIC |
| scripts/ | Script kiểm chứng và phân tích |
| reproducibility/ | Cài đặt và kiểm tra môi trường tái lập |
| results/ | Báo cáo và minh chứng tham chiếu |
| docs/ | Tài liệu kỹ thuật |
| demo/ | Chương trình demo |
| fifo.sh | Chương trình điều phối tái lập |
| BAT_DAU.md | Hướng dẫn người mới |
| README.md | Trang chủ đồ án |

### 7.1. Các file RTL chính

```text
rtl/sync_fifo_count.v
rtl/sync_fifo_pointer.v
```

### 7.2. Các chương trình thực thi chính

```text
fifo.sh
scripts/run_sim_a.sh
scripts/run_sim_b.sh
scripts/run_evidence_regression.py
scripts/run_t16_parameter_matrix.py
scripts/run_t17_equivalence_matrix.py
scripts/run_rtl2gds_ab.sh
scripts/run_fifo_openlane.sh
scripts/run_postroute_sta.sh
scripts/run_power_streaming.sh
scripts/run_power_analysis.sh
scripts/check_reproduced_results.py
demo/run_demo.sh
```

### 7.3. Các file quản lý môi trường

```text
reproducibility/
├── install_tools.sh
├── install_gui.sh
├── setup_eda.sh
├── check_environment.sh
├── versions.sh
├── input.sha256
└── view_results.sh
```

Các file trên đã được cung cấp trong repository.

Người sử dụng không cần tự tạo lại các chương trình này.

---

## 8. MÔI TRƯỜNG VÀ CÔNG CỤ

### 8.1. Yêu cầu máy tính

Khuyến nghị sử dụng:

| Thành phần | Cấu hình khuyến nghị |
|---|---|
| Hệ điều hành | Ubuntu hoặc WSL2 Ubuntu |
| Kiến trúc CPU | x86_64 |
| CPU | Từ 4 luồng xử lý trở lên |
| RAM | 16 GB |
| Dung lượng trống | Từ 50 GB |
| Internet | Cần thiết khi cài đặt và tải công cụ |
| Đồ họa | Hỗ trợ GTKWave và KLayout |

Đây là cấu hình khuyến nghị để thực hành, không phải cấu hình tối thiểu đã được xác nhận bằng kiểm nghiệm.

### 8.2. Công cụ sử dụng

| Công cụ | Chức năng |
|---|---|
| Ubuntu | Môi trường thực thi |
| Git | Tải và quản lý mã nguồn |
| Python 3 | Điều phối kiểm chứng và xử lý kết quả |
| Icarus Verilog | Biên dịch RTL và testbench |
| VVP | Thực thi mô phỏng |
| GTKWave | Quan sát dạng sóng |
| Docker | Môi trường thực thi công cụ EDA |
| OpenLane | Điều phối quy trình ASIC |
| Yosys | Tổng hợp logic |
| OpenROAD | Thiết kế vật lý |
| OpenSTA | Phân tích thời gian tĩnh |
| Magic | Xử lý layout và kiểm tra DRC |
| Netgen | Kiểm tra LVS |
| Ciel | Quản lý PDK |
| SKY130A | Bộ dữ liệu công nghệ |
| KLayout | Quan sát layout GDSII |

### 8.3. Quản lý phiên bản

Phiên bản OpenLane, Docker image và PDK được quản lý tại:

[reproducibility/versions.sh](reproducibility/versions.sh)

Kiểm tra cấu hình bằng lệnh:

```bash
bash fifo.sh info
```

Không tự ý thay đổi phiên bản OpenLane, PDK hoặc Docker image nếu mục tiêu là đối chiếu với kết quả tham chiếu.

### 8.4. Hướng dẫn cài đặt đầy đủ

[docs/EDA_ENVIRONMENT.md](docs/EDA_ENVIRONMENT.md)

---

## 9. QUICK START — HƯỚNG DẪN CHẠY TỪ MÁY TÍNH MỚI

Các lệnh trong mục này dành cho người thực hiện tái lập trên máy tính độc lập.

### Bước 1. Chuẩn bị Ubuntu

Nếu máy tính chưa có Ubuntu, thực hiện hướng dẫn cài Ubuntu hoặc WSL2 tại:

[BAT_DAU.md](BAT_DAU.md)

Sau khi mở Terminal Ubuntu, kiểm tra:

```bash
cat /etc/os-release
uname -m
free -h
df -h "$HOME"
```

Mục đích: xác định hệ điều hành, kiến trúc CPU, RAM và dung lượng lưu trữ.

### Bước 2. Cài đặt Git

```bash
sudo apt update
sudo apt install -y git ca-certificates
```

Kiểm tra:

```bash
git --version
```

Kết quả kỳ vọng: Terminal hiển thị phiên bản Git.

### Bước 3. Tải đồ án từ GitHub

```bash
cd ~

git clone --branch feature/fifo-ip --single-branch \
https://github.com/Ktdu99/datn-a4-t01.git

cd ~/datn-a4-t01
```

Đối với phiên bản hồ sơ nộp A04, thay đối số `feature/fifo-ip` của lệnh clone bằng tên tag ghi trong báo cáo. Sau khi tải, đối chiếu `git rev-parse HEAD` với mã commit chính thức. Ở tag, Git có thể ở trạng thái detached HEAD (tên nhánh trống); đây là trạng thái bình thường. Nhánh phát triển không thay thế phiên bản hồ sơ đã cố định.

Nếu đã tải repository, sử dụng thư mục hiện có thay vì clone trùng.

Kiểm tra:

```bash
pwd
git branch --show-current
git log -1 --oneline
git status --short
```

Kết quả kỳ vọng:

- Đang đứng tại thư mục gốc đồ án.
- Nhánh hiện tại là feature/fifo-ip nếu tải bản phát triển; nếu tải tag nộp hồ sơ, kiểm tra commit thay vì tên nhánh.
- Terminal hiển thị mã commit.
- Repository mới tải không có thay đổi ngoài dự kiến.

Ghi lại mã commit trước khi thực nghiệm.

### Bước 4. Xem các lệnh được hỗ trợ

```bash
bash fifo.sh help
```

Terminal hiển thị danh sách lệnh cài đặt, kiểm tra, mô phỏng, tái lập và quan sát kết quả.

### Bước 5. Cài công cụ cơ bản

```bash
bash fifo.sh install
```

Chương trình gọi:

```text
reproducibility/install_tools.sh
```

Mục đích: cài đặt các công cụ cơ bản phục vụ mô phỏng và xử lý dữ liệu.

Kết quả kỳ vọng:

```text
BASIC_TOOLS_INSTALLATION_PASS
```

### Bước 6. Cài công cụ đồ họa

```bash
bash fifo.sh gui
```

Chương trình gọi:

```text
reproducibility/install_gui.sh
```

Các công cụ đồ họa phục vụ quan sát waveform và layout gồm GTKWave và KLayout.

Kiểm tra:

```bash
command -v gtkwave
command -v klayout
```

Kết quả kỳ vọng: Terminal hiển thị đường dẫn chương trình đã cài đặt.

### Bước 7. Mô phỏng thử FIFO A/B

```bash
bash fifo.sh quick
```

Chương trình gọi:

```text
demo/run_demo_verification.sh
```

Cấu hình:

```text
SEED=1
RANDOM_CYCLES=300
```

Chương trình biên dịch RTL và testbench, thực hiện mô phỏng mới cho FIFO A và FIFO B, sau đó kiểm tra nhật ký.

Kết quả kỳ vọng:

```text
DEMO_A_PASS
DEMO_B_PASS
DEMO_LOG_VALIDATION_PASS
FIFO_AB_DEMO_PASS
```

### Bước 8. Kiểm chứng RTL mở rộng

```bash
bash fifo.sh rtl
```

Chương trình thực hiện:

- Kiểm chứng chức năng cơ bản.
- Kiểm chứng tham số T16.
- Kiểm chứng tương đương T17.

Kết quả kỳ vọng:

```text
T16_PARAMETER_MATRIX_PASS
T17_EQUIVALENCE_MATRIX_PASS
RTL_MATRIX_COMPLETE
```

Bước này giúp người sử dụng kiểm tra riêng RTL trước khi triển khai vật lý.

Quy trình full cũng thực hiện lại các nội dung kiểm chứng tương ứng.

### Bước 9. Cài đặt Docker

Thực hiện theo hướng dẫn dành cho Ubuntu hoặc WSL2 tại:

[docs/EDA_ENVIRONMENT.md](docs/EDA_ENVIRONMENT.md)

Kiểm tra:

```bash
docker --version
docker info
docker run --rm hello-world
```

Kết quả kỳ vọng: Docker Engine hoạt động và có thể chạy container.

Không chuyển sang bước tiếp theo nếu Docker chưa hoạt động.

### Bước 10. Chuẩn bị OpenLane và SKY130A

```bash
bash fifo.sh setup
```

Chương trình gọi:

```text
reproducibility/setup_eda.sh
```

Script tự động chuẩn bị các thành phần EDA theo cấu hình tham chiếu của dự án.

Các thành phần gồm:

- OpenLane.
- Docker image tương ứng.
- Công cụ quản lý PDK.
- SKY130A.
- Thư viện sky130_fd_sc_hd.

Kết quả kỳ vọng:

```text
EDA_SETUP_PASS
ENV_READY
```

Quá trình tải công cụ có thể mất nhiều thời gian tùy tốc độ mạng và cấu hình máy.

### Bước 11. Kiểm tra toàn bộ môi trường

```bash
bash fifo.sh check
```

Chương trình gọi:

```text
reproducibility/check_environment.sh
```

Mục đích:

- Kiểm tra công cụ thực thi.
- Kiểm tra Docker.
- Kiểm tra OpenLane.
- Kiểm tra PDK.
- Kiểm tra cấu hình tham chiếu.
- Kiểm tra tính toàn vẹn của các file đầu vào.

Kết quả kỳ vọng:

```text
SOURCE_INTEGRITY_PASS
REPRODUCTION_ENVIRONMENT_PASS
```

### Bước 12. Tái lập toàn bộ đồ án

```bash
bash fifo.sh full
```

Chương trình gọi:

```text
scripts/run_rtl2gds_ab.sh
```

Quy trình tự động thực hiện kiểm chứng RTL, tổng hợp, thiết kế vật lý, tạo GDSII, STA, phân tích công suất và đối chiếu kết quả.

Kết quả kỳ vọng:

```text
FUNCTIONAL_EVIDENCE_PASS
REPRODUCTION_VALIDATION_PASS
FULL_RTL_TO_GDSII_REPRODUCTION_PASS
FIFO_AB_COMPLETE
```

Không cần tự viết RTL, testbench, script tổng hợp hoặc script OpenLane.

### Bước 13. Xác định kết quả mới

```bash
RUN_DIR="$(cat "$HOME/fifo_latest_full_reproduction.txt")"

echo "$RUN_DIR"

ls -lh "$RUN_DIR"
```

Kiểm tra lần chạy đã hoàn thành:

```bash
grep -F 'FULL_RTL_TO_GDSII_REPRODUCTION_PASS' \
"$RUN_DIR/logs/full_reproduction.log"
```

File fifo_latest_full_reproduction.txt chỉ xác định thư mục lần chạy gần nhất.

Cần kiểm tra nhật ký để xác nhận lần chạy đó thành công.

### Bước 14. Đọc báo cáo kết quả mới

```bash
less "$RUN_DIR/reproduction_summary/REPRODUCTION_RESULTS.md"
```

Đọc nhật ký đối chiếu:

```bash
less "$RUN_DIR/reproduction_summary/reproduction_validation.log"
```

Nhấn q để thoát trình đọc less.

Kết quả kỳ vọng: 22 chỉ tiêu được đối chiếu và đạt MATCH trong dung sai quy định.

### Bước 15. Quan sát layout GDSII mới

```bash
bash fifo.sh view
```

Chương trình gọi:

```text
reproducibility/view_results.sh
```

KLayout được sử dụng để mở layout GDSII của FIFO A và FIFO B từ lần tái lập mới nhất.

Kiểm tra tên top cell:

```text
sync_fifo_count
sync_fifo_pointer
```

Nếu không mở được cửa sổ đồ họa, xem phần xử lý lỗi trong tài liệu môi trường EDA.

### Bước 16. Sử dụng chương trình demo

```bash
bash demo/run_demo.sh
```

Chương trình hiển thị menu tương tác để kiểm chứng, quan sát và giải thích kết quả.

Hướng dẫn chi tiết:

[demo/README.md](demo/README.md)

---

## 10. TỔNG HỢP CÁC LỆNH THỰC THI

| Lệnh | Chức năng |
|---|---|
| bash fifo.sh help | Xem danh sách lệnh |
| bash fifo.sh info | Xem cấu hình và phiên bản |
| bash fifo.sh install | Cài công cụ cơ bản |
| bash fifo.sh gui | Cài công cụ đồ họa |
| bash fifo.sh quick | Kiểm chứng nhanh A/B |
| bash fifo.sh rtl | Kiểm chứng RTL, T16 và T17 |
| bash fifo.sh setup | Chuẩn bị OpenLane và PDK |
| bash fifo.sh check | Kiểm tra môi trường |
| bash fifo.sh full | Tái lập toàn bộ đồ án |
| bash fifo.sh view | Mở layout mới |
| bash demo/run_demo.sh | Mở menu demo |
| bash demo/run_demo.sh --quick | Kiểm tra demo nhanh |
| bash demo/run_demo.sh --full | Kiểm tra demo mở rộng |

Tất cả các lệnh được thực hiện từ thư mục gốc repository.

Lưu ý: bash fifo.sh full và bash demo/run_demo.sh --full có phạm vi thực hiện khác nhau.

---

## 11. KIỂM CHỨNG CHỨC NĂNG RIÊNG LẺ

Ngoài chương trình điều phối fifo.sh, người sử dụng có thể khảo sát từng chương trình kiểm chứng.

### 11.1. Mô phỏng FIFO A

```bash
bash scripts/run_sim_a.sh
```

Mã nguồn được kiểm chứng:

```text
rtl/sync_fifo_count.v
```

### 11.2. Mô phỏng FIFO B

```bash
bash scripts/run_sim_b.sh
```

Mã nguồn được kiểm chứng:

```text
rtl/sync_fifo_pointer.v
```

Hai script sử dụng mặc định SEED=20260924 và RANDOM_CYCLES=10000.

Có thể thực hiện kiểm chứng ngắn hơn:

```bash
SEED=1 RANDOM_CYCLES=300 bash scripts/run_sim_a.sh
```

```bash
SEED=1 RANDOM_CYCLES=300 bash scripts/run_sim_b.sh
```

### 11.3. Regression nhiều seed

```bash
python3 scripts/run_evidence_regression.py
```

Chương trình kiểm chứng hai kiến trúc với sáu seed:

```text
1
2
3
4
5
20260924
```

Kết quả tham chiếu:

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Số seed | 6 | 6 |
| Random cycles mỗi seed | 10000 | 10000 |
| Số lượt PASS | 6/6 | 6/6 |
| Số lỗi | 0 | 0 |

### 11.4. Kiểm chứng T16

```bash
python3 scripts/run_t16_parameter_matrix.py
```

Kiểm chứng bốn cấu hình DATA_WIDTH và DEPTH:

| DATA_WIDTH | DEPTH |
|---:|---:|
| 8 | 8 |
| 8 | 16 |
| 8 | 32 |
| 16 | 16 |

Kết quả tham chiếu:

```text
16/16 PASS
104824 checks
0 errors
```

### 11.5. Kiểm chứng T17

```bash
python3 scripts/run_t17_equivalence_matrix.py
```

Chương trình so sánh hai kiến trúc dưới cùng kích thích và đối chiếu với mô hình tham chiếu.

Kết quả tham chiếu:

```text
8/8 PASS
260985 checks
0 errors
```

Các script thực thi trực tiếp có thể tạo hoặc cập nhật dữ liệu trong thư mục làm việc.

Nếu cần hạn chế ảnh hưởng đến minh chứng trong repository, ưu tiên chương trình demo có workspace riêng hoặc quy trình tái lập full.

---

## 12. CÁC CÔNG ĐOẠN TÁI LẬP TỰ ĐỘNG

Lệnh:

```bash
bash fifo.sh full
```

thực hiện quy trình gồm 14 công đoạn chính.

| Công đoạn | Nội dung | Kết quả |
|---:|---|---|
| 1 | Kiểm tra môi trường | Xác nhận điều kiện thực thi |
| 2 | Chuẩn bị workspace độc lập | Mã nguồn và cấu hình |
| 3 | Kiểm chứng chức năng A/B | Nhật ký mô phỏng |
| 4 | Kiểm chứng T16 | Ma trận tham số |
| 5 | Kiểm chứng T17 | Ma trận tương đương |
| 6 | Triển khai FIFO A | Layout GDSII A |
| 7 | Triển khai FIFO B | Layout GDSII B |
| 8 | Thu thập kết quả vật lý | Báo cáo và minh chứng |
| 9 | Chuẩn bị dữ liệu phân tích | Netlist, DEF, SDC, SPEF |
| 10 | Post-route STA | Báo cáo thời gian |
| 11 | Gate-level streaming | VCD hoạt động chuyển mạch |
| 12 | Power analysis | Báo cáo công suất |
| 13 | Kiểm tra tính toàn vẹn | SHA256 |
| 14 | Đối chiếu kết quả | Báo cáo 22 chỉ tiêu |

Trong công đoạn triển khai FIFO A và FIFO B, OpenLane thực hiện các bước tổng hợp logic, floorplanning, placement, CTS, routing và các bước kiểm tra vật lý tương ứng.

Hướng dẫn quan sát và phân tích từng công đoạn:

[docs/RTL_TO_GDSII_REPRODUCTION.md](docs/RTL_TO_GDSII_REPRODUCTION.md)

---

## 13. VỊ TRÍ LƯU KẾT QUẢ TÁI LẬP

Mỗi lần chạy full tạo một thư mục riêng có dạng:

```text
~/fifo-full-reproduction-XXXXXXXX/
```

Cấu trúc kết quả chính:

```text
fifo-full-reproduction-XXXXXXXX/
├── project/
├── environment/
├── logs/
├── analysis/
├── comparison/
└── reproduction_summary/
    ├── environment/
    ├── verification/
    ├── synthesis/
    ├── physical/
    ├── sta/
    ├── power/
    ├── integrity/
    ├── REPRODUCTION_RESULTS.md
    └── reproduction_validation.log
```

Các thư mục thực tế có thể có thêm dữ liệu trung gian.

Xác định lần chạy mới nhất:

```bash
RUN_DIR="$(cat "$HOME/fifo_latest_full_reproduction.txt")"
```

Xem nhật ký toàn bộ quy trình:

```bash
less "$RUN_DIR/logs/full_reproduction.log"
```

Xem các file minh chứng:

```bash
find "$RUN_DIR/reproduction_summary" -type f | sort
```

### 13.1. Nhật ký chương trình điều phối

Các lần chạy fifo.sh được ghi nhật ký tại:

```text
~/fifo-reproduction-logs/
```

Kiểm tra:

```bash
ls -lt "$HOME/fifo-reproduction-logs/"
```

### 13.2. Nhật ký chương trình demo

Các phiên demo được lưu tại:

```text
~/fifo-demo-logs/
```

Kiểm tra:

```bash
ls -lt "$HOME/fifo-demo-logs/"
```

### 13.3. Phân biệt kết quả mới và kết quả tham chiếu

| Vị trí | Ý nghĩa |
|---|---|
| results/ trong repository | Báo cáo và minh chứng tham chiếu đã lưu |
| fifo-full-reproduction-XXXXXXXX | Kết quả được tạo bởi lần chạy full |
| fifo-reproduction-logs | Nhật ký chương trình fifo.sh |
| fifo-demo-logs | Nhật ký và dữ liệu phiên demo |

Không sử dụng báo cáo tham chiếu để thay thế kết quả mới khi xác nhận khả năng tái lập.

---

## 14. CHƯƠNG TRÌNH DEMO

Khởi động:

```bash
bash demo/run_demo.sh
```

### 14.1. Danh sách chức năng

| Menu | Chức năng | Phạm vi |
|---:|---|---|
| 1 | Kiểm tra môi trường | Kiểm tra trực tiếp |
| 2 | Kiểm chứng FIFO A/B | Mô phỏng mới |
| 3 | Waveform GTKWave | VCD đã lưu |
| 4 | Layout FIFO A | GDSII đã lưu |
| 5 | Layout FIFO B | GDSII đã lưu |
| 6 | Layout đồng thời A/B | GDSII đã lưu |
| 7 | So sánh PPA | Báo cáo tham chiếu |
| 8 | Demo dự phòng | Minh chứng đã lưu |
| 9 | Kiểm tra tự động nhanh | Kiểm chứng và báo cáo |
| 10 | Giới thiệu đề tài | Thông tin thiết kế |
| 11 | So sánh kiến trúc | Thông tin thiết kế |
| 12 | Kiểm chứng T16 | Mô phỏng mới |
| 13 | Kiểm chứng T17 | Mô phỏng mới |
| 14 | Báo cáo vật lý và STA | Báo cáo tham chiếu |
| 15 | Kiểm tra tự động mở rộng | Kiểm chứng và báo cáo |
| 0 | Thoát | Kết thúc |

### 14.2. Quan sát waveform

![FIFO A/B Waveform](demo/screenshots/01_gtkwave_fifo_ab.png)

Hình trên là minh chứng dạng sóng tham chiếu đã lưu.

### 14.3. Quan sát layout FIFO A

![FIFO A Layout](demo/screenshots/02_klayout_fifo_a.png)

### 14.4. Quan sát layout FIFO B

![FIFO B Layout](demo/screenshots/03_klayout_fifo_b.png)

Các hình layout trên là minh chứng tham chiếu, không phải layout mới được tạo trên máy người đọc.

### 14.5. Hướng dẫn chi tiết

- [Hướng dẫn chương trình demo](demo/README.md).
- [Kịch bản bảo vệ](demo/DEFENSE_RUNBOOK.md).
- [Hướng dẫn Layout và PPA](demo/DEMO3_LAYOUT_PPA.md).
- [Phương án dự phòng](demo/FALLBACK.md).

---

## 15. KẾT QUẢ KIỂM CHỨNG THAM CHIẾU

### 15.1. Functional verification

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Regression | 6/6 PASS | 6/6 PASS |
| Random cycles mỗi seed | 10000 | 10000 |
| Errors | 0 | 0 |

Tổng cộng: 12/12 lượt regression đạt PASS.

### 15.2. Kiểm chứng mở rộng

| Chỉ tiêu | T16 | T17 | Tổng |
|---|---:|---:|---:|
| Số lượt PASS | 16 | 8 | 24 |
| Tổng chu kỳ | 34920 | 17383 | 52303 |
| Tổng phép kiểm tra | 104824 | 260985 | 365809 |
| Errors | 0 | 0 | 0 |

Báo cáo:

[Báo cáo kiểm tra và đối chiếu T16/T17](results/verification_summary/T16_T17_INDEPENDENT_AUDIT.md)

T17 là kiểm chứng tương đương dựa trên mô phỏng, không phải formal equivalence verification.

Kiểm chứng B01 bổ sung phát hiện 12/12 lỗi có chủ đích (24/24 lượt mô phỏng); phép chứng minh hình thức bằng Yosys đạt bước cơ sở và quy nạp ở cấu hình 16 × 8 bit. Hiệu chỉnh seed được xác minh bằng 12/12 cặp hồi quy và 12/12 cặp dạng sóng trùng khớp. Xem [minh chứng B01](results/verification_summary/gvhd_b01/README.md).

---

## 16. KẾT QUẢ THIẾT KẾ VẬT LÝ

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Synthesis cells | 600 | 573 |
| Mapped area (µm²) | 7130.5888 | 6904.1216 |
| Die area (mm²) | 0.025295 | 0.024573 |
| Core area (µm²) | 20169.344 | 19462.416 |
| Physical cells | 2425 | 2345 |
| Wire length (µm) | 18677 | 18170 |
| Via count | 4905 | 4609 |

### 16.1. Kiểm tra vật lý

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Magic DRC violations | 0 | 0 |
| LVS errors | 0 | 0 |
| Antenna violations | 0 | 0 |
| Clock fanout violations | 6 | 6 |

DRC, LVS và antenna đạt theo báo cáo tham chiếu.

Tuy nhiên, mỗi kiến trúc vẫn còn 6 vi phạm giới hạn fanout trên mạng clock.

Các vi phạm này được ghi nhận là ngoại lệ QoR và chưa được xử lý triệt để.

Báo cáo:

[physical_comparison.md](results/physical_summary/physical_comparison.md)

---

## 17. KẾT QUẢ PHÂN TÍCH THỜI GIAN STA

Điều kiện phân tích:

- SKY130A.
- sky130_fd_sc_hd.
- TT.
- 1.80 V.
- 25°C.
- Nominal SPEF.
- Clock mục tiêu 50 MHz.
- Chu kỳ clock 20 ns.

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Setup WNS (ns) | +13.3809 | +13.4146 |
| Setup TNS (ns) | 0 | 0 |
| Hold WNS (ns) | +0.3404 | +0.3017 |
| Hold TNS (ns) | 0 | 0 |
| Chu kỳ tối thiểu thanh ghi – thanh ghi (ns) | 2.84 | 3.02 |
| Fmax thanh ghi – thanh ghi (MHz) | 352.34 | 331.60 |
| Fmax có xét I/O cố định 4 ns (MHz) | 151.08 | 151.85 |
| Fmax với I/O bằng 20% chu kỳ (MHz) | 305.44 | 309.41 |

Cả hai kiến trúc đáp ứng yêu cầu setup và hold tại tần số mục tiêu 50 MHz trong điều kiện phân tích đã khảo sát.

FIFO A có Fmax thanh ghi – thanh ghi cao hơn; khi xét thêm I/O, FIFO B nhỉnh hơn trong hai điều kiện ràng buộc đã khảo sát. Các giá trị Fmax là kết quả STA, không phải tần số đo trên chip thực tế.

A06 xác định đường tới hạn của A thuộc logic cập nhật bộ đếm, còn của B thuộc mạng lựa chọn dữ liệu đọc. Không quy toàn bộ chênh lệch cho RTL.

A08 xác nhận cả hai đáp ứng setup/hold tại 50 MHz trong chín tổ hợp PVT–RC. FIFO A còn ba vi phạm slew tại SS/RC Max; mỗi thiết kế còn sáu vi phạm fanout.

- [A05/A06 – Fmax và đường tới hạn](results/sta_summary/gvhd_a05_a06/README.md).
- [A08 – Phân tích đa góc PVT](results/sta_summary/gvhd_a08/README.md).

Báo cáo:

[sta_comparison.md](results/sta_summary/sta_comparison.md)

---

## 18. KẾT QUẢ PHÂN TÍCH CÔNG SUẤT

Điều kiện phân tích:

| Thông số | Giá trị |
|---|---|
| Clock | 50 MHz |
| PVT corner | TT |
| Điện áp | 1.80 V |
| Nhiệt độ | 25°C |
| Chế độ hoạt động | Đọc–ghi liên tục, nạp đầy–xả cạn, nghỉ |
| Số chu kỳ đo mỗi chế độ | 10000 |
| Switching activity | Gate-level zero-delay VCD |
| Ký sinh | Nominal SPEF |

Kết quả:

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Internal power (mW) | 0.4939972 | 0.4885781 |
| Switching power (mW) | 0.2217526 | 0.2236671 |
| Total power (mW) | 0.7157553 | 0.7122506 |

FIFO B có tổng công suất ước lượng thấp hơn khoảng 0.49% trong điều kiện phân tích đã sử dụng.

Bảng trên là kết quả tham chiếu cho chế độ đọc và ghi liên tục. Kết quả A09 ở ba chế độ:

| Chế độ hoạt động | FIFO A (mW) | FIFO B (mW) | B giảm (%) |
|---|---:|---:|---:|
| Đọc và ghi liên tục | 0.716 | 0.712 | 0.49 |
| Nạp đầy – xả cạn | 0.613 | 0.596 | 2.83 |
| Nghỉ | 0.573 | 0.561 | 2.03 |

A10 phân loại công suất theo mạng clock, thanh ghi và logic còn lại. Chênh lệch tổng công suất phụ thuộc tải và kết quả triển khai, chưa xác lập ưu thế chung.

- [A09 – Công suất nhiều chế độ tải](results/power_analysis/gvhd_a09/README.md).
- [A10 – Công suất theo từng cell](results/power_analysis/gvhd_a10/README.md).

Kết quả không đại diện cho mọi workload hoặc công suất đo trên silicon thực tế.

Báo cáo:

[power_comparison.md](results/power_summary/power_comparison.md)

---

## 19. SO SÁNH PPA

| Chỉ tiêu | FIFO A | FIFO B | Mức giảm B so với A |
|---|---:|---:|---:|
| Synthesis cells | 600 | 573 | 4.50% |
| Mapped area (µm²) | 7130.5888 | 6904.1216 | 3.18% |
| Fmax thanh ghi – thanh ghi (MHz) | 352.34 | 331.60 | 5.89% |
| Tổng công suất streaming (mW) | 0.7157553 | 0.7122506 | 0.49% |

Công thức:

```text
Reduction (%) = (A - B) / A × 100
```

Giá trị dương nghĩa là chỉ tiêu của FIFO B nhỏ hơn FIFO A.

![PPA Comparison](docs/figures/ppa_ab_normalized.png)

### 19.1. Nhận xét về diện tích

FIFO B giảm 27 standard cell và giảm khoảng 3.18% diện tích standard cell sau tổng hợp và ánh xạ công nghệ.

Mức giảm 3.18% không phải mức giảm die area hoặc kích thước hình ảnh layout.

### 19.2. Nhận xét về hiệu năng

Ở cấu hình tham chiếu, Fmax thanh ghi – thanh ghi của B thấp hơn A 5.89%, nhưng khi xét I/O, thứ tự thay đổi. Cả hai đáp ứng 50 MHz trong chín tổ hợp PVT–RC đã khảo sát. Các khoảng biến thiên tần số trong năm cấu hình triển khai chồng lấp nhau.

### 19.3. Nhận xét về công suất

FIFO B giảm khoảng 0.49% tổng công suất ước lượng so với FIFO A trong workload streaming đã khảo sát.

### 19.4. Kết luận

Không có kiến trúc vượt trội tuyệt đối trên mọi chỉ tiêu PPA.

FIFO B phù hợp khi ưu tiên giảm diện tích cell sau tổng hợp tại cấu hình 16 × 8 bit và 50 MHz. Khảo sát A07 (năm cấu hình mỗi kiến trúc) cho thấy khoảng biến thiên công suất và tần số giới hạn chồng lấp, chưa có ưu thế rõ ràng cho hai chỉ tiêu này. B02 xác nhận lợi thế diện tích sau tổng hợp ở độ sâu 8, 16 và 32.

Việc lựa chọn kiến trúc phụ thuộc vào mục tiêu tối ưu của ứng dụng.

- [A07 – Khảo sát biến thiên PPA](results/ppa_analysis/gvhd_a07/README.md).
- [B02 – Khảo sát diện tích theo độ sâu](results/ppa_analysis/gvhd_b02/README.md).
- [B03 – Khảo sát mạng clock](results/physical_summary/gvhd_b03/README.md).
- [Tổng hợp toàn bộ kết quả bổ sung](docs/KET_QUA_TONG_HOP.md).

### 19.5. Nguồn số liệu

- [Báo cáo PPA tổng hợp](results/ppa_summary/ppa_comparison.md).
- [Phân tích cell và timing](results/ppa_root_cause/cell_and_timing_comparison.md).
- [Báo cáo STA](results/sta_summary/sta_comparison.md).
- [Báo cáo công suất](results/power_summary/power_comparison.md).
- [Báo cáo vật lý](results/physical_summary/physical_comparison.md).

Cần phân biệt đường setup được báo cáo đầu tiên với đường quyết định Fmax; không suy diễn rằng hai đường này luôn giống nhau.

---

## 20. MINH CHỨNG KHẢ NĂNG TÁI LẬP

### 20.1. Thông tin lần kiểm nghiệm

Ngày 25/12/2026, đồ án được kiểm nghiệm bằng cách clone lại repository từ GitHub tại commit:

```text
7c6c9fd
```

OpenLane và SKY130A PDK được tải mới trong các thư mục độc lập trên máy phát triển.

Quy trình thực hiện đã tạo lại hai layout GDSII, phân tích STA, phân tích công suất và đối chiếu kết quả.

### 20.2. Kết quả kiểm nghiệm

| Nội dung | Kết quả |
|---|---|
| Clone sạch từ GitHub | PASS |
| Kiểm tra 23 file đầu vào | PASS |
| Tự động tải OpenLane | PASS |
| Tự động tải SKY130A PDK | PASS |
| Kiểm chứng chức năng A/B | PASS |
| Kiểm chứng T16 | 16/16 PASS |
| Kiểm chứng T17 | 8/8 PASS |
| Tổng phép kiểm tra T16 và T17 | 365809 |
| Tạo mới GDSII A | PASS |
| Tạo mới GDSII B | PASS |
| Post-route STA | PASS |
| Phân tích công suất | PASS |
| Đối chiếu kết quả | 22/22 MATCH |
| Thời gian chạy full | 327 giây |
| Trạng thái Git sau full | CLEAN |
| Kiểm nghiệm trên máy vật lý độc lập | Chưa xác nhận |

Bảng trên trình bày lần kiểm nghiệm cuối. Minh chứng A11 lưu bốn lần kiểm nghiệm trên cùng hệ thống máy tính:

| Lần | Commit | Thời gian (s) | Đối chiếu |
|---|---|---:|---:|
| 1 | da04036 | 463 | 22/22 |
| 2 | da04036 | 351 | 22/22 |
| 3 | da04036 | 292 | 22/22 |
| 4 | 7c6c9fd | 327 | 22/22 |

Tổng cộng 88/88 lượt đối chiếu. Xem [A11 – Nhật ký gốc bốn lần chạy](results/reproduction_summary/gvhd_a11/README.md).

### 20.3. Phạm vi xác nhận

Lần kiểm nghiệm trên xác nhận khả năng thực hiện lại quy trình từ bản clone sạch trong môi trường thực nghiệm của dự án.

Docker image đã có trong bộ nhớ lưu trữ của máy kiểm nghiệm.

Thời gian 327 giây không bao gồm toàn bộ thời gian cài đặt hệ điều hành, tải Docker image và tải PDK từ đầu.

Kết quả này không đồng nghĩa với việc quy trình đã được kiểm nghiệm trên một máy tính vật lý khác.

Các tài liệu hướng dẫn được xây dựng để người sử dụng máy tính độc lập có thể thực hiện và ghi nhận kết quả riêng.

### 20.4. Hồ sơ minh chứng

| Nội dung | Liên kết |
|---|---|
| Báo cáo kiểm nghiệm | [README.md](results/reproduction_summary/github_final_validation/README.md) |
| Môi trường thực nghiệm | [environment.txt](results/reproduction_summary/github_final_validation/environment.txt) |
| Đối chiếu 22 chỉ tiêu | [metrics_validation.txt](results/reproduction_summary/github_final_validation/metrics_validation.txt) |
| Báo cáo tự động | [REPRODUCTION_RESULTS.md](results/reproduction_summary/github_final_validation/REPRODUCTION_RESULTS.md) |
| Kiểm tra toàn vẹn | [checksums.sha256](results/reproduction_summary/github_final_validation/checksums.sha256) |

---

## 21. TIÊU CHÍ HOÀN THÀNH TÁI LẬP TRÊN MÁY ĐỘC LẬP

Người thực hiện cần kiểm tra:

- [ ] Đã tải repository từ GitHub.
- [ ] Đã ghi nhận mã commit.
- [ ] Đã cài đặt công cụ cơ bản.
- [ ] Docker hoạt động.
- [ ] OpenLane được chuẩn bị đúng cấu hình.
- [ ] SKY130A PDK được chuẩn bị đúng cấu hình.
- [ ] Kiểm tra môi trường đạt PASS.
- [ ] Kiểm chứng chức năng A/B đạt PASS.
- [ ] T16 đạt 16/16 lượt.
- [ ] T17 đạt 8/8 lượt.
- [ ] Không phát hiện lỗi kiểm chứng.
- [ ] Đã tạo mới GDSII FIFO A.
- [ ] Đã tạo mới GDSII FIFO B.
- [ ] Đã kiểm tra báo cáo vật lý mới.
- [ ] Đã phân tích STA mới.
- [ ] Đã phân tích công suất mới.
- [ ] Đã kiểm tra tính toàn vẹn dữ liệu.
- [ ] Đã đối chiếu 22 chỉ tiêu.
- [ ] Đã kiểm tra thông báo hoàn thành.
- [ ] Đã lưu nhật ký và minh chứng mới.
- [ ] Đã ghi nhận các sai khác hoặc lỗi nếu có.

Nếu có chỉ tiêu không khớp, cần lưu kết quả thực tế và phân tích nguyên nhân.

Không sửa số liệu thực nghiệm để làm cho kết quả khớp với báo cáo tham chiếu.

---

## 22. XỬ LÝ LỖI THƯỜNG GẶP

| Hiện tượng | Nội dung cần kiểm tra |
|---|---|
| git: command not found | Cài Git |
| iverilog: command not found | Cài công cụ cơ bản |
| Docker permission denied | Quyền sử dụng Docker |
| Docker daemon unavailable | Trạng thái Docker Engine |
| Không tìm thấy OpenLane | Chạy setup và kiểm tra đường dẫn |
| Không tìm thấy SKY130A | Kiểm tra PDK_ROOT |
| Source integrity failed | Kiểm tra mã nguồn và phiên bản |
| Mô phỏng FAIL | Đọc nhật ký kiểm chứng |
| Không tạo được GDSII | Đọc nhật ký OpenLane |
| STA hoặc Power thất bại | Kiểm tra dữ liệu đầu vào và nhật ký |
| GTKWave không mở | Kiểm tra GUI và VCD |
| KLayout không mở | Kiểm tra GUI và GDSII |
| Chỉ tiêu không MATCH | Kiểm tra phiên bản, cấu hình và báo cáo |

Hướng dẫn xử lý chi tiết:

- [Cài đặt môi trường EDA](docs/EDA_ENVIRONMENT.md).
- [Hướng dẫn tái lập RTL đến GDSII](docs/RTL_TO_GDSII_REPRODUCTION.md).
- [Hướng dẫn demo](demo/README.md).

---

## 23. GIỚI HẠN CỦA ĐỒ ÁN

- Kiểm chứng hình thức B01 giới hạn ở cấu hình 16 × 8 bit; kiểm chứng lỗi có chủ đích giới hạn trong 12 lỗi đã chọn.
- Kết quả triển khai vật lý và PPA tập trung vào 16 × 8 bit; các độ sâu 8 và 32 chỉ khảo sát ở tổng hợp logic, với độ rộng 8 bit.
- Đã kiểm tra setup/hold tại 50 MHz trong chín tổ hợp PVT/RC; Fmax và công suất theo VCD khảo sát tại TT, 25 °C, 1.80 V. Chưa xác nhận signoff công nghiệp.
- Mỗi kiến trúc còn sáu vi phạm fanout; FIFO A còn ba vi phạm slew tại SS với RC Max.
- Công suất được ước lượng từ VCD mức cổng không trễ, SPEF sau định tuyến và ba chế độ tải. Chưa có phép đo trên chip.
- A07 khảo sát năm cấu hình mỗi kiến trúc, giữ nguyên chiến lược tổng hợp AREA 0.
- Bốn lần kiểm nghiệm tái lập được thực hiện trên cùng máy phát triển, chưa có máy vật lý độc lập.
- GDSII và kết quả DRC/LVS bằng 0 không đồng nghĩa với việc thiết kế đã sẵn sàng chế tạo.

---

## 24. HƯỚNG PHÁT TRIỂN

- Tối ưu cây clock để giảm vi phạm fanout và kiểm tra lại slew, điện dung tải, setup và hold.
- Mở rộng khảo sát Fmax và công suất VCD đến nhiều góc PVT/RC và điều kiện clock.
- Khảo sát thêm chế độ tải gián đoạn, các mức chiếm dụng và hoạt động clock.
- Mở rộng kiểm chứng hình thức sang nhiều cấu hình tham số và thuộc tính thiết kế.
- Triển khai vật lý các độ sâu/dữ liệu khác; khảo sát thêm các chiến lược tổng hợp.
- Kiểm nghiệm tái lập trên máy tính vật lý độc lập.
- Nghiên cứu khả năng tích hợp FIFO vào hệ thống số lớn hơn.

---

## 25. DANH SÁCH TÀI LIỆU KỸ THUẬT

### 25.1. Hướng dẫn tái lập

| Tài liệu | Liên kết |
|---|---|
| Hướng dẫn bắt đầu | [BAT_DAU.md](BAT_DAU.md) |
| Cài đặt môi trường | [EDA_ENVIRONMENT.md](docs/EDA_ENVIRONMENT.md) |
| Thực hành RTL đến GDSII | [RTL_TO_GDSII_REPRODUCTION.md](docs/RTL_TO_GDSII_REPRODUCTION.md) |
| Hướng dẫn demo | [demo/README.md](demo/README.md) |
| Chương trình tái lập | [fifo.sh](fifo.sh) |
| Quản lý môi trường | [reproducibility/](reproducibility/) |

### 25.2. Tài liệu thiết kế

- [Đặc tả FIFO](docs/specification.md).
- [Đặc tả thiết kế chi tiết](docs/chang1_specification.md).
- [Kiến trúc A](docs/chang2_architecture_a.md).
- [Thiết kế RTL A](docs/chang3_rtl_a.md).
- [Kiểm chứng A](docs/chang4_verification_a.md).
- [Kiến trúc B](docs/chang7_architecture_b.md).
- [Kiểm chứng B](docs/chang8_verification_b.md).
- [Tổng hợp và STA A](docs/synthesis_sta_a.md).
- [Thiết kế vật lý A](docs/physical_a.md).
- [Thiết kế vật lý B](docs/physical_b.md).
- [So sánh PPA](docs/chang10_ppa_comparison.md).
- [Hoàn thiện đồ án](docs/chang11_finalization.md).

### 25.3. Báo cáo kết quả

- [Functional verification](results/verification_summary/verification_summary.md).
- [T16 và T17](results/verification_summary/T16_T17_INDEPENDENT_AUDIT.md).
- [Physical verification](results/physical_summary/physical_comparison.md).
- [Post-route STA](results/sta_summary/sta_comparison.md).
- [Power analysis](results/power_summary/power_comparison.md).
- [PPA comparison](results/ppa_summary/ppa_comparison.md).
- [Reproduction results](results/reproduction_summary/REPRODUCTION_RESULTS.md).
- [GitHub clean clone validation](results/reproduction_summary/github_final_validation/README.md).

### 25.4. Hồ sơ quản lý

- [PROJECT_CHARTER.md](PROJECT_CHARTER.md).
- [EVIDENCE_LEDGER.md](EVIDENCE_LEDGER.md).
- [DECISION_LOG.md](DECISION_LOG.md).
- [Báo cáo tiến độ](BAO_CAO_TIEN_DO_CAC_TUAN.md).

### 25.5. Tài liệu bảo vệ

- [Hướng dẫn giảng viên](HUONG%20DAN.md).
- [Chương trình demo](demo/run_demo.sh).
- [Kịch bản bảo vệ](demo/DEFENSE_RUNBOOK.md).
- [Layout và PPA](demo/DEMO3_LAYOUT_PPA.md).
- [Phương án dự phòng](demo/FALLBACK.md).

---

## 26. KẾT LUẬN

Đồ án đã xây dựng và đánh giá hai kiến trúc FIFO đồng bộ trên công nghệ SKY130A bằng quy trình EDA mã nguồn mở.

Hai kiến trúc đã được kiểm chứng chức năng, triển khai RTL đến GDSII và đánh giá các chỉ tiêu vật lý, thời gian và công suất.

FIFO B giảm 4.50% số cell và 3.18% diện tích cell sau tổng hợp tại cấu hình tham chiếu. Công suất streaming A/B gần tương đương (0.716/0.712 mW); giới hạn tần số phụ thuộc ràng buộc I/O và triển khai vật lý. Kết quả khảo sát A07 chưa xác lập ưu thế rõ ràng về công suất hoặc tần số. Bốn lần tái lập trên cùng máy đạt 88/88 lượt đối chiếu.

Xem [tổng hợp kết quả bổ sung](docs/KET_QUA_TONG_HOP.md) và [tóm tắt, kết luận A13](docs/A13_ABSTRACT_CONCLUSION.md).

Repository cung cấp các chương trình thực thi và hệ thống tài liệu hướng dẫn để người sử dụng có thể thực hiện lại toàn bộ quy trình trên máy tính độc lập.

Để bắt đầu thực hành, truy cập:

**[HƯỚNG DẪN CÀI ĐẶT VÀ CHẠY ĐỒ ÁN TỪ MÁY MỚI — BAT_DAU.md](BAT_DAU.md)**
