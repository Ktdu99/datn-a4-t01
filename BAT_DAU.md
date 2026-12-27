# HƯỚNG DẪN CÀI ĐẶT VÀ TÁI LẬP ĐỒ ÁN FIFO IP TỪ ĐẦU

> Các bảng tham chiếu và chương trình thực thi chính giữ nguyên định nghĩa chỉ tiêu: nhãn Fmax trong đầu ra cũ là Fmax thanh ghi – thanh ghi; công suất tham chiếu là chế độ đọc và ghi liên tục. Các thử nghiệm bổ sung được lưu riêng tại [tổng hợp kết quả cập nhật](docs/KET_QUA_TONG_HOP.md).


## 1. Thông tin đồ án

**Tên đề tài:** Thiết kế và đánh giá IP số từ RTL đến GDSII bằng quy trình EDA mã nguồn mở.

- Mã đề tài: A4-T01
- Sinh viên: Khổng Thị Dung
- Mã sinh viên: 21012374
- Giảng viên hướng dẫn: ThS. Đinh Văn Nam
- Công nghệ: SKY130A
- Thư viện: sky130_fd_sc_hd

Tài liệu này dành cho người chưa từng sử dụng Ubuntu,
GitHub, Docker, OpenLane hoặc các công cụ thiết kế vi mạch.

Người thực hiện có thể bắt đầu từ một máy tính chưa được
cài đặt môi trường thiết kế ASIC.

---

## 2. Mục tiêu tái lập

Sau khi hoàn thành hướng dẫn, người thực hiện có thể:

- Cài đặt môi trường Ubuntu.
- Tải mã nguồn đồ án từ GitHub.
- Cài đặt các công cụ mô phỏng Verilog.
- Cài đặt Docker.
- Tự động tải phiên bản OpenLane tương ứng.
- Tự động tải bộ công nghệ SKY130A.
- Kiểm chứng chức năng hai kiến trúc FIFO.
- Tổng hợp logic và triển khai thiết kế vật lý.
- Tạo mới hai tệp GDSII.
- Phân tích thời gian sau đi dây.
- Ước lượng công suất.
- So sánh kết quả mới với kết quả tham chiếu.
- Quan sát layout bằng KLayout.

---

## 3. Giới thiệu ngắn gọn

FIFO là bộ đệm hoạt động theo nguyên tắc dữ liệu được
ghi vào trước sẽ được đọc ra trước.

Đồ án triển khai hai kiến trúc FIFO đồng bộ.

| Thông số | FIFO A | FIFO B |
|---|---|---|
| Phương pháp | Bộ đếm | Con trỏ mở rộng |
| Top module | sync_fifo_count | sync_fifo_pointer |
| Độ rộng dữ liệu | 8 bit | 8 bit |
| Độ sâu | 16 | 16 |
| Dung lượng | 128 bit | 128 bit |
| Tần số | 50 MHz | 50 MHz |
| Chu kỳ | 20 ns | 20 ns |
| Công nghệ | SKY130A | SKY130A |

Quy trình thực hiện gồm các bước:

1. Đặc tả chức năng.
2. Thiết kế RTL.
3. Kiểm chứng chức năng.
4. Tổng hợp logic.
5. Quy hoạch mặt bằng.
6. Bố trí cell.
7. Tổng hợp cây xung nhịp.
8. Đi dây.
9. Trích xuất ký sinh.
10. Kiểm tra vật lý.
11. Xuất GDSII.
12. Phân tích STA.
13. Ước lượng công suất.
14. So sánh PPA.

---

## 4. Lựa chọn mức độ thực hiện

| Mức | Nội dung | Cần Docker |
|---|---|---|
| 1 | Mô phỏng nhanh FIFO A/B | Không |
| 2 | Kiểm chứng mở rộng T16/T17 | Không |
| 3 | Tái lập toàn bộ RTL đến GDSII | Có |
| 4 | Quan sát layout GDSII mới | Cần kết quả mức 3 |

Người mới nên bắt đầu từ mức 1 trước khi chạy toàn bộ.

---

## 5. Yêu cầu hệ thống

Cấu hình đề xuất:

| Thành phần | Khuyến nghị |
|---|---|
| Hệ điều hành | Ubuntu hoặc Windows sử dụng WSL2 |
| CPU | Intel/AMD x86_64 |
| Số lõi CPU | 4 lõi trở lên |
| RAM | 8–16 GB trở lên |
| Dung lượng trống | Từ 20 GB |
| Internet | Cần khi tải công cụ |
| GPU rời | Không bắt buộc |

Các thông số trên là cấu hình đề xuất.
Cấu hình tối thiểu chưa được xác định bằng thử nghiệm riêng.

Môi trường đã sử dụng trong quá trình thực hiện đồ án:

- Ubuntu 26.04.1 LTS trên WSL2.
- Python 3.14.4.
- Icarus Verilog 12.0.
- Docker Engine 29.8.0.
- KLayout 0.30.0.
- GTKWave 3.3.126.

---

## 6. Cài đặt Ubuntu

### 6.1. Người sử dụng Windows

Mở PowerShell bằng quyền Administrator.

Chạy:

```powershell
wsl --install -d Ubuntu-24.04
```

Khởi động lại máy nếu được yêu cầu.

Mở ứng dụng Ubuntu từ Start Menu.

Tạo tên người dùng và mật khẩu Ubuntu.

Kiểm tra trong PowerShell:

```powershell
wsl --update
wsl -l -v
```

Kiểm tra Ubuntu đang sử dụng WSL phiên bản 2.

Tài liệu:

https://learn.microsoft.com/windows/wsl/install

### 6.2. Người đã sử dụng Ubuntu

Mở Terminal bằng tổ hợp phím:

Ctrl + Alt + T

Bỏ qua bước cài đặt WSL.

### 6.3. Kiểm tra môi trường

Từ bước này trở đi, các lệnh Bash được thực hiện trong Ubuntu.

```bash
cat /etc/os-release
```

```bash
uname -m
```

```bash
free -h
```

```bash
df -h "$HOME"
```

Kiến trúc CPU cần phù hợp với Docker image amd64.

Kết quả mong đợi:

```text
x86_64
```

Lưu ý:

- Thực hiện từng khối lệnh theo thứ tự.
- Chờ lệnh hoàn thành trước khi thực hiện bước tiếp theo.
- Khi nhập mật khẩu sudo, màn hình có thể không hiển thị ký tự.
- Nên làm việc trong thư mục Home của Ubuntu.
- Không chạy toàn bộ đồ án bằng tài khoản root.

---

## 7. Cài đặt Git

Git là công cụ dùng để tải và quản lý mã nguồn.

```bash
sudo apt update
```

```bash
sudo apt install -y git ca-certificates
```

Kiểm tra:

```bash
git --version
```

---

## 8. Tải mã nguồn đồ án từ GitHub

Trở về thư mục Home:

```bash
cd ~
```

Clone đúng nhánh đồ án:

```bash
git clone --branch feature/fifo-ip --single-branch \
https://github.com/Ktdu99/datn-a4-t01.git
```

Đối với phiên bản hồ sơ nộp A04, thay đối số `feature/fifo-ip` của lệnh clone bằng tên tag ghi trong báo cáo. Sau khi tải, đối chiếu `git rev-parse HEAD` với mã commit chính thức. Ở tag, Git có thể ở trạng thái detached HEAD (tên nhánh trống); đây là trạng thái bình thường. Nhánh phát triển không thay thế phiên bản hồ sơ đã cố định.

Truy cập thư mục:

```bash
cd ~/datn-a4-t01
```

Kiểm tra:

```bash
pwd
git branch --show-current
git log -1 --oneline
git status --short
ls -la
```

Nhánh phát triển (với bản nộp A04, kiểm tra commit của tag thay cho tên nhánh):

```text
feature/fifo-ip
```

Kiểm tra chương trình điều khiển:

```bash
bash fifo.sh help
```

Nếu đóng Terminal, sử dụng lệnh sau để quay trở lại đồ án:

```bash
cd ~/datn-a4-t01
```

Không sử dụng Download ZIP cho quy trình này vì các script
tái lập sử dụng thông tin phiên bản Git.

---

## 9. Cài đặt công cụ cơ bản

Chạy:

```bash
bash fifo.sh install
```

Chương trình cài đặt các thành phần cần thiết:

| Công cụ | Chức năng |
|---|---|
| Git | Quản lý mã nguồn |
| Python 3 | Tự động hóa kiểm chứng và xử lý kết quả |
| Python venv | Tạo môi trường Python độc lập |
| Icarus Verilog | Biên dịch Verilog và SystemVerilog |
| VVP | Thực thi chương trình mô phỏng |
| Make | Hỗ trợ xây dựng phần mềm |
| Curl, wget | Hỗ trợ tải dữ liệu |
| SHA-256 | Kiểm tra tính toàn vẹn tệp |

Kết quả mong đợi:

```text
BASIC_TOOLS_INSTALLATION_PASS
```

---

## 10. Chạy thử chức năng FIFO

```bash
bash fifo.sh quick
```

Chương trình thực hiện biên dịch và mô phỏng hai kiến trúc.

Cấu hình:

- DATA_WIDTH = 8.
- DEPTH = 16.
- SEED đầu vào = 1.
- RANDOM_CYCLES = 300.

Kết quả tham chiếu:

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Tổng chu kỳ | 466 | 466 |
| Phép kiểm tra | 1402 | 1402 |
| Lỗi | 0 | 0 |

Các thông báo cần đạt:

```text
DEMO_A_PASS
DEMO_B_PASS
DEMO_LOG_VALIDATION_PASS
FIFO_AB_DEMO_PASS
```

Nếu bước này thành công, môi trường mô phỏng RTL
đã hoạt động trên máy người thực hiện.

---

## 11. Kiểm chứng chức năng mở rộng

```bash
bash fifo.sh rtl
```

Chương trình thực hiện:

- Mô phỏng nhanh A và B.
- T16 kiểm chứng nhiều cấu hình tham số.
- T17 kiểm chứng tương đương bằng mô phỏng.

Các cấu hình gồm:

| DATA_WIDTH | DEPTH |
|---:|---:|
| 8 | 8 |
| 8 | 16 |
| 8 | 32 |
| 16 | 16 |

Kết quả tham chiếu:

| Kiểm chứng | Số lượt | Số phép kiểm tra | Lỗi |
|---|---:|---:|---:|
| T16 | 16/16 | 104824 | 0 |
| T17 | 8/8 | 260985 | 0 |
| Tổng | 24/24 | 365809 | 0 |

Thông báo cần đạt:

```text
T16_PARAMETER_MATRIX_PASS
T17_EQUIVALENCE_MATRIX_PASS
RTL_MATRIX_COMPLETE
```

Các thư mục kết quả mới có thể được tạo trong:

- results/verification_t16/
- results/verification_t17/

Không cần đưa các thư mục chạy thử này lên GitHub.

---

## 12. Cài đặt Docker

Docker cung cấp môi trường chạy các công cụ thiết kế
vi mạch với phiên bản đã xác định.

Chọn một trong hai phương pháp dưới đây.

### 12.1. Windows sử dụng WSL2

Tải Docker Desktop tại:

https://www.docker.com/products/docker-desktop/

Thực hiện:

1. Cài Docker Desktop.
2. Mở Docker Desktop.
3. Vào Settings.
4. Kiểm tra chế độ WSL 2 based engine.
5. Vào Resources.
6. Chọn WSL Integration.
7. Bật Ubuntu đang sử dụng.
8. Chọn Apply & Restart.
9. Chờ Docker Engine hoạt động.

Không cài thêm Docker Engine trong cùng Ubuntu WSL
nếu đã sử dụng Docker Desktop theo phương pháp này.

Tài liệu:

https://docs.docker.com/desktop/features/wsl/

### 12.2. Ubuntu cài trực tiếp

Trên Ubuntu mới chưa có Docker:

```bash
sudo apt update
sudo apt install -y docker.io
sudo systemctl enable --now docker
```

Cho phép tài khoản cá nhân sử dụng Docker:

```bash
sudo usermod -aG docker "$USER"
```

Đăng xuất và đăng nhập lại.

Nhóm docker có quyền tương đương root.
Chỉ cấp quyền này cho tài khoản được tin cậy.
Trên máy dùng chung cần tuân thủ hướng dẫn của quản trị viên.

### 12.3. Kiểm tra Docker

```bash
docker --version
```

```bash
docker info
```

```bash
docker run --rm hello-world
```

Kết quả mong đợi gồm:

```text
Hello from Docker!
```

---

## 13. Tự động cài đặt môi trường thiết kế ASIC

Quay về thư mục dự án:

```bash
cd ~/datn-a4-t01
```

Chạy:

```bash
bash fifo.sh setup
```

Chương trình thực hiện:

1. Kiểm tra kiến trúc CPU.
2. Kiểm tra Docker Engine.
3. Kiểm tra hoặc tải OpenLane.
4. Chọn đúng phiên bản OpenLane.
5. Kiểm tra hoặc tải Docker image.
6. Kiểm tra Docker image ID.
7. Tạo môi trường Python khi cần.
8. Cài Ciel khi chưa có PDK.
9. Tải SKY130A PDK.
10. Kiểm tra thư viện standard cell.
11. Kiểm tra công cụ trong container.
12. Kiểm tra tính toàn vẹn mã nguồn.

### 13.1. Phiên bản tham chiếu

OpenLane commit:

```text
ff5509f65b17bfa4068d5336495ab1718987ff69
```

Docker image:

```text
ghcr.io/the-openroad-project/openlane:ff5509f65b17bfa4068d5336495ab1718987ff69-amd64
```

PDK revision:

```text
0fe599b2afb6708d281543108caf8310912f54af
```

Ciel:

```text
2.5.0
```

Standard cell library:

```text
sky130_fd_sc_hd
```

### 13.2. Vị trí mặc định

| Thành phần | Thư mục |
|---|---|
| OpenLane | ~/OpenLane |
| PDK | ~/.ciel |
| SKY130A | ~/.ciel/sky130A |
| Python Ciel | ~/fifo-a4-t01-tools/venv |
| Nhật ký | ~/fifo-reproduction-logs |

Nếu máy đã có OpenLane hoặc PDK khác phiên bản,
có thể sử dụng vị trí cài đặt riêng.

```bash
export OPENLANE_ROOT="$HOME/fifo-tools/OpenLane"
export PDK_ROOT="$HOME/fifo-tools/pdk"

bash fifo.sh setup
```

Khi sử dụng đường dẫn riêng, cần duy trì hai biến môi trường
trên cho các bước check và full trong cùng phiên Terminal.

### 13.3. Kết quả mong đợi

```text
DOCKER_ENGINE_PASS
OPENLANE_INSTALLATION_PASS
DOCKER_IMAGE_INSTALLATION_PASS
SKY130A_INSTALLATION_PASS
CONTAINER_TOOLS_PASS
REPRODUCTION_ENVIRONMENT_PASS
EDA_SETUP_PASS
ENV_READY
```

---

## 14. Kiểm tra môi trường trước khi chạy

```bash
bash fifo.sh check
```

Chương trình kiểm tra hệ thống, công cụ, Docker, OpenLane,
PDK, các tệp công nghệ và 23 tệp đầu vào.

Kết quả mong đợi:

```text
SOURCE_INTEGRITY_PASS
Errors   : 0
REPRODUCTION_ENVIRONMENT_PASS
```

Các cảnh báo về công cụ đồ họa có thể xuất hiện
trên máy không có giao diện.

Không chạy bước tiếp theo khi còn ERROR.

---

## 15. Tái lập toàn bộ RTL đến GDSII

```bash
bash fifo.sh full
```

Đây là lệnh chính để thực hiện lại đồ án.

Chương trình tạo thư mục làm việc độc lập,
sử dụng phiên bản mã nguồn Git và thực hiện
toàn bộ quy trình cho hai kiến trúc.

| Bước | Nội dung |
|---|---|
| 1 | Kiểm tra môi trường |
| 2 | Tạo môi trường làm việc độc lập |
| 3 | Kiểm chứng FIFO A/B |
| 4 | Kiểm chứng T16 |
| 5 | Kiểm chứng T17 |
| 6 | RTL đến GDSII FIFO A |
| 7 | RTL đến GDSII FIFO B |
| 8 | Thu thập kết quả vật lý |
| 9 | Chuẩn bị dữ liệu phân tích mới |
| 10 | STA sau đi dây |
| 11 | Mô phỏng mức cổng |
| 12 | Phân tích công suất |
| 13 | Kiểm tra toàn vẹn dữ liệu |
| 14 | Đối chiếu kết quả |

Trong quá trình chạy:

- Giữ Docker Engine hoạt động.
- Không đóng Terminal.
- Không chạy đồng thời nhiều phiên full.
- Không sửa RTL hoặc cấu hình trong quá trình chạy.
- Không sử dụng sudo trước bash fifo.sh full.

Thời gian chạy phụ thuộc CPU, RAM và môi trường máy.

Các lần thử trên máy phát triển ngày 25/12/2026
ghi nhận thời gian chạy luồng lần lượt là
463 giây, 351 giây và 292 giây.

Thời gian trên không bao gồm toàn bộ thời gian tải
và cài đặt công cụ từ Internet.

Kết quả cần đạt:

```text
FUNCTIONAL_VERIFICATION_PASS
T16_REPRODUCTION_PASS
T17_REPRODUCTION_PASS
RTL_TO_GDSII_A_PASS
RTL_TO_GDSII_B_PASS
PHYSICAL_EVIDENCE_PASS
STA_REPRODUCTION_PASS
STREAMING_REPRODUCTION_PASS
POWER_REPRODUCTION_PASS
PHYSICAL_INPUT_INTEGRITY_PASS
FUNCTIONAL_EVIDENCE_PASS
REPRODUCTION_VALIDATION_PASS
FULL_RTL_TO_GDSII_REPRODUCTION_PASS
FIFO_AB_COMPLETE
```

---

## 16. Đọc kết quả vừa tạo

Xác định thư mục kết quả mới nhất:

```bash
RUN_DIR="$(cat ~/fifo_latest_full_reproduction.txt)"
```

```bash
echo "$RUN_DIR"
```

Kiểm tra thư mục:

```bash
ls -lah "$RUN_DIR"
```

Đọc báo cáo:

```bash
cat "$RUN_DIR/reproduction_summary/REPRODUCTION_RESULTS.md"
```

Kiểm tra phiên bản môi trường:

```bash
cat "$RUN_DIR/reproduction_summary/environment/reproduction_environment.txt"
```

Kiểm tra nhật ký:

```bash
tail -n 50 "$RUN_DIR/logs/full_reproduction.log"
```

Cần đối chiếu RUN_DIR với đường dẫn Working directory
được in ra trong lần chạy vừa thực hiện.

---

## 17. Kết quả tham chiếu của đồ án

### 17.1. Điều kiện đánh giá

- Công nghệ SKY130A.
- Thư viện sky130_fd_sc_hd.
- FIFO sâu 16 từ, mỗi từ 8 bit.
- Tần số 50 MHz.
- Chu kỳ 20 ns.
- Chiến lược tổng hợp AREA 0.
- Góc công nghệ TT.
- Nhiệt độ 25 °C.
- Điện áp 1,80 V.
- Workload streaming 10000 chu kỳ.
- Gate-level zero-delay VCD.
- Nominal SPEF.

### 17.2. Kết quả PPA

| Metric | FIFO A | FIFO B | Mức giảm |
|---|---:|---:|---:|
| Synthesis cells | 600 | 573 | 4,50% |
| Mapped area (µm²) | 7130,5888 | 6904,1216 | 3,18% |
| Fmax thanh ghi – thanh ghi (MHz) | 352,34 | 331,60 | 5,89% |
| Total power (mW) | 0,7157553 | 0,7122506 | 0,49% |

Mức giảm được tính bằng cách lấy FIFO A làm mốc.

FIFO B giảm diện tích cell sau tổng hợp; công suất streaming gần tương đương. FIFO A có Fmax thanh ghi – thanh ghi cao hơn, nhưng khi xét độ trễ I/O thì thứ tự thay đổi. Xem ba phương pháp xác định Fmax trong [kết quả bổ sung](docs/KET_QUA_TONG_HOP.md).

### 17.3. Kết quả timing và vật lý

| Metric | FIFO A | FIFO B |
|---|---:|---:|
| Setup slack (ns) | 13,380897 | 13,414628 |
| Hold slack (ns) | 0,340383 | 0,301747 |
| Setup TNS | 0 | 0 |
| Hold TNS | 0 | 0 |
| Magic DRC | 0 | 0 |
| LVS errors | 0 | 0 |
| Clock fanout violations | 6 | 6 |

Cả hai kiến trúc vẫn còn sáu vi phạm giới hạn fanout
trên mạng clock.

Kết quả MATCH xác nhận sự phù hợp với dữ liệu tham chiếu
trong phạm vi bộ kiểm tra.

Thiết kế chưa được xác nhận đủ điều kiện chế tạo.

### 17.4. Ý nghĩa trạng thái

| Trạng thái | Ý nghĩa |
|---|---|
| PASS | Bước kiểm tra đạt yêu cầu |
| FAIL | Bước kiểm tra chưa đạt |
| MATCH | Chỉ tiêu khớp trong dung sai quy định |
| DIFFERENT | Chỉ tiêu khác giá trị tham chiếu ngoài dung sai |
| WARNING | Nội dung cần xem xét |
| ERROR | Lỗi cần xử lý |

Khi kết quả khác nhau, cần kiểm tra lại phiên bản
công cụ, PDK, cấu hình và log chạy.

Không thay đổi giá trị tham chiếu để ép kết quả MATCH.

---

## 18. Cài đặt công cụ đồ họa

Bước này dành cho người muốn quan sát dạng sóng và layout.

```bash
bash fifo.sh gui
```

Kết quả mong đợi:

```text
GUI_TOOLS_INSTALLATION_PASS
```

---

## 19. Mở hai layout GDSII vừa tạo

```bash
bash fifo.sh view
```

Hai cửa sổ KLayout được yêu cầu mở đồng thời.

| Kiến trúc | Top cell |
|---|---|
| A | sync_fifo_count |
| B | sync_fifo_pointer |

Đóng cả hai cửa sổ để chương trình kết thúc.

Kiểm tra thủ công hai tệp GDSII:

```bash
RUN_DIR="$(cat ~/fifo_latest_full_reproduction.txt)"

A_DIR="$(cat "$RUN_DIR/environment/latest_output_A.txt")"

B_DIR="$(cat "$RUN_DIR/environment/latest_output_B.txt")"

ls -lh "$A_DIR/final/gds/sync_fifo_count.gds"

ls -lh "$B_DIR/final/gds/sync_fifo_pointer.gds"
```

---

## 20. Chạy chương trình demo đồ án

Để sử dụng menu trình diễn:

```bash
bash demo/run_demo.sh
```

Các chức năng bao gồm mô phỏng chức năng,
quan sát dạng sóng, layout, PPA và kiểm chứng mở rộng.

Chương trình demo có các mục sử dụng kết quả được lưu sẵn.

Để tạo lại toàn bộ GDSII và phân tích PPA,
sử dụng lệnh:

```bash
bash fifo.sh full
```

---

## 21. Xử lý các lỗi thường gặp

### 21.1. Không tìm thấy fifo.sh

Kiểm tra:

```bash
pwd
git branch --show-current
ls -la fifo.sh
```

Đảm bảo đang ở thư mục gốc của đồ án
và đúng nhánh feature/fifo-ip.

### 21.2. Không tìm thấy iverilog hoặc vvp

```bash
bash fifo.sh install
```

### 21.3. Không tìm thấy Docker

Kiểm tra:

```bash
docker --version
docker info
```

Trên Windows, kiểm tra Docker Desktop
và WSL Integration.

### 21.4. Không tìm thấy gói Ubuntu

```bash
sudo apt update
sudo apt install -y software-properties-common
sudo add-apt-repository universe
sudo apt update
```

Sau đó thực hiện lại bước cài đặt.

### 21.5. Lỗi Python virtual environment

```bash
sudo apt install -y python3-venv python3-pip
```

### 21.6. Không tải được PDK

Kiểm tra Internet, dung lượng trống,
phiên bản Ciel và đường dẫn PDK_ROOT.

```bash
df -h "$HOME"
```

```bash
~/fifo-a4-t01-tools/venv/bin/ciel --version
```

### 21.7. Lỗi SHA-256

```bash
sha256sum -c reproducibility/input.sha256
```

```bash
git status --short
```

Kiểm tra các tệp bị thay đổi.

Có thể clone một bản mới vào thư mục khác
để đối chiếu với phiên bản hiện tại.

### 21.8. Không mở được cửa sổ KLayout

Kiểm tra:

```bash
echo "$DISPLAY"
echo "$WAYLAND_DISPLAY"
```

Nếu không có giao diện đồ họa, vẫn có thể đọc báo cáo
và kiểm tra các tệp GDSII bằng terminal.

### 21.9. Chương trình bị dừng hoặc thiếu bộ nhớ

```bash
free -h
df -h "$HOME"
docker info
```

Kiểm tra bộ nhớ được cấp cho Docker và WSL.

### 21.10. Kết quả tái lập khác tham chiếu

Kiểm tra lần lượt:

1. Git commit.
2. OpenLane commit.
3. Docker image ID.
4. SKY130A PDK revision.
5. Cấu hình tổng hợp.
6. RTL và testbench.
7. Báo cáo STA.
8. Điều kiện phân tích công suất.

---

## 22. Lưu minh chứng kiểm nghiệm độc lập

Sau khi hoàn thành, lưu thông tin máy:

```bash
RUN_DIR="$(cat ~/fifo_latest_full_reproduction.txt)"

{
    date
    uname -sm
    grep PRETTY_NAME /etc/os-release
    git rev-parse HEAD
    python3 --version
    docker --version
    iverilog -V 2>&1 | sed -n '1p'
} > "$RUN_DIR/machine_information.txt"
```

Đóng gói báo cáo:

```bash
tar -czf "$RUN_DIR/fifo_reproduction_evidence.tar.gz" \
-C "$RUN_DIR" reproduction_summary machine_information.txt
```

Kiểm tra:

```bash
ls -lh "$RUN_DIR/fifo_reproduction_evidence.tar.gz"
```

Người kiểm nghiệm có thể gửi lại gói minh chứng
cho tác giả sau khi kiểm tra các thông tin cá nhân
và đường dẫn nội bộ trong nhật ký.

---

## 23. Tổng hợp các lệnh sử dụng

| Lệnh | Chức năng |
|---|---|
| bash fifo.sh help | Hiển thị hướng dẫn |
| bash fifo.sh info | Thông tin cấu hình |
| bash fifo.sh install | Cài công cụ cơ bản |
| bash fifo.sh gui | Cài công cụ đồ họa |
| bash fifo.sh quick | Mô phỏng nhanh |
| bash fifo.sh rtl | Kiểm chứng mở rộng |
| bash fifo.sh setup | Chuẩn bị OpenLane và PDK |
| bash fifo.sh check | Kiểm tra môi trường |
| bash fifo.sh full | Tái lập RTL đến GDSII |
| bash fifo.sh view | Mở kết quả GDSII mới |
| bash demo/run_demo.sh | Chạy menu demo |

---

## 24. Tài liệu liên quan

- [Trang chủ đồ án](README.md)
- [Môi trường EDA](docs/EDA_ENVIRONMENT.md)
- [Quy trình RTL đến GDSII](docs/RTL_TO_GDSII_REPRODUCTION.md)
- [Hướng dẫn demo](demo/README.md)
- [Kịch bản bảo vệ](demo/DEFENSE_RUNBOOK.md)
- [Phương án dự phòng](demo/FALLBACK.md)
- [Kết quả tái lập tham chiếu](results/reproduction_summary/REPRODUCTION_RESULTS.md)
- [So sánh PPA](results/ppa_summary/ppa_comparison.md)
- [Phân tích công suất](results/power_summary/power_comparison.md)
- [Phân tích STA](results/sta_summary/sta_comparison.md)
- [Kết quả thiết kế vật lý](results/physical_summary/physical_comparison.md)

---

## 25. Nguồn công cụ chính thức

- Ubuntu: https://ubuntu.com/
- Git: https://git-scm.com/
- WSL: https://learn.microsoft.com/windows/wsl/
- Docker: https://docs.docker.com/
- OpenLane: https://github.com/The-OpenROAD-Project/OpenLane
- OpenROAD: https://github.com/The-OpenROAD-Project/OpenROAD
- Ciel: https://github.com/fossi-foundation/ciel
- SKY130: https://skywater-pdk.readthedocs.io/
- Yosys: https://github.com/YosysHQ/yosys
- Icarus Verilog: https://github.com/steveicarus/iverilog
- KLayout: https://www.klayout.de/
---

## 26. Hướng dẫn thực hành chi tiết dành cho máy tính độc lập

### 26.1. Nguyên tắc thực hiện

Người thực hiện cần hoàn thành các bước cài đặt Ubuntu, Git, Docker và môi trường EDA ở các mục phía trên.

Toàn bộ mã nguồn RTL, testbench, cấu hình OpenLane và chương trình tự động đã được cung cấp trong repository GitHub.

Không cần tự tạo file Verilog, SystemVerilog, Python, Tcl hoặc Bash. Không cần sao chép mã nguồn từ tài liệu vào các file mới.

Các câu lệnh trong phần này được thực hiện trên máy tính của người tái lập.

### 26.2. Tìm hiểu cấu trúc đồ án

Mở Ubuntu Terminal và truy cập thư mục đã clone:

```bash
cd ~/datn-a4-t01
pwd
ls
```

Ý nghĩa các thư mục và file chính:

| Thư mục hoặc file | Chức năng |
|---|---|
| rtl/ | Mã nguồn RTL hai kiến trúc FIFO |
| tb/ | Testbench kiểm chứng chức năng |
| sim/ | Dữ liệu mô phỏng và dạng sóng |
| synthesis/ | Cấu hình và dữ liệu tổng hợp |
| openlane/ | Cấu hình triển khai vật lý |
| scripts/ | Chương trình tự động hóa |
| reproducibility/ | Cài đặt và kiểm tra môi trường |
| results/ | Kết quả tham chiếu |
| demo/ | Chương trình trình diễn |
| docs/ | Tài liệu kỹ thuật |
| fifo.sh | Chương trình điều khiển tái lập |

Kiểm tra các chức năng được cung cấp:

```bash
bash fifo.sh help
```

Terminal sẽ hiển thị danh sách lệnh install, gui, check, quick, rtl, setup, full, view, info và help.

### 26.3. Đọc đặc tả và mã nguồn RTL

Đọc đặc tả:

```bash
less docs/specification.md
```

Nhấn phím q để thoát.

Xem mã nguồn FIFO A:

```bash
less rtl/sync_fifo_count.v
```

FIFO A sử dụng bộ đếm để quản lý số phần tử đang được lưu trong FIFO.

Xem mã nguồn FIFO B:

```bash
less rtl/sync_fifo_pointer.v
```

FIFO B sử dụng con trỏ mở rộng để xác định trạng thái đầy và rỗng.

Hai kiến trúc được đánh giá với cùng cấu hình:

- DATA_WIDTH = 8 bit.
- DEPTH = 16 phần tử.
- CLOCK_PERIOD = 20 ns.
- CLOCK_FREQUENCY = 50 MHz.
- Công nghệ SKY130A.
- Thư viện sky130_fd_sc_hd.

Người thực hiện chỉ đọc mã nguồn, không chỉnh sửa các tham số trên.

### 26.4. Kiểm tra các công cụ mô phỏng

```bash
iverilog -V
vvp -V
python3 --version
git --version
```

Icarus Verilog thực hiện biên dịch RTL và testbench.

VVP thực thi chương trình mô phỏng sau khi biên dịch.

Python thực hiện các bài kiểm chứng tự động và xử lý kết quả.

Nếu thiếu công cụ, chạy chương trình cài đặt đã có:

```bash
bash fifo.sh install
```

Kết quả kỳ vọng:

```text
BASIC_TOOLS_INSTALLATION_PASS
```

### 26.5. Mô phỏng chức năng FIFO A và FIFO B

Xem các testbench và chương trình mô phỏng:

```bash
ls -lh tb/
ls -lh scripts/run_sim_a.sh
ls -lh scripts/run_sim_b.sh
```

Chạy kiểm chứng nhanh:

```bash
bash fifo.sh quick
```

Lệnh trên gọi chương trình demo/run_demo_verification.sh với SEED=1 và RANDOM_CYCLES=300.

Chương trình thực hiện biên dịch, mô phỏng và kiểm tra chức năng của cả hai kiến trúc.

Các trường hợp kiểm tra bao gồm:

- Reset FIFO.
- Ghi dữ liệu.
- Đọc dữ liệu.
- Kiểm tra thứ tự dữ liệu.
- Trạng thái đầy và rỗng.
- Overflow và underflow.
- Đọc và ghi đồng thời.
- Hoạt động quay vòng con trỏ.

Kết quả tham chiếu:

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Số chu kỳ | 466 | 466 |
| Số phép kiểm tra | 1402 | 1402 |
| Số lỗi | 0 | 0 |

Các thông báo cần đạt:

```text
DEMO_A_PASS
DEMO_B_PASS
DEMO_LOG_VALIDATION_PASS
FIFO_AB_DEMO_PASS
```

Nếu xuất hiện FAIL hoặc ERROR, cần đọc nhật ký trước khi tiếp tục.

### 26.6. Kiểm chứng tham số T16

Chạy chương trình có sẵn:

```bash
python3 scripts/run_t16_parameter_matrix.py
```

T16 kiểm tra khả năng hoạt động của FIFO với nhiều cấu hình độ rộng dữ liệu và độ sâu.

| DATA_WIDTH | DEPTH |
|---:|---:|
| 8 | 8 |
| 8 | 16 |
| 8 | 32 |
| 16 | 16 |

Kết quả kỳ vọng:

```text
T16_PARAMETER_MATRIX_PASS
```

- Tổng số lượt: 16.
- Tổng số phép kiểm tra: 104824.
- Tổng số lỗi: 0.

Xem các thư mục kết quả theo thời gian cập nhật:

```bash
ls -lt results/verification_t16/
```

### 26.7. Kiểm chứng tương đương T17

```bash
python3 scripts/run_t17_equivalence_matrix.py
```

Chương trình sử dụng testbench tương đương để đưa các kích thích kiểm tra vào hai kiến trúc và so sánh hành vi đầu ra.

Kết quả kỳ vọng:

```text
T17_EQUIVALENCE_MATRIX_PASS
```

- Tổng số lượt: 8.
- Tổng số phép kiểm tra: 260985.
- Tổng số lỗi: 0.

Kiểm tra thư mục kết quả:

```bash
ls -lt results/verification_t17/
```

T16 và T17 có tổng cộng 365809 phép kiểm tra theo cấu hình tham chiếu.

T17 xác nhận tương đương trong phạm vi mô phỏng, không phải chứng minh tương đương hình thức.

Kiểm chứng hình thức bổ sung B01 bằng Yosys đã đạt bước cơ sở và quy nạp tại cấu hình tham chiếu 16 × 8 bit; đây là hồ sơ thực nghiệm riêng.

### 26.8. Quan sát dạng sóng bằng GTKWave

Cài đặt công cụ giao diện nếu chưa có:

```bash
bash fifo.sh gui
```

Thực hiện mô phỏng riêng để tạo dạng sóng:

```bash
bash scripts/run_sim_a.sh
bash scripts/run_sim_b.sh
```

Kiểm tra các file VCD:

```bash
ls -lh sim/waveforms/
```

Kiểm tra thời gian cập nhật để xác định file vừa được tạo, tránh nhầm với file tham chiếu có sẵn.

Mở dạng sóng FIFO A:

```bash
gtkwave sim/waveforms/sync_fifo_count.vcd &
```

Mở dạng sóng FIFO B:

```bash
gtkwave sim/waveforms/sync_fifo_pointer.vcd &
```

Sau khi cửa sổ GTKWave xuất hiện:

1. Quan sát vùng SST bên trái.
2. Chọn module testbench hoặc module FIFO.
3. Chọn các tín hiệu clock, reset, dữ liệu vào, dữ liệu ra, điều khiển đọc/ghi, full và empty theo tên thực tế trong thiết kế.
4. Nhấn Append để thêm tín hiệu vào vùng Wave.
5. Sử dụng Zoom Fit để hiển thị toàn bộ dạng sóng.
6. Phóng to từng khoảng thời gian để kiểm tra hoạt động.

Các nội dung cần quan sát:

| Tín hiệu hoặc trạng thái | Nội dung kiểm tra |
|---|---|
| Clock | Xác định thời điểm cập nhật trạng thái |
| Reset | Đưa FIFO về trạng thái ban đầu |
| Write | Yêu cầu ghi dữ liệu |
| Read | Yêu cầu đọc dữ liệu |
| Data input | Giá trị được ghi vào FIFO |
| Data output | Giá trị được đọc ra |
| Full | FIFO không còn vị trí trống |
| Empty | FIFO không còn dữ liệu |

Dữ liệu được đọc ra phải tuân theo thứ tự ghi vào trước, đọc ra trước đối với các giao dịch hợp lệ.

### 26.9. Kiểm tra cấu hình OpenLane

```bash
cat openlane/sync_fifo_count_phys/config.json
```

```bash
cat openlane/sync_fifo_pointer_phys/config.json
```

Hai file JSON cung cấp cấu hình triển khai vật lý tương ứng với FIFO A và FIFO B.

Kiểm tra thông tin môi trường tham chiếu:

```bash
bash fifo.sh info
```

Kiểm tra môi trường:

```bash
bash fifo.sh check
```

Các thông báo cần đạt:

```text
SOURCE_INTEGRITY_PASS
REPRODUCTION_ENVIRONMENT_PASS
```

Không tiếp tục khi môi trường còn lỗi.

### 26.10. Thực hiện quy trình RTL đến GDSII

```bash
bash fifo.sh full
```

Lệnh này gọi scripts/run_rtl2gds_ab.sh.

Chương trình tự động tạo thư mục làm việc độc lập và clone mã nguồn đã commit vào thư mục project bên trong.

Người thực hiện không phải tự tạo các file cấu hình môi trường.

Trong quá trình chạy, Terminal hiển thị 14 công đoạn.

| Công đoạn | Nội dung | Kết quả cần quan sát |
|---:|---|---|
| 1 | Kiểm tra môi trường | ENVIRONMENT_VALIDATION_PASS |
| 2 | Tạo workspace độc lập | ISOLATED_WORKSPACE_PASS |
| 3 | Kiểm chứng chức năng | FUNCTIONAL_VERIFICATION_PASS |
| 4 | Kiểm chứng T16 | T16_REPRODUCTION_PASS |
| 5 | Kiểm chứng T17 | T17_REPRODUCTION_PASS |
| 6 | Triển khai FIFO A | GDSII_A_GENERATED |
| 7 | Triển khai FIFO B | GDSII_B_GENERATED |
| 8 | Thu thập báo cáo vật lý | PHYSICAL_EVIDENCE_PASS |
| 9 | Chuẩn bị đầu vào phân tích | PHYSICAL_INPUT_MATCH_PASS |
| 10 | STA sau đi dây | STA_REPRODUCTION_PASS |
| 11 | Mô phỏng mức cổng | STREAMING_REPRODUCTION_PASS |
| 12 | Phân tích công suất | POWER_REPRODUCTION_PASS |
| 13 | Kiểm tra toàn vẹn | PHYSICAL_INPUT_INTEGRITY_PASS |
| 14 | Đối chiếu kết quả | REPRODUCTION_VALIDATION_PASS |

Trong công đoạn 6 và 7, OpenLane thực hiện các bước thiết kế vật lý.

| Bước | Ý nghĩa |
|---|---|
| Synthesis | Chuyển RTL thành netlist standard cell |
| Floorplan | Xác định vùng bố trí và cấu trúc mặt bằng |
| Placement | Bố trí các standard cell |
| CTS | Xây dựng cây phân phối xung nhịp |
| Routing | Tạo các kết nối vật lý |
| Parasitic extraction | Trích xuất thông số ký sinh |
| DRC | Kiểm tra quy tắc thiết kế |
| LVS | Đối chiếu layout và netlist |
| GDSII | Xuất dữ liệu layout cuối cùng |

Các bước trên được thực hiện tự động bằng các công cụ trong Docker container.

Không cần mở thủ công Yosys hoặc OpenROAD để điều khiển từng bước.

Kết quả cuối cùng:

```text
FULL_RTL_TO_GDSII_REPRODUCTION_PASS
FIFO_AB_COMPLETE
```

### 26.11. Xác định vị trí kết quả mới

```bash
FULL_ROOT="$(cat ~/fifo_latest_full_reproduction.txt)"
echo "$FULL_ROOT"
ls -lh "$FULL_ROOT"
```

Kiểm tra lần chạy đã hoàn thành:

```bash
grep -x 'FULL_RTL_TO_GDSII_REPRODUCTION_PASS' \
"$FULL_ROOT/logs/full_reproduction.log"
```

Xác định đường dẫn của hai lần triển khai:

```bash
RUN_A="$(cat "$FULL_ROOT/environment/latest_run_A.txt")"
RUN_B="$(cat "$FULL_ROOT/environment/latest_run_B.txt")"

OUT_A="$(cat "$FULL_ROOT/environment/latest_output_A.txt")"
OUT_B="$(cat "$FULL_ROOT/environment/latest_output_B.txt")"

echo "$RUN_A"
echo "$RUN_B"
echo "$OUT_A"
echo "$OUT_B"
```

Các biến trên chứa đường dẫn thực tế trên máy người thực hiện.

Không sử dụng đường dẫn cố định của máy tác giả.

### 26.12. Đọc kết quả tổng hợp Yosys

Xem báo cáo FIFO A:

```bash
less "$FULL_ROOT/reproduction_summary/synthesis/A_synthesis_stat.rpt"
```

Xem báo cáo FIFO B:

```bash
less "$FULL_ROOT/reproduction_summary/synthesis/B_synthesis_stat.rpt"
```

Tìm diện tích sau ánh xạ:

```bash
grep -H 'Chip area for module' \
"$FULL_ROOT"/reproduction_summary/synthesis/*.rpt
```

Kết quả tham chiếu:

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Synthesis cells | 600 | 573 |
| Mapped area (µm²) | 7130.5888 | 6904.1216 |

Mapped area là tổng diện tích standard cell sau tổng hợp, không phải diện tích toàn bộ die.

FIFO B giảm 3.18% mapped area so với FIFO A.

### 26.13. Kiểm tra dữ liệu thiết kế vật lý

```bash
find "$OUT_A/final" -type f | sort
```

```bash
find "$OUT_B/final" -type f | sort
```

Ý nghĩa các định dạng thường gặp:

| Định dạng | Nội dung |
|---|---|
| GDSII | Hình học layout cuối cùng |
| DEF | Vị trí cell và thông tin kết nối vật lý |
| Verilog netlist | Mạch logic sau triển khai |
| SDC | Ràng buộc thời gian |
| SPEF | Thông tin ký sinh phục vụ phân tích |

### 26.14. Mở layout FIFO A và FIFO B

```bash
bash fifo.sh view
```

Chương trình xác định hai file GDSII của lần chạy mới, kiểm tra kích thước, SHA-256 và trạng thái tái lập trước khi mở KLayout.

Có thể mở riêng từng kiến trúc:

```bash
klayout "$OUT_A/final/gds/sync_fifo_count.gds" &
```

```bash
klayout "$OUT_B/final/gds/sync_fifo_pointer.gds" &
```

Sau khi cửa sổ KLayout xuất hiện:

1. Quan sát danh sách cell.
2. Chọn top cell sync_fifo_count hoặc sync_fifo_pointer.
3. Sử dụng chức năng Zoom Fit để xem toàn bộ layout.
4. Phóng to để quan sát các standard cell.
5. Sử dụng danh sách Layers để bật hoặc tắt các lớp hiển thị.
6. Quan sát vùng bố trí cell, đường kết nối và mạng cấp nguồn.

Không chỉnh sửa hoặc lưu đè file GDSII.

Việc quan sát layout không thay thế kiểm tra DRC và LVS.

### 26.15. Kiểm tra DRC và LVS

```bash
cat "$FULL_ROOT/reproduction_summary/physical/A_key_metrics.txt"
```

```bash
cat "$FULL_ROOT/reproduction_summary/physical/B_key_metrics.txt"
```

Đọc báo cáo kiểm tra vật lý:

```bash
less "$FULL_ROOT/reproduction_summary/physical/A_manufacturability.rpt"
```

```bash
less "$FULL_ROOT/reproduction_summary/physical/B_manufacturability.rpt"
```

Kết quả tham chiếu:

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Magic DRC | 0 | 0 |
| LVS errors | 0 | 0 |
| Pin antenna violations | 0 | 0 |
| Net antenna violations | 0 | 0 |
| Clock fanout violations | 6 | 6 |

Cả hai kiến trúc vẫn còn sáu vi phạm giới hạn fanout trên mạng clock. Không được diễn giải kết quả DRC/LVS đạt thành thiết kế đã hoàn toàn sẵn sàng chế tạo.

### 26.16. Đọc kết quả STA

STA được thực hiện tự động tại công đoạn 10 bằng scripts/run_postroute_sta.sh trên dữ liệu vật lý vừa tạo.

```bash
grep -H -E \
'period_min|SETUP_WNS_NS|SETUP_TNS_NS|HOLD_WNS_NS|HOLD_TNS_NS' \
"$FULL_ROOT"/reproduction_summary/sta/*.log
```

Kết quả tham chiếu:

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Setup WNS (ns) | 13.380897 | 13.414628 |
| Hold WNS (ns) | 0.340383 | 0.301747 |
| Setup TNS (ns) | 0 | 0 |
| Hold TNS (ns) | 0 | 0 |
| Fmax thanh ghi – thanh ghi (MHz) | 352.34 | 331.60 |

WNS biểu thị độ dư thời gian nhỏ nhất trong phạm vi phân tích.

TNS biểu thị tổng độ dư thời gian âm của các đường vi phạm.

Setup và hold WNS không âm, TNS bằng 0 cho thấy các ràng buộc tương ứng được đáp ứng trong điều kiện khảo sát.

Fmax trong bảng trên là giới hạn thanh ghi – thanh ghi từ STA, không phải tần số đo trên chip thực tế hoặc giới hạn của toàn bộ IP có xét I/O.

### 26.17. Đọc kết quả phân tích công suất

Công đoạn 11 sử dụng scripts/run_power_streaming.sh để tạo dữ liệu hoạt động mức cổng.

Công đoạn 12 sử dụng scripts/run_power_analysis.sh để ước lượng công suất.

Xem nhật ký mô phỏng streaming:

```bash
less "$FULL_ROOT/logs/power_streaming.log"
```

Xem báo cáo công suất:

```bash
cat "$FULL_ROOT/reproduction_summary/power/A_power.txt"
```

```bash
cat "$FULL_ROOT/reproduction_summary/power/B_power.txt"
```

Điều kiện đánh giá:

- Công nghệ SKY130A.
- Góc công nghệ TT.
- Điện áp 1.80 V.
- Nhiệt độ 25 độ C.
- Tần số 50 MHz.
- Workload streaming 10000 chu kỳ.
- Gate-level zero-delay VCD.
- Nominal SPEF.

Kết quả tham chiếu:

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Total power (mW) | 0.7157553 | 0.7122506 |

FIFO B giảm khoảng 0.49% công suất ước lượng so với FIFO A trong điều kiện khảo sát.

### 26.18. Đối chiếu kết quả PPA

Chạy chương trình đối chiếu đã có trên GitHub:

```bash
cd ~/datn-a4-t01

python3 scripts/check_reproduced_results.py \
"$FULL_ROOT/reproduction_summary"
```

Chương trình đọc kết quả của lần chạy mới và so sánh với số liệu tham chiếu.

Kết quả kỳ vọng:

```text
FUNCTIONAL_EVIDENCE_PASS
REPRODUCTION_VALIDATION_PASS
```

Kiểm tra số chỉ tiêu MATCH trong nhật ký của lần chạy:

```bash
grep 'MATCH' \
"$FULL_ROOT/reproduction_summary/reproduction_validation.log"
```

Mục tiêu là 22/22 chỉ tiêu MATCH trong dung sai quy định.

Đọc báo cáo tổng hợp:

```bash
cat "$FULL_ROOT/reproduction_summary/REPRODUCTION_RESULTS.md"
```

Không sửa số liệu tham chiếu để ép kết quả MATCH.

### 26.19. Chạy chương trình demo

```bash
cd ~/datn-a4-t01
bash demo/run_demo.sh
```

Terminal sẽ hiển thị menu trình diễn đồ án.

Các mục LIVE thực hiện kiểm chứng trực tiếp.

Các mục SAVED mở dữ liệu đã lưu.

Các mục REPORT hiển thị báo cáo.

Chương trình demo phục vụ quan sát và trình bày. Kết quả SAVED hoặc REPORT không mặc nhiên là kết quả của lần tái lập mới.

### 26.20. Tiêu chí hoàn thành

Người thực hiện chỉ xác nhận hoàn thành tái lập sau khi kiểm tra:

- Môi trường và mã nguồn đúng phiên bản.
- Kiểm chứng chức năng A/B đạt.
- T16 đạt 16/16 lượt.
- T17 đạt 8/8 lượt.
- Tổng số lỗi kiểm chứng bằng 0.
- Hai file GDSII mới được tạo.
- Báo cáo STA và Power được tạo từ dữ liệu vật lý mới.
- 22/22 chỉ tiêu đối chiếu đạt MATCH.
- Các ngoại lệ clock fanout được ghi nhận.
- Nhật ký và báo cáo tổng hợp được lưu lại.

Kết quả trên máy độc lập phải được xác nhận bằng nhật ký thực tế của chính máy đó.
