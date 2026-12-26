from pathlib import Path
from decimal import Decimal
from collections import Counter
import csv
import os
import re

pdk = Path(os.environ["FIFO_PDK"])

lef_files = [
    pdk / "libs.ref/sky130_fd_sc_hd/lef/sky130_fd_sc_hd.lef",
    pdk / "libs.ref/sky130_fd_sc_hd/lef/sky130_ef_sc_hd.lef",
]

areas = {}

for lef in lef_files:

    assert lef.is_file(), lef

    master = None

    for raw in lef.read_text().splitlines():

        line = raw.strip()

        if line.startswith("MACRO "):

            master = line.split()[1]

        elif master and line.startswith("SIZE "):

            m = re.fullmatch(
                r"SIZE\s+([\d.]+)\s+BY\s+([\d.]+)\s*;",
                line
            )

            assert m, line

            area = (
                Decimal(m.group(1))
                * Decimal(m.group(2))
            )

            if master in areas:

                assert areas[master] == area

            areas[master] = area

        elif master and line == f"END {master}":

            master = None

clock_rows = list(csv.DictReader(
    open("evidence/b03_clock_tree_detail.csv")
))

rows = []

tops = {
    "A": "sync_fifo_count",
    "B": "sync_fifo_pointer"
}

def is_physical(master):

    short = master.rsplit("__", 1)[-1]

    return short.startswith((
        "fill_",
        "decap_",
        "tapvpwrvgnd_",
        "diode_"
    ))

for case in ("C25", "C10", "C5"):

    for arch, top in tops.items():

        run = Path(
            f"openlane/b03_{case}_{arch}/"
            f"runs/B03_{case}_{arch}"
        )

        text = (
            run / "results/final/def"
            / f"{top}.def"
        ).read_text()

        section = re.search(
            r"(?ms)^\s*COMPONENTS\s+(\d+)\s*;"
            r"(.*?)^\s*END COMPONENTS",
            text
        )

        assert section

        components = dict(re.findall(
            r"(?m)^\s*-\s+(\S+)\s+(\S+)",
            section.group(2)
        ))

        assert len(components) == int(
            section.group(1)
        )

        counts = Counter(components.values())

        assert set(counts) <= set(areas)

        all_area = sum(
            areas[cell] * count
            for cell, count in counts.items()
        )

        logic_count = sum(
            count
            for cell, count in counts.items()
            if not is_physical(cell)
        )

        logic_area = sum(
            areas[cell] * count
            for cell, count in counts.items()
            if not is_physical(cell)
        )

        cts = [
            r for r in clock_rows
            if r["case"] == case
            and r["architecture"] == arch
        ]

        assert len(cts) == 17

        for r in cts:

            assert components[r["driver"]] == r["cell"]

        clock_area = sum(
            areas[r["cell"]]
            for r in cts
        )

        with (
            run / "reports/metrics.csv"
        ).open() as f:

            m = next(csv.DictReader(f))

        assert logic_count == int(m["NonPhysCells"])

        assert len(components) == int(m["TotalCells"])

        row = {
            "case": case,
            "architecture": arch,
            "total_cells": len(components),
            "nonphysical_cells": logic_count,
            "all_cell_area_um2": f"{all_area:.4f}",
            "nonphysical_area_um2": f"{logic_area:.4f}",
            "cts_buffers": len(cts),
            "cts_buffer_area_um2": f"{clock_area:.4f}",
            "core_area_um2": f"{float(m['CoreArea_um^2']):.4f}",
            "magic_drc": m["Magic_violations"],
            "lvs_errors": m["lvs_total_errors"],
            "routing_violations": m["tritonRoute_violations"]
        }

        rows.append(row)

        print(
            f"{case} FIFO {arch} | "
            f"nonphysical_cells={logic_count} | "
            f"logic_area={logic_area:.4f} um2 | "
            f"cts_area={clock_area:.4f} um2"
        )

with open(
    "evidence/b03_area_summary.csv",
    "w",
    newline=""
) as f:

    writer = csv.DictWriter(
        f,
        fieldnames=list(rows[0])
    )

    writer.writeheader()
    writer.writerows(rows)

assert len(rows) == 6

print("B03_AREA_VALIDATION_PASS")
