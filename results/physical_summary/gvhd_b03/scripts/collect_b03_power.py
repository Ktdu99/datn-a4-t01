from pathlib import Path
from decimal import Decimal
import csv
import json
import gzip
import re

rows = []

detail = list(csv.DictReader(
    open("evidence/b03_clock_tree_detail.csv")
))

for case in ("C25", "C10", "C5"):

    out = Path(f"evidence/{case}/power")

    metadata = json.loads(
        (out / "activity_metadata.json").read_text()
    )

    for arch in ("A", "B"):

        item = next(
            x for x in metadata["files"]
            if x["architecture"] == arch
        )

        assert item["duration_ticks"] == 200000000

        with gzip.open(
            out / f"{arch}_activity_zero.vcd.gz",
            "rt"
        ) as f:

            header = f.read(4096)

        assert re.search(
            r"\$timescale\s+1\s*ps\s+\$end",
            header
        )

        text = (
            out / f"{arch}_power.txt"
        ).read_text()

        match = re.search(
            r"(?m)^Total\s+(\S+)\s+(\S+)\s+"
            r"(\S+)\s+(\S+)",
            text
        )

        assert match

        total = Decimal(match.group(4))

        section = text.split(
            "=== B03 CTS POWER BEGIN ==="
        )[1].split(
            "=== B03 CTS POWER END ==="
        )[0]

        expected = {
            r["driver"]
            for r in detail
            if r["case"] == case
            and r["architecture"] == arch
        }

        found = {}

        for line in section.splitlines():

            parts = line.split()

            if len(parts) != 5:
                continue

            if parts[-1] not in expected:
                continue

            found[parts[-1]] = Decimal(parts[3])

        assert set(found) == expected

        assert len(found) == 17

        clock_power = sum(found.values())

        assert clock_power <= total

        row = {
            "case": case,
            "architecture": arch,
            "duration_us": 200,
            "writes": 10000,
            "reads": 10000,
            "cts_buffers": len(found),
            "cts_power_uW": f"{clock_power * 1000000:.6f}",
            "total_power_mW": f"{total * 1000:.7f}",
        }

        rows.append(row)

        print(
            f"{case} FIFO {arch} | "
            f"CTS power={clock_power * 1000000:.6f} uW | "
            f"Total power={total * 1000:.7f} mW"
        )

with open(
    "evidence/b03_power_summary.csv",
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

print("B03_POWER_VALIDATION_PASS")
