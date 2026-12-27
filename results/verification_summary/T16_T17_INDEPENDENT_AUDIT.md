# Báo cáo kiểm tra và đối chiếu kết quả kiểm chứng T16 và T17

## Nguồn gốc và phạm vi

Tài liệu do sinh viên Khổng Thị Dung soạn với sự hỗ trợ
của công cụ AI. Số liệu sử dụng được tổng hợp từ dữ liệu
mô phỏng và hồ sơ kiểm chứng chức năng của đồ án.


Đây là tài liệu tổng hợp và đối chiếu dữ liệu kiểm chứng
chức năng trong phạm vi đồ án, không phải báo cáo đánh giá
độc lập của một tổ chức hoặc chuyên gia bên ngoài.

Tài liệu được ghi nhận lần đầu tại commit b08ea72 ngày
23/10/2026 và được cập nhật tại commit fffae17 ngày
22/11/2026.

Tên tệp lịch sử được giữ nguyên để bảo toàn các đường dẫn
đã sử dụng trong tài liệu và hồ sơ minh chứng của đồ án.

## Phương pháp kiểm chứng

- T16: Kiểm chứng hồi quy FIFO A và FIFO B tại nhiều cấu hình tham số.
- T17: Đối chiếu kết quả mô phỏng của hai kiến trúc theo từng chu kỳ
  với mô hình FIFO tham chiếu.
- Cấu hình khảo sát: 8 x 8, 8 x 16, 8 x 32 và 16 x 16 (độ rộng dữ liệu tính bằng bit x số phần tử).
- Seed: 1 và 20260924.
- Mã RTL được giữ nguyên trong các lượt kiểm chứng này.

## Kết quả

| Bài kiểm thử | Số lượt chạy | Số chu kỳ | Số phép kiểm tra | Số lỗi |
|---|---:|---:|---:|---:|
| T16 | 16 | 34920 | 104824 | 0 |
| T17 | 8 | 17383 | 260985 | 0 |
| Tổng cộng | 24 | 52303 | 365809 | 0 |

## Dữ liệu thực nghiệm

- T16: results/verification_t16/20261023_162821_187749
- T17: results/verification_t17/matrix_20261023_163641_700949

Các kết quả được tổng hợp từ nhật ký mô phỏng,
manifest và dữ liệu dạng sóng của các lượt kiểm chứng.

Báo cáo lịch sử ghi nhận việc đối chiếu SHA-256
của RTL, testbench và script tại thời điểm kiểm tra.

Các nhãn kết quả trong nhật ký ban đầu được giữ nguyên
để phục vụ truy vết:

    T16_INDEPENDENT_AUDIT_PASS
    T17_INDEPENDENT_AUDIT_PASS
    COMBINED_VERIFICATION_AUDIT_PASS

Các nhãn này được giữ nguyên từ tài liệu lịch sử để phục vụ truy vết, không biểu thị kết quả đánh giá của bên thứ ba.

## Phạm vi kết luận

T16 và T17 ghi nhận tổng cộng 24 lượt kiểm chứng,
365809 phép kiểm tra và 0 lỗi trong các cấu hình
và chuỗi kích thích đã thực hiện.

T17 là kiểm chứng tương đương dựa trên mô phỏng.

Kiểm chứng hình thức và kiểm chứng lỗi có chủ đích được
thực hiện bổ sung sau đó trong hồ sơ B01:

results/verification_summary/gvhd_b01/

Kết quả kiểm chứng chức năng không thay thế các kết quả
phân tích thời gian, công suất và kiểm tra vật lý.

## Giới hạn kiểm chứng

T17 kiểm tra dữ liệu đọc, full, empty, overflow và underflow.

Các bộ đếm độ bao phủ phản ánh những trường hợp biên đã
được khảo sát, không phải độ bao phủ toàn bộ mã RTL.

Kết quả T16 và T17 chỉ áp dụng cho các cấu hình và chuỗi
kích thích đã thực hiện.
