from pathlib import Path
import csv
import re

rows = []

matrix = list(csv.DictReader(
    open("evidence/a07_matrix.csv")
))

for item in matrix:

    case = item["case"]

    arch = item["FIFO"]

    run = Path(
        f"openlane/a07_{case}_{arch}/runs/A07_{case}_{arch}"
    )

    status = Path(
        f"evidence/{case}/{arch}_status.txt"
    )

    metrics = run / "reports/metrics.csv"

    if not status.exists():

        print(case, arch, "NO_STATUS")

        continue

    if "FLOW_STATUS=COMPLETED" not in status.read_text():

        print(case, arch, "FLOW_NOT_COMPLETED")

        continue

    if not metrics.exists():

        print(case, arch, "MISSING_METRICS")

        continue

    m = list(csv.DictReader(metrics.open()))

    assert len(m) == 1

    m = m[0]

    assert float(m["CLOCK_PERIOD"]) == float(
        item["clock_period_ns"]
    )

    assert float(m["PL_TARGET_DENSITY"]) == float(
        item["placement_density"]
    )

    assert m["SYNTH_STRATEGY"] == "AREA 0"

    reports = list(
        (run / "reports/synthesis").glob("*stat.rpt")
    )

    areas = []

    for report in reports:

        for value in re.findall(
            r"Chip area for module .*?:\s*([0-9.]+)",
            report.read_text()
        ):

            areas.append(float(value))

    assert areas, f"Area not found: {case} {arch}"

    assert len(set(areas)) == 1, (
        f"Multiple area values: {case} {arch}"
    )

    area = areas[0]

    row = [
        case,
        arch,
        item["clock_period_ns"],
        item["placement_density"],
        m["synth_cell_count"],
        area,
        m["NonPhysCells"],
        m["TotalCells"],
        m["CoreArea_um^2"],
        m["wire_length"],
        m["vias"],
        m["tritonRoute_violations"],
        m["Magic_violations"],
        m["lvs_total_errors"],
        m["flow_status"]
    ]

    rows.append(row)

    print(
        f"{case} {arch}: "
        f"cells={m['synth_cell_count']}, "
        f"area={area:.4f} um2, "
        f"DRC={m['Magic_violations']}, "
        f"LVS={m['lvs_total_errors']}"
    )

header = [
    "case",
    "FIFO",
    "clock_period_ns",
    "placement_density",
    "synth_cells",
    "mapped_area_um2",
    "nonphysical_cells",
    "total_instances",
    "core_area_um2",
    "wire_length_um",
    "vias",
    "routing_violations",
    "magic_drc",
    "lvs_errors",
    "flow_status"
]

with open(
    "evidence/a07_physical_summary.csv",
    "w",
    newline=""
) as f:

    writer = csv.writer(f)

    writer.writerow(header)

    writer.writerows(rows)

print(f"Completed layouts: {len(rows)}/10")

print("A07_PHYSICAL_EXTRACTION_COMPLETED")
