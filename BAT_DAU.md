# HƯỚNG DẪN CÀI ĐẶT VÀ TÁI LẬP ĐỒ ÁN FIFO IP TỪ ĐẦU

## 1. Thông tin đồ án

**Tên đề tài:** Thiết kế và đánh giá IP số FIFO từ RTL đến GDSII bằng quy trình EDA mã nguồn mở.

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

Nhánh cần sử dụng:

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
| Fmax (MHz) | 352,34 | 331,60 | 5,89% |
| Total power (mW) | 0,7157553 | 0,7122506 | 0,49% |

Mức giảm được tính bằng cách lấy FIFO A làm mốc.

FIFO B có diện tích cell và công suất ước lượng thấp hơn.
FIFO A có Fmax cao hơn trong điều kiện đã khảo sát.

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
