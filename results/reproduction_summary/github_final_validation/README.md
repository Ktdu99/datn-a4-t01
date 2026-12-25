# BÁO CÁO KIỂM NGHIỆM KHẢ NĂNG TÁI LẬP TỪ GITHUB

## 1. Thông tin chung

| Nội dung | Thông tin |
|---|---|
| Mã đề tài | A4-T01 |
| Sinh viên | Khổng Thị Dung |
| Mã sinh viên | 21012374 |
| Giảng viên hướng dẫn | ThS. Đinh Văn Nam |
| Ngày kiểm nghiệm | 25/12/2026 |
| Nhánh GitHub | feature/fifo-ip |
| Commit kiểm nghiệm | 7c6c9fd |
| Thời gian thực hiện luồng đầy đủ | 327 giây |
| Số chỉ tiêu đối chiếu | 22 |
| Số chỉ tiêu khớp | 22 |
| Kết quả | PASS |

**Tên đề tài:** Thiết kế và đánh giá IP số FIFO từ RTL đến GDSII bằng quy trình EDA mã nguồn mở.

Phiên bản mã nguồn được sử dụng trong lần kiểm nghiệm:

[Commit 7c6c9fd](https://github.com/Ktdu99/datn-a4-t01/tree/7c6c9fdfceadf814899c78b295306e0946a2b05b)

---

## 2. Mục tiêu kiểm nghiệm

Mục tiêu của quá trình kiểm nghiệm là đánh giá khả năng
tái lập kết quả thiết kế IP số FIFO từ mã nguồn được
lưu trữ trên GitHub.

Quá trình kiểm nghiệm tập trung vào các nội dung sau:

- Khả năng tải mã nguồn từ GitHub.
- Khả năng chuẩn bị môi trường EDA.
- Khả năng xác định đúng phiên bản công cụ.
- Khả năng kiểm tra tính toàn vẹn mã nguồn.
- Khả năng kiểm chứng chức năng hai kiến trúc FIFO.
- Khả năng tạo mới layout GDSII.
- Khả năng tái lập kết quả STA và công suất.
- Mức độ phù hợp giữa kết quả mới và kết quả tham chiếu.
- Khả năng bảo toàn mã nguồn sau khi chạy.

---

## 3. Phạm vi kiểm nghiệm

Hai kiến trúc FIFO được kiểm nghiệm trong cùng điều kiện thiết kế.

| Thông số | FIFO A | FIFO B |
|---|---|---|
| Kiến trúc | Bộ đếm | Con trỏ mở rộng |
| Top module | sync_fifo_count | sync_fifo_pointer |
| DATA_WIDTH | 8 | 8 |
| DEPTH | 16 | 16 |
| Dung lượng | 128 bit | 128 bit |
| Tần số mục tiêu | 50 MHz | 50 MHz |
| Chu kỳ clock | 20 ns | 20 ns |
| Công nghệ | SKY130A | SKY130A |
| Thư viện | sky130_fd_sc_hd | sky130_fd_sc_hd |
| Chiến lược tổng hợp | AREA 0 | AREA 0 |

Việc giữ nguyên các điều kiện trên giúp hạn chế
ảnh hưởng của sự khác biệt cấu hình khi đối chiếu
hai kiến trúc.

---

## 4. Môi trường kiểm nghiệm

### 4.1. Hệ thống

| Thành phần | Phiên bản hoặc cấu hình |
|---|---|
| Hệ điều hành | Ubuntu 26.04.1 LTS |
| Nền tảng | WSL2 |
| Kiến trúc CPU | x86_64 |
| Số bộ xử lý logic khả dụng | 12 |
| RAM khả dụng cho hệ thống | 11 GiB |
| Git | 2.53.0 |
| Python | 3.14.4 |
| Icarus Verilog | 12.0 |
| Docker Engine | 29.8.0 |
| Ciel | 2.5.0 |

### 4.2. Phiên bản OpenLane

```text
ff5509f65b17bfa4068d5336495ab1718987ff69
```

### 4.3. Docker image

```text
ghcr.io/the-openroad-project/openlane:ff5509f65b17bfa4068d5336495ab1718987ff69-amd64
```

### 4.4. Phiên bản PDK

```text
0fe599b2afb6708d281543108caf8310912f54af
```

Thông tin đầy đủ được lưu tại
[environment.txt](environment.txt).

---

## 5. Phương pháp kiểm nghiệm

Quá trình kiểm nghiệm được thực hiện bằng cách tạo
thư mục làm việc độc lập và tải lại mã nguồn từ GitHub.

OpenLane và SKY130A PDK được tải vào các thư mục
riêng trong lần thử cài đặt môi trường trước đó.

Lần kiểm nghiệm cuối sử dụng các thành phần vừa tải
cùng Docker image tham chiếu đã có trên máy.

### 5.1. Tải mã nguồn

```bash
git clone --branch feature/fifo-ip --single-branch \
https://github.com/Ktdu99/datn-a4-t01.git

cd datn-a4-t01
```

Để sử dụng đúng phiên bản đã kiểm nghiệm:

```bash
git checkout --detach 7c6c9fdfceadf814899c78b295306e0946a2b05b
```

### 5.2. Kiểm tra tính toàn vẹn đầu vào

```bash
sha256sum -c reproducibility/input.sha256
```

Tổng số tệp được kiểm tra là 23, bao gồm RTL,
testbench, cấu hình OpenLane và các script thực thi.

### 5.3. Chuẩn bị môi trường

```bash
bash fifo.sh setup
```

```bash
bash fifo.sh check
```

### 5.4. Kiểm chứng chức năng

```bash
bash fifo.sh quick
```

### 5.5. Tái lập toàn bộ quy trình

```bash
bash fifo.sh full
```

Chương trình thực hiện toàn bộ quy trình thiết kế
trong thư mục làm việc độc lập.

Hướng dẫn cài đặt từ máy mới được trình bày tại
[BAT_DAU.md](../../../BAT_DAU.md).

---

## 6. Kết quả kiểm tra môi trường

| Hạng mục | Kết quả |
|---|---|
| Kiểm tra kiến trúc CPU | PASS |
| Kiểm tra Docker Engine | PASS |
| Kiểm tra Docker image ID | PASS |
| Kiểm tra OpenLane commit | PASS |
| Kiểm tra SKY130A revision | PASS |
| Kiểm tra thư viện công nghệ | PASS |
| Kiểm tra 23 tệp đầu vào | PASS |
| Số lỗi môi trường | 0 |
| Số cảnh báo môi trường | 0 |

Thông báo kết quả:

```text
SOURCE_INTEGRITY_PASS
REPRODUCTION_ENVIRONMENT_PASS
EDA_SETUP_PASS
ENV_READY
```

---

## 7. Kết quả kiểm chứng chức năng

| Bài kiểm chứng | Kết quả |
|---|---|
| FIFO A | PASS |
| FIFO B | PASS |
| T16 Parameter Verification | 16/16 PASS |
| T17 Equivalence Verification | 8/8 PASS |

Kết quả kiểm chứng mở rộng:

| Nội dung | T16 | T17 |
|---|---:|---:|
| Số lượt chạy | 16 | 8 |
| Số chu kỳ | 34920 | 17383 |
| Số phép kiểm tra | 104824 | 260985 |
| Số lỗi | 0 | 0 |

Tổng cộng hai nhóm T16 và T17:

- 24 lượt chạy.
- 52.303 chu kỳ.
- 365.809 phép kiểm tra.
- 0 lỗi.

Kết quả cho thấy hai kiến trúc đáp ứng các yêu cầu
chức năng trong phạm vi các cấu hình và chuỗi kích thích
đã được kiểm nghiệm bằng mô phỏng.

---

## 8. Kết quả triển khai RTL đến GDSII

| Công đoạn | FIFO A | FIFO B |
|---|---|---|
| Kiểm tra cấu hình | PASS | PASS |
| Tổng hợp logic | PASS | PASS |
| Floorplanning | PASS | PASS |
| Placement | PASS | PASS |
| Clock Tree Synthesis | Hoàn thành | Hoàn thành |
| Routing | PASS | PASS |
| Trích xuất ký sinh | PASS | PASS |
| Xuất GDSII | PASS | PASS |
| Magic DRC | 0 lỗi | 0 lỗi |
| LVS | 0 lỗi | 0 lỗi |
| Clock fanout | 6 vi phạm | 6 vi phạm |

Hai tệp layout được tạo mới:

- sync_fifo_count.gds
- sync_fifo_pointer.gds

Kết quả xác nhận quy trình có thể tạo lại layout
cho cả hai kiến trúc từ phiên bản mã nguồn đã xác định.

---

## 9. Đối chiếu kết quả PPA

### 9.1. Kết quả tổng hợp

| Metric | FIFO A | FIFO B | Mức giảm của B |
|---|---:|---:|---:|
| Synthesis cells | 600 | 573 | 4,50% |
| Mapped area (µm²) | 7130,5888 | 6904,1216 | 3,18% |
| Fmax (MHz) | 352,34 | 331,60 | 5,89% |
| Total power (mW) | 0,7157553 | 0,7122506 | 0,49% |

Mức giảm được tính theo công thức:

R = (A − B) / A × 100%

Trong đó A là giá trị của kiến trúc sử dụng bộ đếm
và B là giá trị của kiến trúc sử dụng con trỏ mở rộng.

### 9.2. Phân tích diện tích

Kiến trúc B giảm 27 cell và 226,4672 µm²
diện tích cell sau ánh xạ so với kiến trúc A.

Mức giảm diện tích đạt 3,18%.

Chỉ tiêu này là tổng diện tích cell sau tổng hợp,
không bao gồm toàn bộ diện tích core hoặc die.

### 9.3. Phân tích hiệu năng

Fmax của FIFO A đạt 352,34 MHz.

Fmax của FIFO B đạt 331,60 MHz.

Fmax của FIFO B thấp hơn 20,74 MHz,
tương ứng mức giảm 5,89%.

Cả hai kiến trúc đều đáp ứng mục tiêu hoạt động 50 MHz
trong điều kiện phân tích đã sử dụng.

### 9.4. Phân tích công suất

Điều kiện ước lượng công suất:

- Process corner TT.
- Nhiệt độ 25 °C.
- Điện áp 1,80 V.
- Tần số 50 MHz.
- Workload streaming.
- 10000 chu kỳ đo.
- Duy trì 8 phần tử trong FIFO.
- Gate-level zero-delay VCD.
- Nominal SPEF.

Công suất ước lượng của FIFO B giảm 0,0035047 mW,
tương đương 3,5047 µW so với FIFO A.

Mức giảm tương đối đạt 0,49%.

Kết luận công suất được giới hạn trong điều kiện
hoạt động và mô hình phân tích nêu trên.

---

## 10. Đối chiếu kết quả STA

| Metric | FIFO A | FIFO B |
|---|---:|---:|
| Setup slack (ns) | 13,380897 | 13,414628 |
| Hold slack (ns) | 0,340383 | 0,301747 |
| Setup TNS (ns) | 0 | 0 |
| Hold TNS (ns) | 0 | 0 |
| Fmax (MHz) | 352,34 | 331,60 |

Các biên thời gian setup và hold đều dương.

Tổng độ dư thời gian âm của cả hai kiến trúc bằng 0
trong điều kiện phân tích tại 50 MHz.

---

## 11. Kết quả kiểm tra mức độ phù hợp

Mỗi kiến trúc được đối chiếu theo 11 chỉ tiêu.

| STT | Chỉ tiêu | FIFO A | FIFO B |
|---|---|---|---|
| 1 | Cells | MATCH | MATCH |
| 2 | Mapped area | MATCH | MATCH |
| 3 | Fmax | MATCH | MATCH |
| 4 | Total power | MATCH | MATCH |
| 5 | Setup worst slack | MATCH | MATCH |
| 6 | Hold worst slack | MATCH | MATCH |
| 7 | Setup TNS | MATCH | MATCH |
| 8 | Hold TNS | MATCH | MATCH |
| 9 | Magic DRC | MATCH | MATCH |
| 10 | LVS | MATCH | MATCH |
| 11 | Clock fanout violations | MATCH | MATCH |

Tổng hợp:

| Nội dung | Kết quả |
|---|---:|
| Tổng số chỉ tiêu đối chiếu | 22 |
| Số chỉ tiêu MATCH | 22 |
| Số chỉ tiêu DIFFERENT | 0 |
| Tỷ lệ khớp trong dung sai | 100% |

Bộ kiểm tra sử dụng sai số tuyệt đối được quy định
theo từng chỉ tiêu trong chương trình:

[check_reproduced_results.py](../../../scripts/check_reproduced_results.py)

Chi tiết dữ liệu:

- [Bảng đối chiếu 22 chỉ tiêu](metrics_validation.txt)
- [Báo cáo do chương trình tự động tạo](REPRODUCTION_RESULTS.md)

Tỷ lệ MATCH phản ánh mức độ phù hợp với số liệu
tham chiếu trong phạm vi bộ kiểm tra.

---

## 12. Thống kê các lần kiểm nghiệm

| Lần | Điều kiện | Thời gian | Kết quả |
|---|---|---:|---|
| 1 | Môi trường hiện có | 463 giây | PASS |
| 2 | Chạy lại môi trường hiện có | 351 giây | PASS |
| 3 | OpenLane và PDK tải mới | 292 giây | PASS |
| 4 | Clone GitHub phiên bản 7c6c9fd | 327 giây | PASS |

Ba lần chạy đầu sử dụng phiên bản cơ sở da04036.
Lần cuối sử dụng phiên bản đã tích hợp chương trình
điều khiển và hướng dẫn tái lập.

Các lần chạy đều được thực hiện trên cùng máy phát triển.

Thời gian thực hiện phụ thuộc tài nguyên máy tính,
trạng thái hệ thống và môi trường phần mềm.

Thời gian trên không bao gồm toàn bộ thời gian
tải và cài đặt công cụ.

---

## 13. Kiểm tra trạng thái mã nguồn sau khi chạy

Sau khi hoàn thành quá trình tái lập từ bản clone GitHub,
thực hiện:

```bash
git status --short
```

Lệnh không trả về danh sách tệp thay đổi.

Kết quả cho thấy trong lần kiểm nghiệm này,
quy trình chạy đầy đủ không tạo thay đổi được Git
phát hiện trong thư mục mã nguồn của bản clone.

Các kết quả thực nghiệm được lưu riêng trong
thư mục do chương trình tạo.

---

## 14. Kết quả cuối cùng

Các thông báo xác nhận hoàn thành:

```text
FUNCTIONAL_EVIDENCE_PASS
REPRODUCTION_VALIDATION_PASS
FULL_RTL_TO_GDSII_REPRODUCTION_PASS
FIFO_AB_COMPLETE
```

Quá trình kiểm nghiệm cho thấy phiên bản mã nguồn
được lưu trên GitHub có thể được tải lại và sử dụng
để triển khai hai kiến trúc FIFO đến GDSII.

Các kết quả chức năng, diện tích, thời gian,
công suất và những chỉ tiêu kiểm tra vật lý
đều phù hợp với số liệu tham chiếu
trong phạm vi các tiêu chí đã xác định.

---

## 15. Hạn chế và phạm vi kết luận

- Quá trình kiểm nghiệm được thực hiện trên cùng máy phát triển.
- Docker image tham chiếu đã có sẵn trên máy.
- Chưa xác nhận khả năng tái lập trên máy tính độc lập.
- Mỗi kiến trúc còn sáu vi phạm giới hạn fanout mạng clock.
- Công suất là giá trị ước lượng dựa trên mô hình.
- Fmax được xác định thông qua STA.
- Chưa thực hiện đo đạc trên chip chế tạo thực tế.

Việc khớp 22 chỉ tiêu không đồng nghĩa với việc
hai tệp GDSII giống nhau từng byte hoặc thiết kế
đã đáp ứng toàn bộ yêu cầu chế tạo thương mại.

---

## 16. Danh sách minh chứng

| Tệp | Nội dung |
|---|---|
| [environment.txt](environment.txt) | Thông tin môi trường kiểm nghiệm |
| [metrics_validation.txt](metrics_validation.txt) | 22 chỉ tiêu đối chiếu |
| [REPRODUCTION_RESULTS.md](REPRODUCTION_RESULTS.md) | Báo cáo tự động |
| [checksums.sha256](checksums.sha256) | Mã kiểm tra toàn vẹn |

---

## 17. Kiểm tra toàn vẹn bộ minh chứng

Từ thư mục gốc repository:

```bash
cd results/reproduction_summary/github_final_validation

sha256sum -c checksums.sha256
```

Kết quả mong đợi:

```text
README.md: OK
environment.txt: OK
metrics_validation.txt: OK
REPRODUCTION_RESULTS.md: OK
```

---

## 18. Tài liệu liên quan

- [Trang chủ đồ án](../../../README.md)
- [Hướng dẫn cài đặt từ đầu](../../../BAT_DAU.md)
- [Chương trình tái lập](../../../fifo.sh)
- [Hướng dẫn triển khai ASIC](../../../docs/RTL_TO_GDSII_REPRODUCTION.md)
- [Báo cáo PPA](../../ppa_summary/ppa_comparison.md)
- [Báo cáo công suất](../../power_summary/power_comparison.md)
- [Báo cáo STA](../../sta_summary/sta_comparison.md)
- [Báo cáo vật lý](../../physical_summary/physical_comparison.md)
