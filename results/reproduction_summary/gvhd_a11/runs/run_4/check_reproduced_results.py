#!/usr/bin/env python3

from pathlib import Path
import math
import re
import sys

ROOT = Path(__file__).resolve().parent

EVIDENCE = (
    Path(sys.argv[1]).resolve()
    if len(sys.argv) > 1
    else ROOT / "reproduction_summary"
)

OUTPUT = EVIDENCE / "REPRODUCTION_RESULTS.md"

REFERENCE = {
    "A": {
        "cells": 600,
        "area": 7130.5888,
        "fmax": 352.34,
        "power": 0.7157553,
        "setup_wns": 13.380896769350827,
        "hold_wns": 0.34038317572421795,
        "setup_tns": 0.0,
        "hold_tns": 0.0,
        "drc": 0,
        "lvs": 0,
        "fanout": 6,
    },
    "B": {
        "cells": 573,
        "area": 6904.1216,
        "fmax": 331.60,
        "power": 0.7122506,
        "setup_wns": 13.414628010328183,
        "hold_wns": 0.30174674724073486,
        "setup_tns": 0.0,
        "hold_tns": 0.0,
        "drc": 0,
        "lvs": 0,
        "fanout": 6,
    },
}

TOLERANCE = {
    "area": 0.00005,
    "fmax": 0.005,
    "power": 0.00000005,
    "setup_wns": 0.000001,
    "hold_wns": 0.000001,
}


def read_file(path):
    if not path.is_file() or path.stat().st_size == 0:
        raise FileNotFoundError(path)

    return path.read_text(
        encoding="utf-8",
        errors="replace",
    )


def extract(pattern, text):
    matches = re.findall(
        pattern,
        text,
        flags=re.MULTILINE,
    )

    if len(matches) != 1:
        raise ValueError(
            f"Expected one result for {pattern}, "
            f"found {len(matches)}"
        )

    value = float(matches[0])

    if not math.isfinite(value):
        raise ValueError("Invalid numeric result")

    return value


def read_metrics(arch):
    physical = read_file(
        EVIDENCE / "physical" /
        f"{arch}_key_metrics.txt"
    )

    synth = read_file(
        EVIDENCE / "synthesis" /
        f"{arch}_synthesis_stat.rpt"
    )

    sta = read_file(
        EVIDENCE / "sta" /
        f"{arch}_sta.log"
    )

    power = read_file(
        EVIDENCE / "power" /
        f"{arch}_power.txt"
    )

    streaming = read_file(
        EVIDENCE / "power" /
        f"{arch}_streaming.txt"
    )

    if "POWER_WORKLOAD_PASS" not in streaming:
        raise ValueError(
            f"Streaming verification failed for {arch}"
        )

    if "POSTROUTE STA COMPLETE" not in sta:
        raise ValueError(
            f"STA incomplete for {arch}"
        )

    data = {}

    for line in physical.splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            data[key.strip()] = value.strip()

    if data["flow_status"].lower() != "flow completed":
        raise ValueError(
            f"Physical flow incomplete for {arch}"
        )

    if not data["run_tag"].startswith(
        f"REPRO_{arch}_50MHZ_"
    ):
        raise ValueError(
            f"Unexpected run tag for {arch}"
        )

    for key in [
        "tritonroute_violations",
        "pin_antenna_violations",
        "net_antenna_violations",
    ]:
        if float(data[key]) != 0:
            raise ValueError(
                f"{arch} has violations in {key}"
            )

    return {
        "cells": int(data["synth_cell_count"]),
        "area": extract(
            r"Chip area for module .*?:\s*([0-9.]+)",
            synth,
        ),
        "fmax": extract(
            r"fmax\s*=\s*([0-9.]+)",
            sta,
        ),
        "power": 1000 * extract(
            r"^Total\s+\S+\s+\S+\s+\S+\s+"
            r"([0-9.eE+-]+)",
            power,
        ),
        "setup_wns": extract(
            r"^SETUP_WNS_NS=([0-9.eE+-]+)",
            sta,
        ),
        "hold_wns": extract(
            r"^HOLD_WNS_NS=([0-9.eE+-]+)",
            sta,
        ),
        "setup_tns": extract(
            r"^SETUP_TNS_NS=([0-9.eE+-]+)",
            sta,
        ),
        "hold_tns": extract(
            r"^HOLD_TNS_NS=([0-9.eE+-]+)",
            sta,
        ),
        "drc": int(data["magic_drc_violations"]),
        "lvs": int(data["lvs_total_errors"]),
        "fanout": int(
            data["clock_max_fanout_violation_count"]
        ),
    }


def reduction(a, b):
    return (a - b) / a * 100


results = {
    arch: read_metrics(arch)
    for arch in ("A", "B")
}

failures = []

print()
print("=" * 72)
print("FUNCTIONAL VERIFICATION VALIDATION")
print("=" * 72)

verification_files = {
    "functional_verification.log": [
        "FIFO_AB_DEMO_PASS",
        "DEMO_A_PASS",
        "DEMO_B_PASS",
        "DEMO_LOG_VALIDATION_PASS",
    ],
    "t16.log": [
        "T16_PARAMETER_MATRIX_PASS",
        "SOURCE_HASHES_PRESERVED_PASS",
    ],
    "t17.log": [
        "T17_EQUIVALENCE_MATRIX_PASS",
        "ALL_COVERAGE_COUNTERS_NONZERO_PASS",
        "CHECK_COUNT_CONSISTENCY_PASS",
        "SOURCE_HASHES_PRESERVED_PASS",
    ],
}

for filename, markers in verification_files.items():

    path = EVIDENCE / "verification" / filename

    if not path.is_file() or path.stat().st_size == 0:
        print(f"[FAIL] Missing log: {filename}")
        failures.append(f"missing:{filename}")
        continue

    content = read_file(path)

    for marker in markers:

        if marker in content:
            print(f"[PASS] {filename}: {marker}")

        else:
            print(f"[FAIL] {filename}: {marker}")
            failures.append(f"{filename}:{marker}")

if not failures:
    print("FUNCTIONAL_EVIDENCE_PASS")
else:
    print("FUNCTIONAL_EVIDENCE_FAIL")


report = [
    "# FIFO IP - Kết quả tái lập RTL đến GDSII",
    "",
    "## 1. Đối chiếu kết quả gốc và kết quả tái lập",
    "",
    "| Kiến trúc | Metric | Gốc | Tái lập | Đánh giá |",
    "|---|---|---:|---:|---|",
]

print("=" * 72)
print("FIFO IP - REPRODUCTION VALIDATION")
print("=" * 72)

for arch in ("A", "B"):

    print()
    print(f"ARCHITECTURE {arch}")

    for key, expected in REFERENCE[arch].items():

        actual = results[arch][key]

        tolerance = TOLERANCE.get(key, 0)

        matched = math.isclose(
            actual,
            expected,
            rel_tol=0,
            abs_tol=tolerance,
        )

        status = "MATCH" if matched else "DIFFERENT"

        if not matched:
            failures.append(f"{arch}:{key}")

        print(
            f"{key:18} "
            f"Reference={expected:<20} "
            f"Actual={actual:<20} "
            f"{status}"
        )

        report.append(
            f"| {arch} | {key} | {expected} | "
            f"{actual:.12g} | {status} |"
        )

    if results[arch]["setup_wns"] < 0:
        failures.append(f"{arch}:setup_violation")

    if results[arch]["hold_wns"] < 0:
        failures.append(f"{arch}:hold_violation")


report.extend([
    "",
    "## 2. So sánh PPA",
    "",
    "| Metric | FIFO A | FIFO B | Mức giảm của B |",
    "|---|---:|---:|---:|",
])

print()
print("=" * 72)
print("PPA COMPARISON")
print("=" * 72)

metrics = [
    ("cells", "Synthesis cells", 0),
    ("area", "Mapped area (um2)", 4),
    ("fmax", "Fmax (MHz)", 2),
    ("power", "Total power (mW)", 7),
]

for key, label, digits in metrics:

    a = results["A"][key]
    b = results["B"][key]

    percent = reduction(a, b)

    print(
        f"{label:24} "
        f"A={a:.{digits}f} "
        f"B={b:.{digits}f} "
        f"Reduction={percent:.2f}%"
    )

    report.append(
        f"| {label} | {a:.{digits}f} | "
        f"{b:.{digits}f} | {percent:.2f}% |"
    )


report.extend([
    "",
    "## 3. Điều kiện đánh giá",
    "",
    "- Công nghệ SKY130A.",
    "- Thư viện sky130_fd_sc_hd.",
    "- DATA_WIDTH bằng 8 bit.",
    "- DEPTH bằng 16 phần tử.",
    "- Clock mục tiêu 50 MHz.",
    "- Chu kỳ clock 20 ns.",
    "- Chiến lược tổng hợp AREA 0.",
    "- Công suất tại TT, 1.80 V và 25°C.",
    "- Workload streaming 10000 chu kỳ.",
    "- Gate-level zero-delay VCD.",
    "- Nominal SPEF cho phân tích công suất.",
    "",
    "## 4. Phương pháp đối chiếu",
    "",
    "Giá trị tái lập được trích xuất từ báo cáo "
    "tổng hợp, thiết kế vật lý, STA và công suất.",
    "",
    "Giá trị tham chiếu được khai báo trong "
    "chương trình kiểm tra theo báo cáo gốc.",
    "",
    "Sai số tuyệt đối cho phép được xác định "
    "theo độ chính xác hiển thị của từng metric.",
    "",
    "## 5. Giới hạn",
    "",
    "Mức giảm Fmax thể hiện sự đánh đổi hiệu năng.",
    "",
    "Công suất là giá trị ước lượng trong "
    "điều kiện workload đã khảo sát.",
    "",
    f"FIFO A còn {results['A']['fanout']} "
    "vi phạm clock fanout.",
    "",
    f"FIFO B còn {results['B']['fanout']} "
    "vi phạm clock fanout.",
    "",
    "Việc khớp số liệu không xác nhận "
    "thiết kế đã đủ điều kiện chế tạo.",
    "",
    "## 6. Kết quả kiểm tra",
    "",
])

print()
print("=" * 72)

if failures:
    status = "REPRODUCTION_VALIDATION_FAIL"

    report.append(f"**{status}**")
    report.append("")

    for item in failures:
        report.append(f"- {item}")
        print(f"[FAIL] {item}")

else:
    status = "REPRODUCTION_VALIDATION_PASS"
    report.append(f"**{status}**")

OUTPUT.write_text(
    "\n".join(report) + "\n",
    encoding="utf-8",
)

print(status)
print(f"Report: {OUTPUT}")
print("=" * 72)

sys.exit(1 if failures else 0)
