from pathlib import Path
import csv
import re
import shutil
import subprocess
import tempfile

root = Path(__file__).resolve().parent

expected = [
    ("da04036", 463),
    ("da04036", 351),
    ("da04036", 292),
    ("7c6c9fd", 327),
]

metrics = {
    "cells", "area", "fmax", "power",
    "setup_wns", "hold_wns",
    "setup_tns", "hold_tns",
    "drc", "lvs", "fanout",
}

def extract_metrics(data):
    arch = None
    rows = []

    for line in data.splitlines():
        match = re.fullmatch(
            r"ARCHITECTURE ([AB])",
            line.strip()
        )

        if match:
            arch = match.group(1)
            continue

        match = re.fullmatch(
            r"(\S+)\s+Reference=(\S+)\s+"
            r"Actual=(\S+)\s+(MATCH|DIFFERENT)",
            line.strip()
        )

        if match:
            assert arch in {"A", "B"}
            rows.append((arch, *match.groups()))

    assert len(rows) == 22

    assert {
        (row[0], row[1]) for row in rows
    } == {
        (arch, metric)
        for arch in ("A", "B")
        for metric in metrics
    }

    assert all(row[-1] == "MATCH" for row in rows)

    return rows

all_runs = []
all_metrics = []
common_environment = None

for i, (commit, seconds) in enumerate(expected, 1):

    run = root / "runs" / f"run_{i}"

    evidence = run / "reproduction_summary"

    full_log = (
        run / "logs/full_reproduction.log"
    ).read_text()

    original_validation = (
        evidence / "reproduction_validation.log"
    ).read_text()

    env = dict(
        line.split("=", 1)
        for line in (
            evidence /
            "environment/reproduction_environment.txt"
        ).read_text().splitlines()
        if "=" in line
    )

    assert env["REPOSITORY_COMMIT"].startswith(commit)

    assert re.search(
        rf"^Repository commit:\s*{commit}[0-9a-f]*$",
        full_log, re.M
    )

    assert re.search(
        rf"^Elapsed seconds\s*:\s*{seconds}$",
        full_log, re.M
    )

    assert "FULL_RTL_TO_GDSII_REPRODUCTION_PASS" in full_log

    environment = {
        k: v for k, v in env.items()
        if k != "REPOSITORY_COMMIT"
    }

    if common_environment is None:
        common_environment = environment
    else:
        assert common_environment == environment

    original_rows = extract_metrics(original_validation)

    with tempfile.TemporaryDirectory() as tmp:

        copied = Path(tmp) / "reproduction_summary"

        shutil.copytree(evidence, copied)

        result = subprocess.run(
            [
                "python3",
                str(run / "check_reproduced_results.py"),
                str(copied)
            ],
            capture_output=True,
            text=True,
            check=True
        )

        output = result.stdout

        (run / "a11_revalidation.log").write_text(output)

        assert "FUNCTIONAL_EVIDENCE_PASS" in output

        assert "REPRODUCTION_VALIDATION_PASS" in output

        assert extract_metrics(output) == original_rows

    for row in original_rows:
        all_metrics.append((i, *row))

    all_runs.append([
        i,
        env["REPOSITORY_COMMIT"],
        seconds,
        22,
        0,
        "PASS"
    ])

    print(
        f"RUN {i}: commit={commit}, "
        f"elapsed={seconds}s, MATCH=22/22, PASS"
    )

with (root / "a11_runs.csv").open("w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow([
        "run", "commit", "elapsed_seconds",
        "matched_metrics", "different_metrics",
        "status"
    ])

    writer.writerows(all_runs)

with (root / "a11_metric_checks.csv").open("w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow([
        "run", "architecture", "metric",
        "reference", "actual", "status"
    ])

    writer.writerows(all_metrics)

assert len(all_metrics) == 88

print("A11_SAME_EDA_ENVIRONMENT_PASS")
print("A11_TOTAL_MATCH=88/88")
print("A11_VALIDATION_PASS")
