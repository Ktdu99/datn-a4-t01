from pathlib import Path
import re
import csv
import shutil

rows = []

corners = {
    "min": "26-mca",
    "max": "28-mca",
    "nom": "30-mca",
}

for case in ("C25", "C10", "C5"):

    for arch in ("A", "B"):

        run = Path(
            f"openlane/b03_{case}_{arch}/"
            f"runs/B03_{case}_{arch}"
        )

        out = Path(
            f"evidence/{case}/{arch}/signoff"
        )

        out.mkdir(
            parents=True,
            exist_ok=True
        )

        for rc, folder in corners.items():

            source = (
                run / "reports/signoff" / folder
            )

            prefix = f"rcx_{rc}_sta"

            for suffix in (
                "summary",
                "checks",
                "skew",
                "max",
                "min"
            ):

                p = source / f"{prefix}.{suffix}.rpt"

                assert p.is_file(), p

                shutil.copy2(p, out / p.name)

            summary = (
                source / f"{prefix}.summary.rpt"
            ).read_text()

            checks = (
                source / f"{prefix}.checks.rpt"
            ).read_text()

            slack = re.findall(
                r"worst slack\s+(-?[\d.]+)",
                summary
            )

            assert len(slack) == 2

            setup, hold = map(float, slack)

            counts = {}

            for kind in (
                "slew",
                "cap",
                "fanout"
            ):

                match = re.search(
                    rf"max {kind} violation count\s+(\d+)",
                    checks
                )

                assert match

                counts[kind] = int(match.group(1))

            rows.append({
                "case": case,
                "architecture": arch,
                "rc": rc,
                "setup_worst_ns": setup,
                "hold_worst_ns": hold,
                **counts
            })

            print(
                f"{case} FIFO {arch} RC={rc} | "
                f"setup={setup:.2f} ns | "
                f"hold={hold:.2f} ns | "
                f"slew={counts['slew']} | "
                f"cap={counts['cap']} | "
                f"fanout={counts['fanout']}"
            )

with open(
    "evidence/b03_signoff_summary.csv",
    "w",
    newline=""
) as f:

    writer = csv.DictWriter(
        f,
        fieldnames=list(rows[0])
    )

    writer.writeheader()
    writer.writerows(rows)

assert len(rows) == 18

passed = sum(
    r["setup_worst_ns"] >= 0
    and r["hold_worst_ns"] >= 0
    for r in rows
)

print(f"SETUP_HOLD_PASS={passed}/18")

assert passed == 18

print("B03_SIGNOFF_TIMING_PASS")
