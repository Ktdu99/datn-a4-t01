from pathlib import Path
import subprocess

repo = Path.home() / "ktdu-datn/datn-a4-t01"

base = Path(
    "evidence/source_commit.txt"
).read_text().strip()

entries = [
    ("6842ed6", "Khởi tạo kho mã nguồn đồ án."),
    ("4870052", "Bổ sung đặc tả và kế hoạch kiểm thử IP FIFO."),
    ("c4ebaa1", "Bổ sung RTL và kết quả kiểm tra ban đầu của FIFO A."),
    ("898b96b", "Hoàn thành kiểm chứng chức năng FIFO A."),
    ("5fec9ea", "Hoàn thành tổng hợp logic và STA FIFO A."),
    ("302d038", "Hoàn thành triển khai vật lý và GDSII FIFO A."),
    ("e9ff2ad", "Bổ sung RTL FIFO B sử dụng con trỏ mở rộng."),
    ("a3bb0ec", "Hoàn thành kiểm chứng chức năng FIFO B."),
    ("faaf8db", "Hoàn thành triển khai vật lý và GDSII FIFO B."),
    ("6cb1bc0", "Bổ sung kết quả so sánh PPA hai kiến trúc."),
    ("e7330b5", "Bổ sung phân tích công suất với tải streaming."),
    ("dae62cc", "Lưu kết quả kiểm chứng hồi quy A/B."),
    ("3af2ebc", "Bổ sung chương trình STA sau định tuyến."),
    ("b08ea72", "Bổ sung kết quả kiểm chứng T16 và T17."),
    ("4704cfe", "Cập nhật hướng dẫn dự án và đường dẫn tài liệu."),
    ("da04036", "Hoàn thiện quy trình tự động tái lập RTL đến GDSII."),
    ("72ca61a", "Mở rộng tài liệu hướng dẫn demo và tái lập."),
    ("510812c", "Điều chỉnh trình tự khởi tạo workspace."),
    ("7c4afcf", "Dọn kho mã nguồn và các tài liệu dư thừa."),
    ("58dd886", "Bổ sung phân tích Fmax có xét I/O và đường tới hạn."),
    ("772a9d6", "Bổ sung minh chứng STA và khảo sát chu kỳ clock."),
    ("a0ed776", "Đối chiếu STA đa góc công nghệ và ký sinh RC."),
    ("f0b460e", "Bổ sung nhật ký kiểm tra kết quả A08."),
    ("32b9f8f", "Phân tích công suất trên ba chế độ hoạt động."),
    ("b7ce6dd", "Phân tích công suất theo từng cell."),
    ("10377b7", "Khảo sát PPA theo mật độ đặt cell và chu kỳ clock."),
    ("b70384f", "Bổ sung log gốc của bốn lần kiểm nghiệm tái lập."),
    ("ea6e084", "Kiểm chứng lỗi có chủ đích, kiểm chứng hình thức và sửa seed."),
    ("01707f4", "Lưu minh chứng đầy đủ cho B01."),
    ("f51e521", "Khảo sát diện tích theo độ sâu bộ nhớ FIFO."),
    ("441b220", "Khảo sát cây clock và các vi phạm fanout.")
]

records = []

for sha, description in entries:

    subprocess.run(
        ["git", "-C", str(repo), "merge-base",
         "--is-ancestor", sha, base],
        check=True
    )

    result = subprocess.check_output(
        ["git", "-C", str(repo), "show",
         "-s", "--format=%H|%aI|%cI", sha],
        text=True
    ).strip()

    full_sha, author_date, commit_date = result.split("|")

    records.append((
        commit_date,
        full_sha,
        description
    ))

records.sort()

lines = [
    "# Nhật ký đồ án",
    "",
    "Bản đối chiếu bổ sung ngày 27/12/2026.",
    "",
    "Các mốc bên dưới được xác định từ ngày ghi nhận commit "
    "trong lịch sử Git của đồ án. Ngày commit không được sử "
    "dụng để suy diễn ngày bắt đầu công việc.",
    "",
    "Các nội dung được ghi bổ sung sau khi thực hiện được "
    "đối chiếu với commit và dữ liệu thực nghiệm tương ứng.",
    "",
    "## Các mốc công việc có minh chứng",
    "",
    "| Ngày ghi nhận | Nội dung công việc | Commit |",
    "|---|---|---|"
]

for date, sha, description in records:

    d = date[:10]

    year, month, day = d.split("-")

    formatted = f"{day}/{month}/{year}"

    url = (
        "https://github.com/Ktdu99/"
        f"datn-a4-t01/commit/{sha}"
    )

    lines.append(
        f"| {formatted} | {description} | "
        f"[{sha[:7]}]({url}) |"
    )

lines += [
    "",
    "## Ghi chú về quá trình đối chiếu",
    "",
    "- Các nội dung tìm hiểu lý thuyết trong tuần 1 và tuần 2 "
    "được lưu trong nhật ký cũ dưới dạng tự ghi nhận.",
    "- Đặc tả và RTL FIFO A đã được ghi nhận ngày 24/09/2026.",
    "- Kết quả kiểm chứng, tổng hợp và triển khai vật lý FIFO A "
    "được ghi nhận ngày 08/10/2026.",
    "- Các khoảng thời gian không có minh chứng commit cụ thể "
    "không được tự gán công việc hoặc ngày hoàn thành.",
    "- Các mốc báo cáo PPA ban đầu phản ánh kết quả tại thời "
    "điểm thực hiện. Kết luận hiện tại sử dụng các kiểm tra "
    "bổ sung sau nhận xét của giảng viên.",
    "",
    "Các kết quả kỹ thuật và nhật ký thực nghiệm được giữ nguyên."
]

Path(
    "revised/DECISION_LOG.md"
).write_text(
    "\n".join(lines) + "\n",
    encoding="utf-8"
)

print(f"VERIFIED_COMMIT_RECORDS={len(records)}")

print("A03_DECISION_LOG_PREPARATION_PASS")
