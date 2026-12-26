#!/usr/bin/env python3

from pathlib import Path
import csv
import re
import subprocess
import hashlib

ROOT = Path(__file__).resolve().parents[1]

OUT = ROOT / "results/gvhd_b01/mutation"

RTL = {
    "A": ROOT / "rtl/sync_fifo_count.v",
    "B": ROOT / "rtl/sync_fifo_pointer.v",
}

TB = ROOT / "tb/tb_fifo_equivalence.sv"

SEEDS = [1, 20260924]

ORIGINAL = {
    arch: path.read_text()
    for arch, path in RTL.items()
}

HASHES = {
    arch: hashlib.sha256(path.read_bytes()).hexdigest()
    for arch, path in RTL.items()
}

MUTATIONS = [
    (
        "M01", "A", "Early full",
        "assign full  = (data_count == DEPTH_COUNT);",
        "assign full  = (data_count == DEPTH_COUNT - 1'b1);"
    ),
    (
        "M02", "A", "Write when full",
        "assign write_accept = wr_en && !full;",
        "assign write_accept = wr_en;"
    ),
    (
        "M03", "A", "Read when empty",
        "assign read_accept  = rd_en && !empty;",
        "assign read_accept  = rd_en;"
    ),
    (
        "M04", "A", "Disable overflow",
        "overflow  <= wr_en && full;",
        "overflow  <= 1'b0;"
    ),
    (
        "M05", "A", "Incorrect simultaneous count",
        "default: data_count <= data_count;",
        """2'b11: data_count <= data_count - 1'b1;
                default: data_count <= data_count;"""
    ),
    (
        "M06", "A", "Corrupt read data",
        "rd_data <= memory[read_pointer];",
        "rd_data <= ~memory[read_pointer];"
    ),
    (
        "M07", "B", "Ignore wrap bit in full",
        "assign full = same_address && different_phase;",
        "assign full = same_address;"
    ),
    (
        "M08", "B", "Ignore wrap bit in empty",
        "assign empty = (write_pointer == read_pointer);",
        """assign empty =
        (write_pointer[PTR_WIDTH-1:0] ==
         read_pointer[PTR_WIDTH-1:0]);"""
    ),
    (
        "M09", "B", "Incorrect write pointer increment",
        "write_pointer + POINTER_ONE;",
        "write_pointer + (POINTER_ONE << 1);"
    ),
    (
        "M10", "B", "Read when empty",
        "assign read_accept  = rd_en && !empty;",
        "assign read_accept  = rd_en;"
    ),
    (
        "M11", "B", "Disable underflow",
        "underflow <= rd_en && empty;",
        "underflow <= 1'b0;"
    ),
    (
        "M12", "B", "Incorrect reset data",
        "rd_data   <= {DATA_WIDTH{1'b0}};",
        "rd_data   <= {DATA_WIDTH{1'b1}};"
    ),
]

OUT.mkdir(parents=True, exist_ok=True)

records = []

def run_case(mid, arch, description, old=None, new=None):

    folder = OUT / mid
    folder.mkdir(parents=True, exist_ok=True)

    sources = ORIGINAL.copy()

    if mid != "BASELINE":
        assert sources[arch].count(old) == 1, \
            f"{mid}: mutation target mismatch"

        sources[arch] = sources[arch].replace(old, new, 1)

    for key, source in sources.items():
        (folder / RTL[key].name).write_text(source)

    exe = folder / "simulation.vvp"

    cmd = [
        "iverilog",
        "-g2012",
        "-s", "tb_fifo_equivalence",
        "-Ptb_fifo_equivalence.DATA_WIDTH=8",
        "-Ptb_fifo_equivalence.DEPTH=16",
        "-Ptb_fifo_equivalence.RANDOM_CYCLES=2000",
        "-o", str(exe),
        str(folder / RTL["A"].name),
        str(folder / RTL["B"].name),
        str(TB)
    ]

    compile_result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        timeout=120,
        cwd=folder
    )

    (folder / "compile.log").write_text(
        compile_result.stdout + compile_result.stderr
    )

    if compile_result.returncode != 0:
        raise RuntimeError(f"{mid}: COMPILE_ERROR")

    for seed in SEEDS:

        run_dir = folder / f"seed_{seed}"
        run_dir.mkdir(exist_ok=True)

        result = subprocess.run(
            ["vvp", str(exe), f"+SEED={seed}"],
            capture_output=True,
            text=True,
            timeout=180,
            cwd=run_dir
        )

        log = result.stdout + result.stderr

        (run_dir / "simulation.log").write_text(log)

        def metric(name):
            match = re.search(
                rf"^{name}=(\d+)$",
                log,
                re.MULTILINE
            )
            return int(match.group(1)) if match else None

        errors = metric("T17_ERRORS")
        cycles = metric("T17_CYCLES")
        checks = metric("T17_CHECKS")
        actual_seed = metric("T17_SEED")

        assert actual_seed == seed, f"{mid}: seed mismatch"
        assert errors is not None, f"{mid}: missing error count"

        first_failure = next(
            (
                line for line in log.splitlines()
                if line.startswith("[FAIL]")
            ),
            ""
        )

        if (
            result.returncode == 0
            and errors == 0
            and "T17_EQUIVALENCE_PASS" in log
        ):
            status = (
                "PASS" if mid == "BASELINE"
                else "SURVIVED"
            )

        elif (
            result.returncode != 0
            and errors > 0
            and "T17_EQUIVALENCE_FAIL" in log
            and first_failure
        ):
            status = (
                "BASELINE_FAIL" if mid == "BASELINE"
                else "DETECTED"
            )

        else:
            status = "INVALID"

        records.append({
            "mutation": mid,
            "architecture": arch,
            "description": description,
            "seed": seed,
            "cycles": cycles,
            "checks": checks,
            "errors": errors,
            "status": status,
            "first_failure": first_failure
        })

        print(
            f"{mid:8} {arch:3} "
            f"seed={seed:<10} "
            f"errors={errors:<6} "
            f"{status}",
            flush=True
        )

        if mid == "BASELINE" and status != "PASS":
            raise RuntimeError("Baseline failed")

        if status == "INVALID":
            raise RuntimeError(f"{mid}: invalid simulation")

    exe.unlink(missing_ok=True)


run_case("BASELINE", "AB", "Original RTL")

for mutation in MUTATIONS:
    run_case(*mutation)

csv_path = OUT / "mutation_runs.csv"

with csv_path.open("w", newline="") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=list(records[0].keys())
    )
    writer.writeheader()
    writer.writerows(records)

summary = []

for mid, arch, desc, _, _ in MUTATIONS:

    rows = [
        r for r in records
        if r["mutation"] == mid
    ]

    detected = sum(
        r["status"] == "DETECTED" for r in rows
    )

    summary.append({
        "mutation": mid,
        "architecture": arch,
        "description": desc,
        "detected_runs": detected,
        "total_runs": len(rows),
        "status": (
            "DETECTED" if detected > 0
            else "SURVIVED"
        )
    })

with (OUT / "mutation_summary.csv").open(
    "w", newline=""
) as f:

    writer = csv.DictWriter(
        f,
        fieldnames=list(summary[0].keys())
    )

    writer.writeheader()
    writer.writerows(summary)

for arch, path in RTL.items():
    assert hashlib.sha256(
        path.read_bytes()
    ).hexdigest() == HASHES[arch]

detected_mutations = sum(
    row["status"] == "DETECTED"
    for row in summary
)

detected_runs = sum(
    row["status"] == "DETECTED"
    for row in records
)

print()
print("===== B01 MUTATION SUMMARY =====")
print("BASELINE_RUNS = 2")
print("TOTAL_MUTATIONS = 12")
print("TOTAL_MUTATION_RUNS = 24")
print(f"DETECTED_MUTATIONS = {detected_mutations}/12")
print(f"DETECTED_RUNS = {detected_runs}/24")
print(f"MUTATION_SCORE = {100*detected_mutations/12:.2f}%")
print("ORIGINAL_RTL_UNCHANGED_PASS")

if detected_mutations == 12:
    print("B01_ALL_MUTATIONS_DETECTED_PASS")
else:
    print("B01_MUTATION_COVERAGE_INCOMPLETE")

