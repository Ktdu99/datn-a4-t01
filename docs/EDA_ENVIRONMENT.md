# HƯỚNG DẪN CÀI ĐẶT VÀ KIỂM TRA MÔI TRƯỜNG EDA TỪ ĐẦU

## 1. Thông tin đề tài

**Tên đề tài:** Thiết kế và đánh giá IP số từ RTL đến GDSII bằng quy trình EDA mã nguồn mở.

- Mã đề tài: A4-T01
- Sinh viên: Khổng Thị Dung
- Mã sinh viên: 21012374
- Giảng viên hướng dẫn: ThS. Đinh Văn Nam
- Công nghệ: SKY130A
- Thư viện standard cell: sky130_fd_sc_hd

## 2. Mục đích và đối tượng sử dụng

Tài liệu hướng dẫn người sử dụng một máy tính độc lập, chưa được cài đặt môi trường thiết kế vi mạch, chuẩn bị đầy đủ các công cụ cần thiết để tái lập đồ án FIFO IP.

Người thực hiện không cần tự viết mã nguồn RTL, testbench, chương trình Bash, Python hoặc Tcl.

Toàn bộ chương trình cài đặt và cấu hình cần thiết đã được cung cấp trong repository GitHub của đồ án.

Sau khi hoàn thành tài liệu này, máy tính cần có khả năng:

- Biên dịch và mô phỏng RTL.
- Thực hiện kiểm chứng chức năng.
- Quan sát dạng sóng bằng GTKWave.
- Chạy OpenLane trong Docker.
- Sử dụng PDK SKY130A.
- Tổng hợp logic bằng Yosys.
- Triển khai vật lý bằng OpenROAD.
- Kiểm tra DRC và LVS.
- Quan sát layout bằng KLayout.
- Phân tích STA và công suất.

---

## 3. Yêu cầu hệ thống

### 3.1. Cấu hình máy tính đề xuất

| Thành phần | Khuyến nghị |
|---|---|
| CPU | Intel hoặc AMD x86_64 |
| Số lõi CPU | Từ 4 lõi |
| RAM | 8–16 GB trở lên |
| Dung lượng trống | Từ 20 GB |
| Hệ điều hành | Ubuntu hoặc Windows sử dụng WSL2 |
| Internet | Cần trong quá trình cài đặt |
| Quyền quản trị | Có quyền sudo hoặc được quản trị viên hỗ trợ |
| GPU rời | Không bắt buộc |

Dung lượng thực tế phụ thuộc vào Docker image, PDK và số lượng lần chạy.

Đây là cấu hình đề xuất, không phải cấu hình tối thiểu đã được kiểm chứng.

Docker image tham chiếu sử dụng kiến trúc amd64. Quy trình hiện tại không hỗ trợ trực tiếp máy ARM64.

### 3.2. Môi trường thực nghiệm tham chiếu

| Thành phần | Phiên bản |
|---|---|
| Ubuntu | 26.04.1 LTS trên WSL2 |
| Kiến trúc | x86_64 |
| Docker Engine | 29.8.0 |
| Git | 2.53.0 |
| Python | 3.14.4 |
| Icarus Verilog | 12.0 |
| GTKWave | 3.3.126 |
| KLayout | 0.30.0 |

Các công cụ cài trực tiếp bằng apt có thể có phiên bản khác tùy bản Ubuntu.

Phiên bản OpenLane, Docker image và PDK phải khớp với cấu hình tham chiếu.

---

## 4. Tổng quan môi trường EDA

Môi trường được chia thành hai nhóm.

### 4.1. Công cụ chạy trực tiếp trên Ubuntu

| Công cụ | Chức năng |
|---|---|
| Git | Tải và quản lý mã nguồn |
| Bash | Thực thi chương trình tự động |
| Python 3 | Kiểm chứng và xử lý kết quả |
| Icarus Verilog | Biên dịch RTL và testbench |
| VVP | Thực thi mô phỏng |
| GTKWave | Quan sát dạng sóng VCD |
| KLayout | Quan sát layout GDSII |
| Yosys | Hỗ trợ khảo sát tổng hợp trên máy chủ |
| Ciel | Quản lý và tải PDK |
| Docker | Quản lý container EDA |

### 4.2. Công cụ sử dụng trong môi trường OpenLane Docker

| Công cụ | Chức năng |
|---|---|
| OpenLane | Điều phối quy trình RTL đến GDSII |
| Yosys | Tổng hợp RTL thành netlist |
| ABC | Tối ưu và ánh xạ logic |
| OpenROAD | Floorplan, placement, CTS và routing |
| OpenSTA | Phân tích thời gian tĩnh |
| OpenRCX | Trích xuất ký sinh |
| Magic | Xử lý layout và kiểm tra DRC |
| Netgen | Kiểm tra LVS |
| KLayout | Hỗ trợ xử lý dữ liệu layout |

Người thực hiện không cần tự cài đặt riêng từng công cụ EDA trong Docker.

Docker image tham chiếu đã cung cấp môi trường công cụ phục vụ quy trình triển khai.

Yosys được cài bằng apt trên Ubuntu có thể khác phiên bản Yosys trong Docker. Kết quả tổng hợp tham chiếu của đồ án sử dụng môi trường OpenLane Docker.

---

## 5. Bước 1 – Chuẩn bị hệ điều hành Ubuntu

### 5.1. Đối với máy tính Windows

Mở Start Menu, tìm Windows PowerShell.

Chọn Run as administrator.

Chạy:

```powershell
wsl --install -d Ubuntu-24.04
```

Lệnh trên cài đặt WSL và Ubuntu.

Khởi động lại máy nếu Windows yêu cầu.

Sau khi hoàn thành, mở ứng dụng Ubuntu từ Start Menu.

Ubuntu sẽ yêu cầu tạo tên người dùng và mật khẩu trong lần khởi động đầu tiên.

Khi nhập mật khẩu, Terminal có thể không hiển thị ký tự. Đây là hành vi bình thường.

Kiểm tra WSL bằng PowerShell:

```powershell
wsl --update
wsl -l -v
```

Cột VERSION của Ubuntu cần có giá trị 2.

Ubuntu 24.04 là lựa chọn cài đặt đề xuất cho máy mới. Môi trường thực nghiệm tham chiếu sử dụng Ubuntu 26.04.1.

Tài liệu chính thức:

https://learn.microsoft.com/windows/wsl/install

### 5.2. Đối với máy đã cài Ubuntu

Bỏ qua bước cài đặt WSL.

Mở Terminal bằng tổ hợp phím Ctrl + Alt + T.

### 5.3. Kiểm tra hệ điều hành

Từ bước này, thực hiện các lệnh Bash trong Ubuntu Terminal.

```bash
cat /etc/os-release
```

Lệnh hiển thị tên và phiên bản hệ điều hành.

```bash
uname -m
```

Kết quả yêu cầu:

```text
x86_64
```

Kiểm tra số lõi CPU:

```bash
nproc
```

Kiểm tra RAM:

```bash
free -h
```

Kiểm tra dung lượng ổ đĩa:

```bash
df -h "$HOME"
```

Kiểm tra thư mục người dùng:

```bash
echo "$HOME"
```

Đường dẫn thư mục Home phụ thuộc vào tên tài khoản trên máy người thực hiện.

Không cần sử dụng tên tài khoản hoặc đường dẫn của tác giả đồ án.

---

## 6. Bước 2 – Cài Git và tải đồ án

### 6.1. Cài Git

```bash
sudo apt update
```

Lệnh cập nhật danh sách gói phần mềm từ kho Ubuntu.

```bash
sudo apt install -y git ca-certificates
```

Git được sử dụng để tải repository và xác định phiên bản mã nguồn.

Kiểm tra:

```bash
git --version
```

Kết quả cần hiển thị phiên bản Git đã cài đặt.

### 6.2. Tải repository

Trở về thư mục Home:

```bash
cd ~
```

Tải đúng nhánh đồ án:

```bash
git clone --branch feature/fifo-ip --single-branch \
https://github.com/Ktdu99/datn-a4-t01.git
```

Đối với phiên bản hồ sơ nộp A04, thay đối số `feature/fifo-ip` của lệnh clone bằng tên tag ghi trong báo cáo. Sau khi tải, đối chiếu `git rev-parse HEAD` với mã commit chính thức. Ở tag, Git có thể ở trạng thái detached HEAD (tên nhánh trống); đây là trạng thái bình thường. Nhánh phát triển không thay thế phiên bản hồ sơ đã cố định.

Lệnh trên tải toàn bộ các file đã được quản lý trong nhánh feature/fifo-ip.

Nếu repository yêu cầu xác thực, người thực hiện cần được cấp quyền truy cập.

Không sử dụng Download ZIP vì chương trình tái lập sử dụng thông tin phiên bản Git.

### 6.3. Truy cập thư mục đồ án

```bash
cd ~/datn-a4-t01
```

Kiểm tra:

```bash
pwd
git branch --show-current
git log -1 --oneline
git status --short
```

Kết quả tên nhánh:

```text
feature/fifo-ip
```

Ghi lại commit được hiển thị để xác định phiên bản sử dụng.

Bản clone mới thông thường không có nội dung hiển thị khi chạy git status --short.

### 6.4. Kiểm tra chương trình điều khiển

```bash
bash fifo.sh help
```

Terminal hiển thị các chức năng:

```text
bash fifo.sh install
bash fifo.sh gui
bash fifo.sh check
bash fifo.sh quick
bash fifo.sh rtl
bash fifo.sh setup
bash fifo.sh full
bash fifo.sh view
bash fifo.sh info
bash fifo.sh help
```

Lệnh help chỉ hiển thị danh sách chức năng, không thực hiện mô phỏng hoặc triển khai vật lý.

---

## 7. Bước 3 – Cài đặt công cụ cơ bản

### 7.1. Mục đích

Chuẩn bị môi trường để biên dịch Verilog, chạy testbench và các chương trình Python.

### 7.2. Chương trình sử dụng

```text
fifo.sh
reproducibility/install_tools.sh
```

Có thể đọc chương trình cài đặt:

```bash
less reproducibility/install_tools.sh
```

Nhấn q để thoát.

Không chỉnh sửa nội dung chương trình.

### 7.3. Thực hiện cài đặt

```bash
cd ~/datn-a4-t01
bash fifo.sh install
```

Không thêm sudo trước bash fifo.sh install.

Chương trình tự yêu cầu quyền sudo tại những bước cần cài gói Ubuntu.

### 7.4. Các công việc được thực hiện

1. Kiểm tra hệ điều hành Ubuntu.
2. Kiểm tra tài khoản người sử dụng.
3. Cập nhật kho phần mềm.
4. Cài đặt các công cụ hỗ trợ.
5. Cài Icarus Verilog.
6. Kiểm tra sự tồn tại của các công cụ.
7. Hiển thị phiên bản đã cài đặt.

Các gói được cài đặt gồm:

| Gói | Chức năng |
|---|---|
| git | Quản lý mã nguồn |
| curl, wget | Tải dữ liệu |
| ca-certificates | Hỗ trợ xác thực HTTPS |
| unzip, zip, tar, gzip | Nén và giải nén dữ liệu |
| make | Hỗ trợ xây dựng phần mềm |
| build-essential | Bộ công cụ biên dịch cơ bản |
| python3 | Thực thi Python |
| python3-pip | Quản lý gói Python |
| python3-venv | Tạo môi trường Python độc lập |
| software-properties-common | Quản lý nguồn phần mềm |
| iverilog | Biên dịch và mô phỏng RTL |

### 7.5. Kết quả dự kiến

Terminal hiển thị các thông báo kiểm tra tương tự:

```text
[OK] git
[OK] curl
[OK] wget
[OK] python3
[OK] iverilog
[OK] vvp
[OK] sha256sum
[OK] diff
[OK] tar
[OK] gzip
BASIC_TOOLS_INSTALLATION_PASS
```

Nếu xuất hiện BASIC_TOOLS_INSTALLATION_FAIL, chưa chuyển sang bước tiếp theo.

### 7.6. Kiểm tra thủ công

```bash
git --version
python3 --version
iverilog -V
vvp -V
```

Các lệnh trên chỉ hiển thị thông tin phiên bản công cụ.

Icarus Verilog biên dịch RTL và testbench.

VVP thực thi kết quả biên dịch để tạo dữ liệu mô phỏng.

---

## 8. Bước 4 – Cài đặt công cụ đồ họa

### 8.1. Mục đích

Chuẩn bị công cụ quan sát dạng sóng và layout.

### 8.2. Chương trình sử dụng

```text
reproducibility/install_gui.sh
```

### 8.3. Thực hiện

```bash
bash fifo.sh gui
```

Chương trình cài đặt:

- GTKWave.
- KLayout.
- Yosys trên Ubuntu.
- xdg-utils.

### 8.4. Kết quả dự kiến

```text
[OK] gtkwave
[OK] klayout
[OK] yosys
[OK] xdg-open
GUI_TOOLS_INSTALLATION_PASS
```

Kiểm tra vị trí công cụ:

```bash
command -v gtkwave
command -v klayout
command -v yosys
```

Kiểm tra phiên bản:

```bash
gtkwave --version
klayout -v
yosys -V
```

### 8.5. Kiểm tra giao diện đồ họa

```bash
echo "$DISPLAY"
echo "$WAYLAND_DISPLAY"
```

Trên Ubuntu Desktop hoặc WSL có hỗ trợ WSLg, ít nhất một biến thường được thiết lập.

Mở thử GTKWave:

```bash
gtkwave &
```

Cửa sổ GTKWave xuất hiện. Chưa có dạng sóng vì chưa mở file VCD.

Đóng cửa sổ sau khi kiểm tra.

Mở thử KLayout:

```bash
klayout &
```

Cửa sổ KLayout xuất hiện. Chưa có layout vì chưa mở file GDSII.

Đóng cửa sổ sau khi kiểm tra.

Nếu máy không hỗ trợ giao diện đồ họa, vẫn có thể thực hiện mô phỏng, tổng hợp và triển khai vật lý bằng Terminal.

---

## 9. Bước 5 – Cài đặt Docker

Docker cung cấp môi trường chứa các công cụ EDA với phiên bản tham chiếu.

Chỉ lựa chọn một trong hai phương pháp sau.

### 9.1. Phương pháp A: Windows sử dụng WSL2

Tải Docker Desktop tại:

https://www.docker.com/products/docker-desktop/

Thực hiện lần lượt:

1. Mở bộ cài Docker Desktop.
2. Hoàn thành quá trình cài đặt.
3. Khởi động Docker Desktop.
4. Mở Settings.
5. Kiểm tra tùy chọn Use the WSL 2 based engine.
6. Mở Resources.
7. Chọn WSL Integration.
8. Bật tích hợp với Ubuntu đang sử dụng.
9. Chọn Apply & Restart.
10. Chờ Docker Engine hoạt động.

Quay lại Ubuntu Terminal.

Không cài thêm Docker Engine trong cùng Ubuntu WSL nếu đã lựa chọn sử dụng Docker Desktop.

Tài liệu chính thức:

https://docs.docker.com/desktop/features/wsl/

### 9.2. Phương pháp B: Ubuntu cài trực tiếp

Cài Docker:

```bash
sudo apt update
sudo apt install -y docker.io
```

Khởi động dịch vụ:

```bash
sudo systemctl enable --now docker
```

Kiểm tra trạng thái:

```bash
sudo systemctl status docker --no-pager
```

Trạng thái mong đợi:

```text
active (running)
```

Cho phép tài khoản hiện tại sử dụng Docker:

```bash
sudo usermod -aG docker "$USER"
```

Đăng xuất khỏi Ubuntu và đăng nhập lại.

Nhóm docker có quyền tương đương root. Chỉ cấp quyền cho tài khoản đáng tin cậy và tuân thủ quy định quản trị của máy.

### 9.3. Kiểm tra Docker

```bash
docker --version
```

Lệnh hiển thị phiên bản Docker.

```bash
docker info
```

Lệnh kiểm tra khả năng kết nối Docker Engine.

```bash
docker run --rm hello-world
```

Docker sẽ tải image hello-world nếu máy chưa có.

Kết quả dự kiến:

```text
Hello from Docker!
```

Container thử nghiệm được tự động xóa sau khi kết thúc nhờ tùy chọn --rm.

Chỉ tiếp tục khi Docker hoạt động mà không cần thêm sudo vào lệnh docker.

---

## 10. Bước 6 – Kiểm tra cấu hình EDA tham chiếu

Quay lại thư mục đồ án:

```bash
cd ~/datn-a4-t01
```

Xem cấu hình:

```bash
bash fifo.sh info
```

Chương trình đọc file:

```text
reproducibility/versions.sh
```

Có thể xem trực tiếp:

```bash
cat reproducibility/versions.sh
```

### 10.1. OpenLane

Phiên bản tham chiếu: OpenLane v1.0.2.

Git commit:

```text
ff5509f65b17bfa4068d5336495ab1718987ff69
```

### 10.2. Docker image

```text
ghcr.io/the-openroad-project/openlane:ff5509f65b17bfa4068d5336495ab1718987ff69-amd64
```

Docker image ID:

```text
sha256:832662c878405772fdb759a11daf21c32fd50072be6b6f4305ca377b4650779a
```

### 10.3. Yosys trong môi trường tham chiếu

```text
Yosys 0.30+48
Git SHA: 14d50a176d5
```

### 10.4. OpenROAD

```text
41a51eaf4ca2171c92ff38afb91eb37bbd3f36da
```

### 10.5. PDK SKY130A

PDK revision:

```text
0fe599b2afb6708d281543108caf8310912f54af
```

Standard cell library:

```text
sky130_fd_sc_hd
```

### 10.6. Ciel

Phiên bản được chương trình cài đặt khi cần tải PDK mới:

```text
2.5.0
```

Không tự thay đổi các phiên bản trên để sử dụng bản mới nhất.

Thay đổi công cụ hoặc PDK có thể làm thay đổi kết quả tổng hợp, timing, công suất và layout.

---

## 11. Bước 7 – Tự động cài đặt OpenLane và PDK

### 11.1. Mục đích

Chuẩn bị đầy đủ môi trường thiết kế ASIC từ máy chưa có OpenLane, Docker image hoặc PDK.

### 11.2. Chương trình sử dụng

```text
fifo.sh
reproducibility/versions.sh
reproducibility/setup_eda.sh
reproducibility/check_environment.sh
```

### 11.3. Thực hiện cài đặt

```bash
cd ~/datn-a4-t01
bash fifo.sh setup
```

Không sử dụng sudo trước lệnh trên.

Không cần tự tạo môi trường Python, tự viết file cấu hình hoặc tải từng công cụ EDA bằng tay.

Chương trình sẽ tự thực hiện bảy công đoạn sau.

### 11.4. Công đoạn 1 – CHECK SYSTEM

Chương trình kiểm tra:

- Tài khoản người dùng không phải root.
- Kiến trúc CPU x86_64.
- Git.
- Python.
- Docker.
- Icarus Verilog.
- VVP.

Terminal hiển thị:

```text
STEP 1 - CHECK SYSTEM
[OK] git
[OK] python3
[OK] docker
[OK] iverilog
[OK] vvp
```

### 11.5. Công đoạn 2 – CHECK DOCKER ENGINE

Chương trình kiểm tra Docker Engine có hoạt động hay không.

Kết quả dự kiến:

```text
STEP 2 - CHECK DOCKER ENGINE
DOCKER_ENGINE_PASS
```

Nếu Docker Engine không hoạt động, chương trình dừng.

### 11.6. Công đoạn 3 – PREPARE OPENLANE

Nếu máy chưa có OpenLane, chương trình tự động:

1. Tải repository OpenLane.
2. Chọn đúng commit tham chiếu.
3. Đưa OpenLane vào thư mục cài đặt.
4. Kiểm tra flow.tcl.

Vị trí mặc định:

```text
~/OpenLane
```

Thông báo dự kiến trên máy mới:

```text
Downloading OpenLane...
OPENLANE_INSTALLATION_PASS
```

Nếu đã có OpenLane đúng phiên bản, chương trình sử dụng lại.

Nếu OpenLane khác phiên bản, chương trình báo lỗi và giữ nguyên thư mục hiện có.

### 11.7. Công đoạn 4 – PREPARE DOCKER IMAGE

Chương trình kiểm tra Docker image tham chiếu.

Nếu chưa có, chương trình tự tải image từ GitHub Container Registry.

Trong quá trình tải, Terminal có thể hiển thị tiến độ Downloading, Extracting và Pull complete.

Sau khi tải, chương trình đối chiếu image ID thực tế với image ID tham chiếu.

Kết quả dự kiến:

```text
DOCKER_IMAGE_INSTALLATION_PASS
```

Nếu image ID khác, chương trình dừng.

### 11.8. Công đoạn 5 – PREPARE SKY130A PDK

PDK là bộ dữ liệu công nghệ cung cấp thông tin về standard cell, quy tắc thiết kế, đặc tính điện và các lớp vật lý.

Nếu máy chưa có PDK, chương trình tự động:

1. Tạo môi trường Python virtual environment.
2. Cài Ciel phiên bản 2.5.0.
3. Tải đúng PDK revision.
4. Kích hoạt PDK SKY130A.
5. Kiểm tra thư mục PDK.

Terminal có thể hiển thị:

```text
Preparing Python virtual environment...
Installing Ciel...
Downloading SKY130A PDK...
SKY130A_INSTALLATION_PASS
```

Vị trí mặc định:

```text
~/fifo-a4-t01-tools/venv
~/.ciel/sky130A
```

Nếu PDK đúng phiên bản đã tồn tại, chương trình sử dụng lại và không cần tải Ciel mới.

Nếu PDK khác phiên bản, chương trình dừng và bảo toàn PDK hiện có.

### 11.9. Công đoạn 6 – VERIFY CONTAINER TOOLS

Chương trình khởi động một Docker container kiểm tra.

Container được cấp quyền đọc thư mục OpenLane và PDK.

Chương trình kiểm tra:

- OpenLane flow.tcl.
- File cấu hình công nghệ.
- Yosys trong container.
- OpenROAD trong container.

Terminal hiển thị vị trí và phiên bản Yosys, OpenROAD.

Kết quả dự kiến:

```text
CONTAINER_TOOLS_PASS
```

Không có cửa sổ đồ họa bắt buộc được mở tại công đoạn này.

### 11.10. Công đoạn 7 – FINAL ENVIRONMENT VALIDATION

Chương trình chạy:

```text
reproducibility/check_environment.sh
```

Toàn bộ môi trường và mã nguồn được kiểm tra.

Kết quả cuối cùng:

```text
SOURCE_INTEGRITY_PASS
REPRODUCTION_ENVIRONMENT_PASS
EDA_SETUP_PASS
ENV_READY
```

ENV_READY cho biết môi trường đã vượt qua bộ kiểm tra hiện có.

Thời gian cài đặt phụ thuộc tốc độ Internet, CPU, ổ đĩa và việc các thành phần đã được tải trước đó hay chưa.

Không đóng Terminal hoặc Docker trong quá trình cài đặt.

---

## 12. Bước 8 – Kiểm tra các thành phần vừa cài đặt

Các lệnh trong mục này giả định sử dụng đường dẫn mặc định.

Nếu sử dụng đường dẫn tùy chỉnh, cần thay bằng đường dẫn tương ứng.

### 12.1. Kiểm tra OpenLane

```bash
git -C ~/OpenLane rev-parse HEAD
```

Kết quả yêu cầu:

```text
ff5509f65b17bfa4068d5336495ab1718987ff69
```

Kiểm tra chương trình điều phối:

```bash
ls -lh ~/OpenLane/flow.tcl
```

File flow.tcl phải tồn tại.

### 12.2. Kiểm tra Docker image

```bash
docker images
```

Terminal hiển thị các Docker image đang có trên máy.

Kiểm tra chính xác image ID:

```bash
docker image inspect \
--format '{{.Id}}' \
ghcr.io/the-openroad-project/openlane:ff5509f65b17bfa4068d5336495ab1718987ff69-amd64
```

Kết quả phải khớp với image ID ở mục 10.2.

### 12.3. Kiểm tra Ciel

Nếu chương trình đã cài Ciel mới:

```bash
~/fifo-a4-t01-tools/venv/bin/ciel --version
```

Kết quả cần tương ứng phiên bản 2.5.0.

Nếu PDK đã tồn tại từ trước, môi trường Ciel này có thể không được tạo.

### 12.4. Kiểm tra PDK

```bash
readlink -f ~/.ciel/sky130A
```

Đường dẫn thực tế phải tương ứng với revision:

```text
0fe599b2afb6708d281543108caf8310912f54af
```

Kiểm tra thư viện standard cell:

```bash
ls ~/.ciel/sky130A/libs.ref/sky130_fd_sc_hd/
```

Kiểm tra cấu hình OpenLane:

```bash
ls ~/.ciel/sky130A/libs.tech/openlane/
```

### 12.5. Ý nghĩa các file công nghệ

| Định dạng | Chức năng |
|---|---|
| Liberty | Đặc tính timing và công suất của cell |
| LEF | Kích thước, chân và thông tin vật lý của cell |
| Technology LEF | Thông tin lớp kim loại và quy tắc công nghệ |
| Verilog | Mô hình logic của standard cell |
| Tcl | Cấu hình công nghệ cho công cụ EDA |

---

## 13. Bước 9 – Kiểm tra toàn bộ môi trường

### 13.1. Thực hiện

```bash
cd ~/datn-a4-t01
bash fifo.sh check
```

Lệnh gọi chương trình:

```text
reproducibility/check_environment.sh
```

Chương trình không chạy mô phỏng hoặc triển khai vật lý.

### 13.2. Các nhóm kiểm tra

| Nhóm | Nội dung |
|---:|---|
| 1 | Hệ điều hành, CPU, RAM, dung lượng |
| 2 | Công cụ cơ bản |
| 3 | Công cụ đồ họa tùy chọn |
| 4 | Docker Engine |
| 5 | OpenLane và Git commit |
| 6 | Docker image ID |
| 7 | PDK SKY130A và revision |
| 8 | Các file công nghệ |
| 9 | 23 file đầu vào của đồ án |
| 10 | Git repository |
| 11 | Ciel PDK Manager |
| 12 | Giao diện đồ họa |
| 13 | Tính toàn vẹn mã nguồn SHA-256 |

### 13.3. Kiểm tra file công nghệ

Chương trình kiểm tra bảy file công nghệ quan trọng:

```text
libs.tech/openlane/config.tcl

libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib

libs.ref/sky130_fd_sc_hd/lef/sky130_fd_sc_hd.lef

libs.ref/sky130_fd_sc_hd/techlef/sky130_fd_sc_hd__nom.tlef

libs.ref/sky130_fd_sc_hd/verilog/primitives.v

libs.ref/sky130_fd_sc_hd/verilog/sky130_fd_sc_hd.v

libs.ref/sky130_fd_sc_hd/lef/sky130_ef_sc_hd.lef
```

Các file phải tồn tại và không rỗng.

### 13.4. Kiểm tra mã nguồn bằng SHA-256

Thực hiện kiểm tra riêng nếu cần:

```bash
sha256sum -c reproducibility/input.sha256
```

Lệnh đối chiếu nội dung các file đầu vào với checksum tham chiếu.

Kết quả của từng file cần hiển thị OK.

Không sửa file input.sha256 để bỏ qua lỗi mã nguồn.

### 13.5. Kết quả dự kiến

```text
SOURCE_INTEGRITY_PASS

ENVIRONMENT SUMMARY

Errors   : 0
Warnings : 0

REPRODUCTION_ENVIRONMENT_PASS
```

Warnings có thể lớn hơn 0 nếu thiếu công cụ đồ họa, Ciel hoặc cấu hình hiển thị không bắt buộc.

Errors phải bằng 0.

Nếu xuất hiện REPRODUCTION_ENVIRONMENT_FAIL, cần xử lý lỗi trước khi tiếp tục.

---

## 14. Bước 10 – Kiểm tra hoạt động mô phỏng

Sau khi môi trường đã được kiểm tra, chạy:

```bash
bash fifo.sh quick
```

Chương trình sử dụng RTL và testbench có sẵn trên GitHub để kiểm chứng hai kiến trúc FIFO.

Không cần Docker để thực hiện riêng bài kiểm chứng RTL này.

Kết quả dự kiến:

```text
DEMO_A_PASS
DEMO_B_PASS
DEMO_LOG_VALIDATION_PASS
FIFO_AB_DEMO_PASS
```

Kết quả tham chiếu:

| Chỉ tiêu | FIFO A | FIFO B |
|---|---:|---:|
| Số chu kỳ | 466 | 466 |
| Số phép kiểm tra | 1402 | 1402 |
| Số lỗi | 0 | 0 |

Bước này xác nhận khả năng biên dịch và mô phỏng RTL trên máy người thực hiện.

Hướng dẫn kiểm chứng chi tiết được trình bày trong tài liệu BAT_DAU.md.

---

## 15. Vị trí lưu các thành phần

| Thành phần | Vị trí mặc định |
|---|---|
| Repository đồ án | ~/datn-a4-t01 |
| OpenLane | ~/OpenLane |
| PDK root | ~/.ciel |
| SKY130A | ~/.ciel/sky130A |
| Ciel virtual environment | ~/fifo-a4-t01-tools/venv |
| Nhật ký fifo.sh | ~/fifo-reproduction-logs |
| Workspace tái lập | ~/fifo-full-reproduction-XXXXXXXX |
| File ghi đường dẫn lần chạy mới nhất | ~/fifo_latest_full_reproduction.txt |

Docker image được quản lý trong vùng lưu trữ của Docker.

Không cần tự tìm hoặc sao chép các file nội bộ của Docker.

Các thư mục workspace và file đường dẫn lần chạy mới nhất chỉ xuất hiện sau khi bắt đầu thực hiện quy trình full.

---

## 16. Sử dụng môi trường cài đặt riêng

Nếu máy đã có OpenLane hoặc PDK khác phiên bản, không xóa hoặc ghi đè môi trường đang sử dụng.

Có thể chọn đường dẫn riêng:

```bash
export OPENLANE_ROOT="$HOME/fifo-tools/OpenLane"
export PDK_ROOT="$HOME/fifo-tools/pdk"
```

Sau đó chạy:

```bash
bash fifo.sh setup
```

Kiểm tra:

```bash
bash fifo.sh info
bash fifo.sh check
```

Khi thực hiện quy trình full, cần duy trì cùng giá trị OPENLANE_ROOT và PDK_ROOT.

Nếu đóng Terminal, cần thiết lập lại hai biến môi trường trước khi tiếp tục.

Các đường dẫn riêng phải chưa tồn tại hoặc chứa đúng phiên bản yêu cầu.

---

## 17. Điều kiện thiết kế tham chiếu

| Tham số | Giá trị |
|---|---|
| DATA_WIDTH | 8 bit |
| DEPTH | 16 phần tử |
| Clock frequency | 50 MHz |
| Clock period | 20 ns |
| SYNTH_STRATEGY | AREA 0 |
| SYNTH_CLOCK_UNCERTAINTY | 0.25 ns |
| SYNTH_CLOCK_TRANSITION | 0.15 ns |
| SYNTH_TIMING_DERATE | 0.05 |
| FP_CORE_UTIL | 35% |
| PL_TARGET_DENSITY | 0.45 |
| FP_ASPECT_RATIO | 1.0 |

Xem cấu hình FIFO A:

```bash
cat openlane/sync_fifo_count_phys/config.json
```

Xem cấu hình FIFO B:

```bash
cat openlane/sync_fifo_pointer_phys/config.json
```

Không chỉnh sửa các tham số khi mục tiêu là tái lập kết quả tham chiếu.

---

## 18. Điều kiện phân tích PVT

| Thành phần | Giá trị |
|---|---|
| Process | TT |
| Voltage | 1.80 V |
| Temperature | 25 °C |

Thư viện Liberty sử dụng:

```text
sky130_fd_sc_hd__tt_025C_1v80.lib
```

Trong đó:

- tt: góc công nghệ Typical–Typical.
- 025C: nhiệt độ danh định 25 °C.
- 1v80: điện áp danh định 1.80 V.

Kiểm tra thư viện với đường dẫn mặc định:

```bash
LIB="$HOME/.ciel/sky130A/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib"
```

```bash
grep -E 'nom_temperature|nom_voltage|nom_process' "$LIB"
```

Lệnh chỉ đọc thông tin thư viện, không chỉnh sửa file.

---

## 19. Điều kiện phân tích công suất

| Thông số | Giá trị |
|---|---|
| Workload | Streaming |
| Clock | 50 MHz |
| Số chu kỳ | 10000 |
| Switching activity | Gate-level zero-delay VCD |
| Parasitics | Nominal SPEF |
| Công cụ | OpenROAD |

Công suất được ước lượng từ hoạt động chuyển mạch, đặc tính thư viện và dữ liệu ký sinh trong điều kiện khảo sát.

Đây không phải công suất đo trực tiếp trên chip thực tế.

---

## 20. Xem nhật ký cài đặt

Chương trình fifo.sh tự lưu nhật ký vào:

```text
~/fifo-reproduction-logs/
```

Liệt kê nhật ký theo thời gian:

```bash
ls -lt ~/fifo-reproduction-logs/
```

Xác định nhật ký gần nhất:

```bash
LATEST_LOG="$(ls -t "$HOME"/fifo-reproduction-logs/fifo_*.log | head -n 1)"
```

Hiển thị đường dẫn:

```bash
echo "$LATEST_LOG"
```

Đọc nhật ký:

```bash
less "$LATEST_LOG"
```

Nhấn q để thoát.

Xem 50 dòng cuối:

```bash
tail -n 50 "$LATEST_LOG"
```

Tìm thông báo kiểm tra:

```bash
grep -E 'PASS|FAIL|ERROR|WARNING' "$LATEST_LOG"
```

Cần xác định đúng nhật ký tương ứng với lệnh vừa thực hiện.

---

## 21. Xử lý các lỗi thường gặp

### 21.1. Không tìm thấy fifo.sh

```bash
pwd
git branch --show-current
ls -lh fifo.sh
```

Quay lại thư mục đồ án:

```bash
cd ~/datn-a4-t01
```

### 21.2. Không tìm thấy gói phần mềm Ubuntu

```bash
sudo apt update
sudo apt install -y software-properties-common
sudo add-apt-repository universe
sudo apt update
```

Sau đó chạy lại chương trình cài đặt tương ứng.

### 21.3. Docker Engine unavailable

```bash
docker info
```

Nếu sử dụng Windows, kiểm tra Docker Desktop và WSL Integration.

Nếu sử dụng Ubuntu trực tiếp:

```bash
sudo systemctl status docker --no-pager
```

Khởi động lại dịch vụ nếu cần:

```bash
sudo systemctl start docker
```

### 21.4. Docker permission denied

Kiểm tra tài khoản:

```bash
groups
```

Trên Ubuntu sử dụng Docker Engine trực tiếp, kiểm tra quyền nhóm docker và đăng nhập lại sau khi được cấp quyền.

Không sử dụng sudo bash fifo.sh setup hoặc sudo bash fifo.sh full để bỏ qua lỗi.

### 21.5. OpenLane version mismatch

Kiểm tra:

```bash
git -C ~/OpenLane rev-parse HEAD
```

Nếu khác phiên bản tham chiếu, sử dụng môi trường cài đặt riêng theo mục 16.

Không xóa OpenLane đang có trên máy.

### 21.6. Docker image ID mismatch

Kiểm tra image ID theo mục 12.2.

Không sửa giá trị FIFO_IMAGE_ID để ép chương trình PASS.

Cần xác định nguyên nhân khác biệt và sử dụng đúng image tham chiếu.

### 21.7. PDK revision mismatch

```bash
readlink -f ~/.ciel/sky130A
```

Kiểm tra revision thực tế.

Nếu khác revision tham chiếu, sử dụng PDK_ROOT riêng theo mục 16.

### 21.8. Không tải được PDK

Kiểm tra Internet và dung lượng:

```bash
df -h "$HOME"
```

Kiểm tra môi trường Python:

```bash
python3 --version
```

Nếu thiếu thành phần hỗ trợ virtual environment:

```bash
sudo apt install -y python3-venv python3-pip
```

Sau khi khắc phục nguyên nhân, chạy lại:

```bash
bash fifo.sh setup
```

### 21.9. SOURCE_INTEGRITY_FAIL

```bash
sha256sum -c reproducibility/input.sha256
git status --short
```

Xác định file bị thay đổi.

Có thể tải một bản clone sạch vào thư mục khác để đối chiếu.

Không sửa checksum tham chiếu để bỏ qua lỗi.

### 21.10. Không mở được GTKWave hoặc KLayout

```bash
command -v gtkwave
command -v klayout
echo "$DISPLAY"
echo "$WAYLAND_DISPLAY"
```

Trên Windows, kiểm tra WSLg và phiên bản WSL.

Trên máy không có giao diện đồ họa, tiếp tục sử dụng Terminal để kiểm tra báo cáo.

### 21.11. Thiếu RAM hoặc dung lượng

```bash
free -h
df -h "$HOME"
docker info
```

Kiểm tra tài nguyên hệ thống và tài nguyên được cấp cho Docker.

Không xóa các workspace hoặc Docker image đang được sử dụng.

---

## 22. Tiêu chí hoàn thành cài đặt

Trước khi chuyển sang tái lập toàn bộ đồ án, cần xác nhận:

- [ ] Ubuntu hoạt động.
- [ ] CPU sử dụng kiến trúc x86_64.
- [ ] Repository được tải đúng nhánh.
- [ ] Git và Python hoạt động.
- [ ] Icarus Verilog và VVP hoạt động.
- [ ] Docker Engine hoạt động.
- [ ] OpenLane đúng commit.
- [ ] Docker image đúng ID.
- [ ] SKY130A đúng revision.
- [ ] Thư viện standard cell đầy đủ.
- [ ] Các file đầu vào vượt qua kiểm tra SHA-256.
- [ ] REPRODUCTION_ENVIRONMENT_PASS.
- [ ] Kiểm chứng nhanh FIFO A/B đạt.
- [ ] GTKWave và KLayout hoạt động nếu cần quan sát đồ họa.

Lệnh kiểm tra cuối:

```bash
bash fifo.sh check
```

Kết quả yêu cầu:

```text
Errors   : 0
REPRODUCTION_ENVIRONMENT_PASS
```

---

## 23. Chuyển sang quy trình tái lập đồ án

Sau khi hoàn thành môi trường, người thực hiện chuyển sang:

[Hướng dẫn thực hành từ đầu](../BAT_DAU.md)

[Hướng dẫn chi tiết RTL đến GDSII](RTL_TO_GDSII_REPRODUCTION.md)

Lệnh thực hiện toàn bộ quy trình:

```bash
bash fifo.sh full
```

Chương trình sẽ tạo workspace độc lập và thực hiện quy trình cho hai kiến trúc FIFO.

Kết quả được tạo trên máy người thực hiện, không chỉ mở dữ liệu GDSII và báo cáo có sẵn trong GitHub.

---

## 24. Giới hạn và phạm vi xác nhận

Quy trình sử dụng môi trường OpenLane, Docker image và PDK đã được cố định phiên bản nhằm tăng khả năng tái lập.

Các kết quả tham chiếu đã được kiểm nghiệm trên môi trường Ubuntu/WSL của tác giả.

Việc tải mới toàn bộ công cụ và tái lập trên một máy tính vật lý độc lập cần được xác nhận bằng nhật ký thực nghiệm của chính máy đó.

A11 lưu bốn lần kiểm nghiệm trên cùng máy phát triển (88/88 lượt đối chiếu). Xem [hồ sơ các lần chạy](../results/reproduction_summary/gvhd_a11/README.md) và [tổng hợp kết quả](KET_QUA_TONG_HOP.md).

Khác biệt về phiên bản Ubuntu, công cụ mô phỏng, tài nguyên hệ thống hoặc khả năng truy cập các kho tải phần mềm có thể ảnh hưởng đến quá trình cài đặt.

Kết quả PASS của bộ kiểm tra môi trường không đồng nghĩa với việc thiết kế đã hoàn thành toàn bộ quy trình RTL đến GDSII.

---

## 25. Tài liệu và minh chứng

- [Trang chủ đồ án](../README.md)
- [Hướng dẫn bắt đầu](../BAT_DAU.md)
- [Hướng dẫn RTL đến GDSII](RTL_TO_GDSII_REPRODUCTION.md)
- [Cấu hình phiên bản](../reproducibility/versions.sh)
- [Chương trình cài công cụ](../reproducibility/install_tools.sh)
- [Chương trình cài công cụ đồ họa](../reproducibility/install_gui.sh)
- [Chương trình thiết lập EDA](../reproducibility/setup_eda.sh)
- [Chương trình kiểm tra môi trường](../reproducibility/check_environment.sh)
- [Thông tin môi trường thực nghiệm](../results/reproduction_summary/environment/reproduction_environment.txt)
- [Báo cáo tái lập](../results/reproduction_summary/REPRODUCTION_RESULTS.md)
- [Hướng dẫn demo](../demo/README.md)

## 26. Nguồn công cụ chính thức

- Ubuntu: https://ubuntu.com/
- WSL: https://learn.microsoft.com/windows/wsl/
- Git: https://git-scm.com/
- Docker: https://docs.docker.com/
- OpenLane: https://github.com/The-OpenROAD-Project/OpenLane
- OpenROAD: https://github.com/The-OpenROAD-Project/OpenROAD
- Ciel: https://github.com/fossi-foundation/ciel
- SKY130: https://skywater-pdk.readthedocs.io/
- Yosys: https://github.com/YosysHQ/yosys
- Icarus Verilog: https://github.com/steveicarus/iverilog
- GTKWave: https://gtkwave.sourceforge.net/
- KLayout: https://www.klayout.de/

---

**KẾT THÚC HƯỚNG DẪN CÀI ĐẶT MÔI TRƯỜNG EDA**
