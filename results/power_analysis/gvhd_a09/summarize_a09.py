from pathlib import Path
from decimal import Decimal
import csv
import json
import re
import hashlib

expected = {
    "streaming": 10000,
    "fill_drain": 5000,
    "idle": 0
}

rows = []
comparison = []
totals = {}

def output_path(log):
    text = Path(log).read_text()

    paths = re.findall(
        r"^OUTPUT: (.+)$",
        text,
        re.M
    )

    assert paths, log

    p = Path(paths[-1].strip())

    assert p.is_dir(), p

    return p

def sha256(p):
    return hashlib.sha256(
        p.read_bytes()
    ).hexdigest()

for mode, transactions in expected.items():

    sim = output_path(
        f"a09_{mode}_simulation.log"
    )

    power = output_path(
        f"a09_{mode}_power.log"
    )

    metadata = json.loads(
        (power / "activity_metadata.json").read_text()
    )

    assert metadata["workload"] == mode

    durations = {
        f["architecture"]: f["duration_ticks"]
        for f in metadata["files"]
    }

    assert durations == {
        "A": 200000000,
        "B": 200000000
    }

    for f in metadata["files"]:

        assert sha256(
            Path(f["source"])
        ) == f["source_sha256"]

        normalized = power / f["normalized_file"]

        assert normalized.is_file()

        if "normalized_sha256" in f:
            assert sha256(normalized) == f["normalized_sha256"]

    suffix = (
        "streaming"
        if mode == "streaming"
        else "activity"
    )

    for arch in ["A", "B"]:

        simlog = (
            sim / f"{arch}_{suffix}.txt"
        ).read_text()

        assert "POWER_WORKLOAD_PASS" in simlog
        assert f"WORKLOAD={mode}\n" in simlog
        assert "MEASURED_CYCLES=10000\n" in simlog
        assert f"WRITES={transactions}\n" in simlog
        assert f"READS={transactions}\n" in simlog
        assert "ERRORS=0\n" in simlog

        if mode == "fill_drain":
            assert "MIN_OCCUPANCY=0\n" in simlog
            assert "MAX_OCCUPANCY=16\n" in simlog

        if mode == "idle":
            assert "MIN_OCCUPANCY=8\n" in simlog
            assert "MAX_OCCUPANCY=8\n" in simlog

        report = (
            power / f"{arch}_power.txt"
        ).read_text()

        assert "POWER_REPORT_COMPLETED" in report

        assert (
            "Found 0 unannotated drivers."
            in report
        )

        assert (
            "Found 0 partially unannotated drivers."
            in report
        )

        annotated = re.search(
            r"Annotated (\d+) pin activities",
            report
        )

        assert annotated

        lines = [
            line for line in report.splitlines()
            if re.match(r"^\s*Total\s+", line)
        ]

        assert len(lines) == 1

        internal, switching, leakage, total = map(
            Decimal,
            lines[0].split()[1:5]
        )

        assert total > 0

        total_mw = total * 1000

        totals[mode, arch] = total_mw

        energy_nj = (
            total * Decimal("0.0002")
            * Decimal("1000000000")
        )

        energy_per_word = ""

        if transactions > 0:

            energy_per_word = format(
                total * Decimal("0.0002")
                * Decimal("1000000000000")
                / transactions,
                ".4f"
            )

        rows.append([
            mode,
            arch,
            10000,
            transactions,
            transactions,
            200,
            annotated[1],
            str(internal * 1000),
            str(switching * 1000),
            str(leakage * 1000),
            str(total_mw),
            format(energy_nj, ".6f"),
            energy_per_word
        ])

with open(
    "a09_power_all_workloads.csv",
    "w",
    newline=""
) as f:

    w = csv.writer(f, lineterminator="\n")

    w.writerow([
        "Workload",
        "FIFO",
        "Cycles",
        "Writes",
        "Reads",
        "Duration_us",
        "Annotated_pins",
        "Internal_mW",
        "Switching_mW",
        "Leakage_mW",
        "Total_mW",
        "Energy_nJ",
        "Energy_per_read_pJ"
    ])

    w.writerows(rows)

for mode in expected:

    a = totals[mode, "A"]
    b = totals[mode, "B"]

    diff_uw = (a-b)*1000

    reduction = (a-b)/a*100

    comparison.append([
        mode,
        str(a),
        str(b),
        format(diff_uw, ".4f"),
        format(reduction, ".4f")
    ])

with open(
    "a09_power_comparison.csv",
    "w",
    newline=""
) as f:

    w = csv.writer(f, lineterminator="\n")

    w.writerow([
        "Workload",
        "FIFO_A_mW",
        "FIFO_B_mW",
        "Difference_uW",
        "Reduction_B_percent"
    ])

    w.writerows(comparison)

assert len(rows) == 6

assert totals["streaming", "A"] == Decimal("0.7157553")
assert totals["streaming", "B"] == Decimal("0.7122506")

print("===== POWER COMPARISON =====")

for row in comparison:
    print(",".join(row))

print("A09_STREAMING_REFERENCE_MATCH")
print("A09_ACTIVITY_HASH_VALIDATION_PASS")
print("A09_ALL_WORKLOADS_PASS")
