#!/usr/bin/env python3

from pathlib import Path
from decimal import Decimal
import re
import sys

ROOT = Path(__file__).resolve().parents[1]


def read_file(path):
    file = ROOT / path

    if not file.is_file():
        raise FileNotFoundError(f"Missing file: {file}")

    return file.read_text(encoding="utf-8")


def number(value):
    value = value.replace("*", "").strip()
    value = value.replace("MHz", "").strip()

    if "," in value:
        value = value.replace(".", "").replace(",", ".")

    return Decimal(value)


def read_table(path, metric):
    text = read_file(path)

    aliases = {
        "Synthesized cell area": [
            "Synthesized cell area",
            "Synthesis mapped area",
            "Tổng diện tích cell sau tổng hợp",
            "Diện tích cell sau tổng hợp"
        ],

        "Fmax được báo cáo": [
            "Fmax được báo cáo",
            "Reported Fmax",
            "Fmax báo cáo",
            "Fmax từ STA"
        ]
    }

    keywords = aliases.get(metric, [metric])

    for line in text.splitlines():

        if not line.strip().startswith("|"):
            continue

        cells = [
            item.strip().replace("*", "").replace("`", "")
            for item in line.strip().strip("|").split("|")
        ]

        if len(cells) < 3:
            continue

        label = cells[0].casefold()

        if any(
            keyword.casefold() in label
            for keyword in keywords
        ):
            print(f"[OK] Found metric: {cells[0]}")

            return number(cells[1]), number(cells[2])

    raise ValueError(
        f"Metric not found: {metric} in {path}"
    )


def read_power(architecture):
    path = f"results/power_summary/{architecture}_power.txt"

    for line in read_file(path).splitlines():
        if line.strip().startswith("Total "):
            values = line.split()

            # Convert W to mW
            return Decimal(values[4]) * 1000

    raise ValueError(f"Total power not found: {architecture}")


def reduction(a, b):
    if a == 0:
        raise ValueError("Reference value is zero")

    return (a - b) / a * 100


def read_metrics(architecture):
    folder = architecture.lower()

    path = (
        f"results/physical_{folder}/"
        f"PHYS_{architecture}_50MHZ/key_metrics.txt"
    )

    metrics = {}

    for line in read_file(path).splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            metrics[key.strip()] = value.strip()

    return metrics


try:
    area_a, area_b = read_table(
        "results/ppa_root_cause/cell_and_timing_comparison.md",
        "Synthesized cell area"
    )

    power_a = read_power("A")
    power_b = read_power("B")

    freq_a, freq_b = read_table(
        "results/sta_summary/sta_comparison.md",
        "Fmax được báo cáo"
    )

    metrics_a = read_metrics("A")
    metrics_b = read_metrics("B")

    cells_a = Decimal(metrics_a["synth_cell_count"])
    cells_b = Decimal(metrics_b["synth_cell_count"])

    print("=" * 72)
    print("        FIFO IP - POWER PERFORMANCE AREA COMPARISON")
    print("=" * 72)

    print("Architecture A : Count-based FIFO")
    print("Architecture B : Extended-pointer FIFO")
    print("Technology     : SKY130A")
    print("Library        : sky130_fd_sc_hd")
    print("DATA_WIDTH     : 8 bits")
    print("DEPTH          : 16")
    print("Clock          : 50 MHz / 20 ns")

    print("-" * 72)

    print(
        f"{'Metric':<26}"
        f"{'FIFO A':>14}"
        f"{'FIFO B':>14}"
        f"{'Reduction':>15}"
    )

    print("-" * 72)

    rows = [
        ("Synthesis cells", cells_a, cells_b, 0),
        ("Mapped area (um2)", area_a, area_b, 4),
        ("Fmax (MHz)", freq_a, freq_b, 2),
        ("Total power (mW)", power_a, power_b, 7)
    ]

    for label, a, b, digits in rows:
        print(
            f"{label:<26}"
            f"{a:>14.{digits}f}"
            f"{b:>14.{digits}f}"
            f"{reduction(a, b):>14.2f}%"
        )

    print("=" * 72)
    print("PHYSICAL VERIFICATION")
    print("=" * 72)

    for label, key in [
        ("Magic DRC violations", "magic_drc_violations"),
        ("LVS errors", "lvs_total_errors"),
        ("Clock fanout violations",
         "clock_max_fanout_violation_count")
    ]:
        print(
            f"{label:<30}"
            f"A = {metrics_a[key]:<8}"
            f"B = {metrics_b[key]}"
        )

    print()
    print("POWER ANALYSIS CONDITIONS")
    print("-" * 72)
    print("Corner       : TT")
    print("Temperature  : 25 degrees C")
    print("Voltage      : 1.80 V")
    print("Workload     : Streaming")
    print("Cycles       : 10000")
    print("Activity     : Gate-level zero-delay VCD")
    print("Parasitics   : Nominal SPEF")

    print()
    print("CONCLUSION")
    print("-" * 72)

    print(
        f"Mapped area reduction: "
        f"{reduction(area_a, area_b):.2f}%"
    )

    print(
        f"Estimated power reduction: "
        f"{reduction(power_a, power_b):.2f}%"
    )

    print(
        f"Fmax reduction: "
        f"{reduction(freq_a, freq_b):.2f}%"
    )

    print()
    print("Positive reduction means FIFO B has a lower value.")
    print("Lower Fmax represents a performance trade-off.")
    print("Power results apply only to the tested workload.")
    print("Clock fanout violations require separate review.")

    print()
    print("=" * 72)
    print("PPA_REPORT_GENERATED")
    print("=" * 72)

except Exception as error:
    print(f"[ERROR] {error}")
    sys.exit(1)
