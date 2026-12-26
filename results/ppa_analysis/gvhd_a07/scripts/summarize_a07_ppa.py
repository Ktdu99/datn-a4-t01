from pathlib import Path
import csv
import re

physical = list(csv.DictReader(
    open("evidence/a07_physical_summary.csv")
))

assert len(physical) == 10

rows = []

for item in physical:

    case = item["case"]

    arch = item["FIFO"]

    base = Path(f"evidence/{case}")

    sta = (
        base / "analysis/sta" / f"{arch}_sta.log"
    ).read_text()

    power = (
        base / "analysis/power" / f"{arch}_power.txt"
    ).read_text()

    fmax = re.findall(
        r"period_min\s*=\s*([0-9.]+)"
        r"\s+fmax\s*=\s*([0-9.]+)",
        sta
    )

    assert len(fmax) == 2

    reg_fmax = float(fmax[0][1])

    io_fmax = float(fmax[1][1])

    setup = float(re.search(
        r"SETUP_WNS_NS=([^\s]+)",
        sta
    )[1])

    hold = float(re.search(
        r"HOLD_WNS_NS=([^\s]+)",
        sta
    )[1])

    assert setup >= 0
    assert hold >= 0

    total = re.search(
        r"^Total\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)",
        power,
        re.M
    )

    assert total

    power_mw = float(total[4]) * 1000

    sweep = list(csv.DictReader(
        open(base / "ratio_20pct/sweep_results.csv")
    ))

    lower = next(
        x for x in sweep
        if x["trial"] == "final_lower"
        and x["architecture"] == arch
    )

    upper = next(
        x for x in sweep
        if x["trial"] == "final_upper"
        and x["architecture"] == arch
    )

    low_t = float(lower["clock_period_ns"])

    high_t = float(upper["clock_period_ns"])

    assert 0 < high_t - low_t <= 0.00025

    assert float(lower["setup_wns_ns"]) < 0

    assert float(upper["setup_wns_ns"]) >= 0

    assert float(upper["hold_wns_ns"]) >= 0

    ratio_fmax = 1000 / high_t

    area = float(item["mapped_area_um2"])

    row = {
        "case": case,
        "FIFO": arch,
        "implementation_period_ns": item["clock_period_ns"],
        "placement_density": item["placement_density"],
        "synth_cells": item["synth_cells"],
        "mapped_area_um2": area,
        "total_instances": item["total_instances"],
        "fmax_reg_mhz": reg_fmax,
        "fmax_io4ns_mhz": io_fmax,
        "fmax_io20pct_mhz": ratio_fmax,
        "setup_50mhz_ns": setup,
        "hold_50mhz_ns": hold,
        "streaming_power_mw": power_mw,
        "drc": item["magic_drc"],
        "lvs": item["lvs_errors"]
    }

    rows.append(row)

    print(
        f"{case} {arch}: "
        f"Area={area:.4f}, "
        f"Freg={reg_fmax:.2f}, "
        f"Fio4={io_fmax:.2f}, "
        f"Fio20={ratio_fmax:.4f}, "
        f"Power={power_mw:.7f}"
    )

with open(
    "evidence/a07_ppa_all.csv",
    "w",
    newline=""
) as f:

    writer = csv.DictWriter(
        f,
        fieldnames=rows[0].keys()
    )

    writer.writeheader()

    writer.writerows(rows)

metrics = [
    "mapped_area_um2",
    "fmax_reg_mhz",
    "fmax_io4ns_mhz",
    "fmax_io20pct_mhz",
    "streaming_power_mw"
]

ranges = []

print("\n===== A07 MIN MAX COMPARISON =====")

for metric in metrics:

    a = [r[metric] for r in rows if r["FIFO"] == "A"]

    b = [r[metric] for r in rows if r["FIFO"] == "B"]

    amin, amax = min(a), max(a)

    bmin, bmax = min(b), max(b)

    overlap = max(amin, bmin) <= min(amax, bmax)

    ranges.append([
        metric, amin, amax, bmin, bmax,
        "YES" if overlap else "NO"
    ])

    print(
        f"{metric}: "
        f"A=[{amin:.6f}, {amax:.6f}] "
        f"B=[{bmin:.6f}, {bmax:.6f}] "
        f"overlap={overlap}"
    )

with open(
    "evidence/a07_ppa_ranges.csv",
    "w",
    newline=""
) as f:

    writer = csv.writer(f)

    writer.writerow([
        "metric",
        "A_min", "A_max",
        "B_min", "B_max",
        "overlap"
    ])

    writer.writerows(ranges)

print("\nA07_PPA_SUMMARY_PASS")
