# HƯỚNG DẪN TÁI LẬP TOÀN BỘ QUY TRÌNH RTL ĐẾN GDSII

## 1. Thông tin đề tài

**Thiết kế và đánh giá IP số FIFO từ RTL đến GDSII bằng quy trình EDA mã nguồn mở.**

- Mã đề tài: A4-T01
- Sinh viên: Khổng Thị Dung
- Mã sinh viên: 21012374
- Giảng viên hướng dẫn: ThS. Đinh Văn Nam

## 2. Mục tiêu

Hướng dẫn thực hiện lại toàn bộ quy trình thiết kế
hai kiến trúc FIFO từ mã nguồn RTL đến layout GDSII,
phân tích thời gian và ước lượng công suất.

Quy trình cho phép đối chiếu kết quả mới với
các số liệu tham chiếu của đồ án.

## 3. Phạm vi tái lập

- Biên dịch và mô phỏng RTL.
- Kiểm chứng chức năng FIFO A và B.
- Kiểm chứng tham số T16.
- Kiểm chứng tương đương T17 bằng mô phỏng.
- Tổng hợp logic.
- Floorplanning.
- Placement.
- Clock Tree Synthesis.
- Routing.
- Trích xuất ký sinh.
- Kiểm tra DRC, LVS và antenna.
- Xuất layout GDSII.
- Phân tích STA sau đi dây.
- Mô phỏng hoạt động mức cổng.
- Ước lượng công suất.
- Đối chiếu PPA.
- Kiểm tra tính toàn vẹn dữ liệu.

## 4. Hai kiến trúc sử dụng

| Thông số | Kiến trúc A | Kiến trúc B |
|---|---|---|
| Phương pháp | Bộ đếm | Con trỏ mở rộng |
| Top module | sync_fifo_count | sync_fifo_pointer |
| DATA_WIDTH | 8 | 8 |
| DEPTH | 16 | 16 |
| Clock | 50 MHz | 50 MHz |
| PDK | SKY130A | SKY130A |

## 5. Chuẩn bị môi trường

Tham khảo:

[Môi trường thiết kế EDA](EDA_ENVIRONMENT.md)

Các thành phần bắt buộc gồm:

- Ubuntu hoặc Ubuntu trên WSL.
- Docker đang hoạt động.
- OpenLane đúng phiên bản.
- PDK SKY130A.
- Thư viện sky130_fd_sc_hd.
- Git.
- Python 3.
- Icarus Verilog và VVP.

GTKWave và KLayout trên máy chủ được sử dụng
khi cần quan sát kết quả bằng giao diện đồ họa.

## 6. Lấy mã nguồn

```bash
git clone --branch feature/fifo-ip --single-branch \
https://github.com/Ktdu99/datn-a4-t01.git
```

```bash
cd datn-a4-t01
```

```bash
git log -1 --oneline
git status --short
```

Ghi lại mã commit để xác định phiên bản thực nghiệm.

## 7. Kiểm tra môi trường

```bash
docker version
docker images
git -C ~/OpenLane rev-parse HEAD
readlink -f ~/.ciel/sky130A
```

```bash
ls -lh rtl/
ls -lh tb/
ls -lh scripts/
```

## 8. Chương trình tái lập

| File | Chức năng |
|---|---|
| scripts/run_rtl2gds_ab.sh | Điều phối quy trình tự động |
| scripts/run_fifo_openlane.sh | Chạy OpenLane cho từng kiến trúc |
| scripts/check_reproduced_results.py | Đối chiếu kết quả |
| scripts/collect_physical_a.py | Thu thập kết quả A |
| scripts/collect_physical_b.py | Thu thập kết quả B |
| scripts/run_postroute_sta.sh | Phân tích STA |
| scripts/run_power_streaming.sh | Mô phỏng công suất |
| scripts/run_power_analysis.sh | Phân tích công suất |
| scripts/analyze_power_streaming.tcl | Điều khiển OpenROAD |

Script run_fifo_openlane.sh được chương trình chính
sao chép vào môi trường làm việc riêng và sử dụng
file environment/setup_env.sh được tạo tự động.

## 9. Chạy toàn bộ quy trình bằng một lệnh

Từ thư mục gốc repository:

```bash
bash scripts/run_rtl2gds_ab.sh
```

Chương trình tự động tạo thư mục làm việc riêng
và sử dụng mã nguồn thiết kế đã commit.

Các thay đổi RTL chưa commit sẽ không được sử dụng
trong bản clone thực nghiệm.

## 10. Các công đoạn tự động

| Bước | Nội dung |
|---:|---|
| 1 | Kiểm tra môi trường |
| 2 | Tạo thư mục làm việc độc lập |
| 3 | Kiểm chứng chức năng RTL |
| 4 | Kiểm chứng T16 |
| 5 | Kiểm chứng T17 |
| 6 | Triển khai GDSII A |
| 7 | Triển khai GDSII B |
| 8 | Thu thập kết quả vật lý |
| 9 | Chuẩn bị dữ liệu phân tích mới |
| 10 | Phân tích STA |
| 11 | Mô phỏng Streaming |
| 12 | Phân tích công suất |
| 13 | Kiểm tra SHA-256 |
| 14 | Đối chiếu kết quả |

## 11. Kết quả kỳ vọng

Các thông báo quan trọng:

```text
ENVIRONMENT_VALIDATION_PASS
ISOLATED_WORKSPACE_PASS
FUNCTIONAL_VERIFICATION_PASS
T16_REPRODUCTION_PASS
T17_REPRODUCTION_PASS
RTL_TO_GDSII_A_PASS
RTL_TO_GDSII_B_PASS
PHYSICAL_EVIDENCE_PASS
PHYSICAL_INPUT_MATCH_PASS
STA_REPRODUCTION_PASS
STREAMING_REPRODUCTION_PASS
POWER_REPRODUCTION_PASS
PHYSICAL_INPUT_INTEGRITY_PASS
FUNCTIONAL_EVIDENCE_PASS
REPRODUCTION_VALIDATION_PASS
FULL_RTL_TO_GDSII_REPRODUCTION_PASS
```

Thời gian của lần chạy tham chiếu là 311 giây.

Thời gian thực tế phụ thuộc vào tài nguyên máy
và môi trường thực thi.

## 12. Vị trí lưu kết quả

Thư mục kết quả được tạo tự động theo mẫu:

    ~/fifo-full-reproduction-XXXXXXXX/

Khôi phục đường dẫn lần chạy gần nhất:

```bash
FULL_ROOT=$(cat ~/fifo_latest_full_reproduction.txt)
```

```bash
echo "$FULL_ROOT"
```

| Thư mục | Nội dung |
|---|---|
| project/ | Bản clone mã nguồn |
| environment/ | Biến môi trường và đường dẫn kết quả |
| logs/ | Nhật ký thực thi |
| analysis/ | Dữ liệu phân tích STA và công suất |
| comparison/ | Thông tin đối chiếu |
| reproduction_summary/ | Báo cáo và minh chứng tổng hợp |

## 13. Kiểm tra nhật ký

```bash
grep -E 'PASS|FAIL|ERROR|Reduction=' \
"$FULL_ROOT/logs/full_reproduction.log"
```

Xem 100 dòng cuối:

```bash
tail -n 100 "$FULL_ROOT/logs/full_reproduction.log"
```

## 14. Quan sát GDSII mới

```bash
OUT_A=$(cat "$FULL_ROOT/environment/latest_output_A.txt")
OUT_B=$(cat "$FULL_ROOT/environment/latest_output_B.txt")
```

Mở kiến trúc A:

```bash
klayout "$OUT_A/final/gds/sync_fifo_count.gds" &
```

Mở kiến trúc B:

```bash
klayout "$OUT_B/final/gds/sync_fifo_pointer.gds" &
```

Hai file trên là kết quả của lần triển khai mới.

## 15. Kiểm chứng chức năng

Kết quả tham chiếu:

| Nội dung | Kết quả |
|---|---:|
| T16 | 16/16 PASS |
| T17 | 8/8 PASS |
| Tổng phép kiểm tra mở rộng | 365.809 |
| Số lỗi | 0 |

Kiểm tra nhật ký:

```bash
grep -hE 'PASS|TOTAL_CHECKS|TOTAL_RUNS' \
"$FULL_ROOT"/reproduction_summary/verification/*.log
```

## 16. Kiểm tra kết quả vật lý

```bash
cat "$FULL_ROOT/reproduction_summary/physical/A_key_metrics.txt"
```

```bash
cat "$FULL_ROOT/reproduction_summary/physical/B_key_metrics.txt"
```

Kết quả tham chiếu:

| Metric | A | B |
|---|---:|---:|
| Magic DRC | 0 | 0 |
| LVS errors | 0 | 0 |
| Pin antenna violations | 0 | 0 |
| Net antenna violations | 0 | 0 |
| Clock fanout violations | 6 | 6 |

## 17. Kiểm tra diện tích cell

```bash
grep -H 'Chip area for module' \
"$FULL_ROOT"/reproduction_summary/synthesis/*.rpt
```

Kết quả tham chiếu:

- FIFO A đạt 7130,5888 µm².
- FIFO B đạt 6904,1216 µm².

Diện tích này là tổng diện tích standard cell
sau tổng hợp và ánh xạ công nghệ.

## 18. Kiểm tra thời gian

```bash
grep -H -E \
'period_min|SETUP_WNS_NS|SETUP_TNS_NS|HOLD_WNS_NS|HOLD_TNS_NS' \
"$FULL_ROOT"/reproduction_summary/sta/*.log
```

| Metric | FIFO A | FIFO B |
|---|---:|---:|
| Setup WNS (ns) | 13,380897 | 13,414628 |
| Hold WNS (ns) | 0,340383 | 0,301747 |
| Setup TNS (ns) | 0 | 0 |
| Hold TNS (ns) | 0 | 0 |
| Fmax (MHz) | 352,34 | 331,60 |

## 19. Kiểm tra công suất

```bash
grep -H -E '^Total|Annotated' \
"$FULL_ROOT"/reproduction_summary/power/*_power.txt
```

Điều kiện phân tích:

- Góc công nghệ TT.
- Điện áp 1,80 V.
- Nhiệt độ 25 °C.
- Tần số 50 MHz.
- Workload streaming 10.000 chu kỳ.
- Gate-level zero-delay VCD.
- Nominal SPEF.

## 20. So sánh PPA

| Metric | FIFO A | FIFO B | Mức giảm của B |
|---|---:|---:|---:|
| Synthesis cells | 600 | 573 | 4,50% |
| Mapped area (µm²) | 7130,5888 | 6904,1216 | 3,18% |
| Fmax (MHz) | 352,34 | 331,60 | 5,89% |
| Total power (mW) | 0,7157553 | 0,7122506 | 0,49% |

Công thức:

    Mức giảm (%) = (A - B) / A × 100

Kiến trúc B giảm diện tích cell và công suất
trong điều kiện khảo sát, đồng thời có Fmax
thấp hơn kiến trúc A.

## 21. Đối chiếu tự động

```bash
python3 scripts/check_reproduced_results.py \
"$FULL_ROOT/reproduction_summary"
```

Kết quả kỳ vọng:

```text
FUNCTIONAL_EVIDENCE_PASS
REPRODUCTION_VALIDATION_PASS
```

Chương trình đọc báo cáo mới và đối chiếu
với bộ số liệu tham chiếu được khai báo trong Python.

Các thông số số thực được so sánh theo sai số
tuyệt đối đã thiết lập cho từng metric.

## 22. Đọc báo cáo tổng hợp

```bash
cat "$FULL_ROOT/reproduction_summary/REPRODUCTION_RESULTS.md"
```

Báo cáo tham chiếu được lưu tại:

[REPRODUCTION_RESULTS.md](../results/reproduction_summary/REPRODUCTION_RESULTS.md)

## 23. Xử lý sự cố

| Sự cố | Cách xử lý |
|---|---|
| Docker không hoạt động | Kiểm tra Docker daemon |
| Thiếu Docker image | Kiểm tra và tải đúng image |
| Không tìm thấy PDK | Kiểm tra PDK_ROOT và SKY130A |
| Không tìm thấy flow.tcl | Kiểm tra OPENLANE_ROOT |
| Thiếu config.json | Kiểm tra thư mục thiết kế |
| Permission denied | Kiểm tra quyền thư mục làm việc |
| Mô phỏng thất bại | Xem log verification |
| STA thất bại | Kiểm tra DEF, SDC, SPEF |
| Power thất bại | Kiểm tra VCD, Liberty và SPEF |
| PPA khác tham chiếu | Đối chiếu phiên bản công cụ và cấu hình |

## 24. Phương án dự phòng

Nếu không đủ thời gian chạy toàn bộ quy trình,
có thể sử dụng chương trình demo:

```bash
bash demo/run_demo.sh
```

Chọn mục 8 để sử dụng minh chứng có sẵn.

Các dữ liệu dự phòng phục vụ trình bày
và phải được phân biệt với kết quả chạy mới.

## 25. Giới hạn và lưu ý

- Hai kiến trúc còn 6 vi phạm clock fanout mỗi thiết kế.
- Công suất phụ thuộc vào workload và điều kiện PVT.
- Fmax là kết quả ước lượng từ STA.
- Kết quả có thể thay đổi khi thay đổi công cụ hoặc PDK.
- T17 là kiểm chứng tương đương bằng mô phỏng.
- Kết quả chưa xác nhận thiết kế sẵn sàng chế tạo.
- Việc tái lập đã được kiểm nghiệm trên môi trường
  Ubuntu/WSL của người thực hiện.
- Các script tự động hóa được kiểm thử ban đầu
  với mã nguồn thiết kế tại commit 173194f.

## 26. Tài liệu liên quan

- [Môi trường EDA](EDA_ENVIRONMENT.md)
- [Chương trình demo](../demo/README.md)
- [Kịch bản bảo vệ](../demo/DEFENSE_RUNBOOK.md)
- [Phương án dự phòng](../demo/FALLBACK.md)
- [Chương trình tự động](../scripts/run_rtl2gds_ab.sh)
- [Chương trình đối chiếu](../scripts/check_reproduced_results.py)
- [Kết quả tái lập](../results/reproduction_summary/REPRODUCTION_RESULTS.md)
