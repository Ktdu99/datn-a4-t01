from pathlib import Path
import subprocess
import re
import csv

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/gvhd_b01/seed_fix"

SEEDS = [1, 2, 3, 4, 5, 20260924]

ARCHS = {
    "A": "sync_fifo_count",
    "B": "sync_fifo_pointer"
}

rows = []

def normalize(log):

    log = re.sub(
        r"(\[TEST T14\] Random regression: "
        r"cycles=\d+ seed=)-?\d+",
        r"\g<1>SEED",
        log
    )

    log = re.sub(
        r"(^Random seed\s*:\s*)-?\d+",
        r"\g<1>SEED",
        log,
        flags=re.MULTILINE
    )

    log = re.sub(
        r"^.*?\.sv:\d+:\s*(\$finish called at .*)$",
        r"\1",
        log,
        flags=re.MULTILINE
    )

    return log


def metric(log, name):

    match = re.search(
        rf"^{re.escape(name)}\s*:\s*(-?\d+)\s*$",
        log,
        re.MULTILINE
    )

    assert match, f"Missing metric: {name}"

    return int(match.group(1))


for arch, top in ARCHS.items():

    compiled = {}

    for version, tb_folder in [
        ("before", "tb"),
        ("after", "seed_src")
    ]:

        folder = OUT / arch / version

        folder.mkdir(parents=True, exist_ok=True)

        exe = folder / "simulation.vvp"

        cmd = [
            "iverilog",
            "-g2012",
            "-s", f"tb_{top}",
            f"-Ptb_{top}.RANDOM_CYCLES=10000",
            "-o", str(exe),
            str(ROOT / f"rtl/{top}.v"),
            str(ROOT / tb_folder / f"tb_{top}.sv")
        ]

        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=120
        )

        (folder / "compile.log").write_text(
            result.stdout + result.stderr
        )

        assert result.returncode == 0

        compiled[version] = exe

    for seed in SEEDS:

        logs = {}

        for version, exe in compiled.items():

            run_dir = OUT / arch / version / f"seed_{seed}"

            (run_dir / "sim/waveforms").mkdir(
                parents=True, exist_ok=True
            )

            result = subprocess.run(
                ["vvp", str(exe), f"+SEED={seed}"],
                cwd=run_dir,
                capture_output=True,
                text=True,
                timeout=180
            )

            log = result.stdout + result.stderr

            (run_dir / "simulation.log").write_text(log)

            assert result.returncode == 0
            assert "ALL TESTS PASSED" in log
            assert metric(log, "Errors") == 0

            logs[version] = log

        before = logs["before"]
        after = logs["after"]

        old_seed = metric(before, "Random seed")
        new_seed = metric(after, "Random seed")

        assert new_seed == seed

        t14 = re.search(
            r"\[TEST T14\].*seed=(-?\d+)",
            after
        )

        assert t14 and int(t14.group(1)) == seed

        assert normalize(before) == normalize(after), (
            arch, seed, "Simulation log changed"
        )

        row = {
            "architecture": arch,
            "input_seed": seed,
            "displayed_seed_before": old_seed,
            "displayed_seed_after": new_seed,
            "cycles": metric(after, "Cycles"),
            "checks": metric(after, "Checks"),
            "errors": metric(after, "Errors"),
            "comparison": "MATCH"
        }

        rows.append(row)

        print(
            f"FIFO {arch} | seed={seed} | "
            f"before={old_seed} | "
            f"after={new_seed} | "
            f"MATCH | Errors=0",
            flush=True
        )

    for exe in compiled.values():
        exe.unlink(missing_ok=True)

assert len(rows) == 12

with (OUT / "seed_validation.csv").open(
    "w", newline=""
) as f:

    writer = csv.DictWriter(
        f,
        fieldnames=list(rows[0])
    )

    writer.writeheader()
    writer.writerows(rows)

print()
print("TOTAL_SIMULATION_RUNS = 24")
print("MATCHED_PAIRS = 12/12")
print("CORRECTED_SEEDS = 12/12")
print("B01_SEED_CORRECTION_PASS")
print("B01_REGRESSION_UNCHANGED_PASS")
