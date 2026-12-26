from pathlib import Path
from decimal import Decimal
import csv
import re

ROOT = Path("results/gvhd_b02")

rows = []

for depth in [8, 16, 32]:

    metrics = {}

    for arch in ["A", "B"]:

        text = (
            ROOT / f"{arch}_D{depth}"
            / "reports/1-synthesis.AREA_0.stat.rpt"
        ).read_text()

        cells = int(re.search(
            r"Number of cells:\s*(\d+)",
            text
        ).group(1))

        ff = int(re.search(
            r"sky130_fd_sc_hd__dfxtp_2\s+(\d+)",
            text
        ).group(1))

        area = Decimal(re.search(
            r"Chip area for module .*?:\s*([0-9.]+)",
            text
        ).group(1))

        metrics[arch] = {
            "cells": cells,
            "ff": ff,
            "other": cells - ff,
            "area": area
        }

    a = metrics["A"]
    b = metrics["B"]

    rows.append({
        "depth": depth,
        "cells_A": a["cells"],
        "cells_B": b["cells"],
        "ff_A": a["ff"],
        "ff_B": b["ff"],
        "other_cells_A": a["other"],
        "other_cells_B": b["other"],
        "ff_reduction": a["ff"] - b["ff"],
        "other_cells_reduction": a["other"] - b["other"],
        "cell_reduction_percent":
            f'{100*(a["cells"]-b["cells"])/a["cells"]:.8f}',
        "area_reduction_percent":
            f'{100*(a["area"]-b["area"])/a["area"]:.8f}'
    })

    print(
        f'D={depth} | '
        f'FF reduction={a["ff"]-b["ff"]} | '
        f'Other cell reduction={a["other"]-b["other"]}'
    )

with (ROOT / "b02_cell_group_comparison.csv").open(
    "w", newline=""
) as f:

    writer = csv.DictWriter(
        f, fieldnames=list(rows[0])
    )

    writer.writeheader()
    writer.writerows(rows)

for arch in ["A", "B"]:

    reference = (
        ROOT / "reference" / f"{arch}_D16.stat.rpt"
    ).read_text()

    actual = (
        ROOT / f"{arch}_D16"
        / "reports/1-synthesis.AREA_0.stat.rpt"
    ).read_text()

    def distribution(text):

        return dict(re.findall(
            r"^\s+(sky130_fd_sc_hd__\w+)\s+(\d+)\s*$",
            text,
            re.MULTILINE
        ))

    assert distribution(reference) == distribution(actual)

    print(f"FIFO {arch}: D16 CELL DISTRIBUTION MATCH")

print("B02_CELL_GROUP_ANALYSIS_PASS")
