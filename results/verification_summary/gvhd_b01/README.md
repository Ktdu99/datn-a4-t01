# GVHD B01 – Kiểm chứng chức năng và kiểm chứng hình thức FIFO

## Cấu hình

- Độ rộng dữ liệu: 8 bit.
- Độ sâu FIFO: 16 phần tử.
- Công cụ mô phỏng: Icarus Verilog 12.0.
- Công cụ kiểm chứng hình thức: Yosys 0.52.

## Kiểm chứng lỗi có chủ đích

- RTL gốc dùng làm tham chiếu: 2/2 lượt đạt yêu cầu.
- Số trường hợp lỗi được tạo có chủ đích: 12.
- Seed: 1 và 20260924.
- Số trường hợp lỗi được phát hiện: 12/12.
- Số lượt mô phỏng phát hiện lỗi: 24/24.
- Tỷ lệ phát hiện lỗi: 100% đối với tập lỗi đã lựa chọn.

## Kiểm chứng hình thức

- Chứng minh bước cơ sở sau reset: PASS.
- Chứng minh bước quy nạp: PASS.
- Kiểm tra tính nhất quán trạng thái đầy và rỗng: PASS.
- Đối chứng âm tính M07: Phát hiện lỗi như dự kiến.

Phép chứng minh xác nhận tính tương đương của các tín hiệu full, empty, overflow, underflow và rd_data sau reset đối với mô hình RTL đồng bộ có độ sâu 16 và độ rộng 8 bit.

## Hiệu chỉnh seed

- Seed: 1, 2, 3, 4, 5 và 20260924.
- Số chu kỳ kích thích giả ngẫu nhiên mỗi lượt: 10000.
- Số cặp kết quả hồi quy đối chiếu: 12/12 MATCH.
- Số cặp dạng sóng đối chiếu: 12/12 MATCH.
- Số lỗi chức năng: 0.
- Cách gọi bộ sinh số giả ngẫu nhiên ban đầu được giữ nguyên.

## Minh chứng

Các thư mục rtl và tb lưu dữ liệu đầu vào gốc theo commit ghi trong source_commit.txt.

Thư mục seed_src chứa các testbench đã hiệu chỉnh.

Thư mục formal_src chứa các bản sao RTL đã bổ sung nội dung phục vụ kiểm chứng và chương trình chứng minh hình thức.

Nhật ký gốc, bảng tổng hợp CSV và dạng sóng đã nén được lưu trong results/gvhd_b01.

RTL gốc dùng làm tham chiếu không thay đổi.

## Tái lập thực nghiệm

Sao chép toàn bộ thư mục này sang một thư mục làm việc riêng có quyền ghi trước khi thực thi các lệnh sau.

    sha256sum -c manifest.sha256
    sha256sum -c results/gvhd_b01/source_inputs.sha256
    python3 scripts/run_b01_mutation.py
    python3 scripts/prepare_b01_formal.py
    yosys -s formal_src/base.ys
    yosys -s formal_src/induction.ys
    yosys -s formal_src/witness.ys
    yosys -s formal_src/negative_control.ys
    python3 scripts/fix_b01_seed.py
    python3 scripts/check_b01_seed.py
    python3 scripts/check_b01_seed_vcd.py

Phép chứng minh hình thức đối chứng âm tính dự kiến không đạt, tìm được phản ví dụ và trả về mã thoát khác 0.

Kết quả tái lập được tạo trong thư mục làm việc đã sao chép, không ghi đè lên thư mục minh chứng lưu trữ.
