from pathlib import Path
from collections import Counter
from decimal import Decimal
import csv
import json
import re

ROOT = Path("results/gvhd_b02")

rows = []

for depth in [8, 16, 32]:

    n = depth.bit_length() - 1

    assert depth == 2 ** n

    for arch in ["A", "B"]:

        folder = ROOT / f"{arch}_D{depth}"

        config = json.loads(
            (folder / "config.json").read_text()
        )

        assert config["SYNTH_PARAMETERS"] == \
            f"DATA_WIDTH=8 DEPTH={depth}"

        assert config["CLOCK_PERIOD"] == 20.0

        assert config["SYNTH_STRATEGY"] == "AREA 0"

        source_log = (
            folder / "logs/1-synthesis.log"
        ).read_text()

        assert re.search(
            rf"Parameter \\DEPTH = {depth}\b",
            source_log
        )

        assert re.search(
            r"Parameter \\DATA_WIDTH = 8\b",
            source_log
        )

        text = (
            folder / "reports/1-synthesis.AREA_0.stat.rpt"
        ).read_text()

        cells = int(re.search(
            r"Number of cells:\s*(\d+)",
            text
        ).group(1))

        area = Decimal(re.search(
            r"Chip area for module .*?:\s*([0-9.]+)",
            text
        ).group(1))

        distribution = Counter({
            name: int(count)
            for name, count in re.findall(
                r"^\s+(sky130_fd_sc_hd__\w+)\s+(\d+)\s*$",
                text,
                re.MULTILINE
            )
        })

        netlist = (
            folder / "mapped.v"
        ).read_text()

        netlist_distribution = Counter(
            re.findall(
                r"^\s+(sky130_fd_sc_hd__\w+)\s+\S+\s*\(",
                netlist,
                re.MULTILINE
            )
        )

        assert distribution == netlist_distribution, (
            arch, depth, "Netlist/stat mismatch"
        )

        assert sum(distribution.values()) == cells

        ff = sum(
            count
            for name, count in distribution.items()
            if name.startswith((
                "sky130_fd_sc_hd__df",
                "sky130_fd_sc_hd__sdf",
                "sky130_fd_sc_hd__edf"
            ))
        )

        management = (
            3*n + 1 if arch == "A"
            else 2*n + 2
        )

        predicted_ff = 8*depth + 8 + 2 + management

        assert ff == predicted_ff, (
            arch, depth, ff, predicted_ff
        )

        rows.append({
            "depth": depth,
            "architecture": arch,
            "memory_bits": 8*depth,
            "management_bits": management,
            "predicted_flip_flops": predicted_ff,
            "measured_flip_flops": ff,
            "total_cells": cells,
            "mapped_area_um2": str(area)
        })

        print(
            f"D={depth:2} | FIFO {arch} | "
            f"FF={ff:3} | Cells={cells:4} | "
            f"Area={area} um2"
        )

with (ROOT / "b02_synthesis.csv").open(
    "w", newline=""
) as f:

    writer = csv.DictWriter(
        f, fieldnames=list(rows[0])
    )

    writer.writeheader()
    writer.writerows(rows)

comparison = []

for depth in [8, 16, 32]:

    a, b = [
        r for r in rows
        if r["depth"] == depth
    ]

    area_a = Decimal(a["mapped_area_um2"])

    area_b = Decimal(b["mapped_area_um2"])

    delta = area_a - area_b

    area_reduction = 100 * delta / area_a

    comparison.append({
        "depth": depth,
        "ff_A": a["measured_flip_flops"],
        "ff_B": b["measured_flip_flops"],
        "ff_reduction": (
            a["measured_flip_flops"]
            - b["measured_flip_flops"]
        ),
        "cells_A": a["total_cells"],
        "cells_B": b["total_cells"],
        "area_A_um2": str(area_a),
        "area_B_um2": str(area_b),
        "area_reduction_um2": str(delta),
        "area_reduction_percent": f"{area_reduction:.8f}"
    })

with (ROOT / "b02_comparison.csv").open(
    "w", newline=""
) as f:

    writer = csv.DictWriter(
        f,
        fieldnames=list(comparison[0])
    )

    writer.writeheader()
    writer.writerows(comparison)

print()
print("TOTAL_SYNTHESIS_RUNS = 6")
print("NETLIST_STAT_MATCH = 6/6")
print("FLIP_FLOP_FORMULA_MATCH = 6/6")
print("B02_SYNTHESIS_VALIDATION_PASS")

