from pathlib import Path
import csv
import re
import subprocess

paths = {
    "A": Path(
        "results/physical_a/PHYS_A_50MHZ/"
        "final/sdc/sync_fifo_count.sdc"
    ),
    "B": Path(
        "results/physical_b/PHYS_B_50MHZ/"
        "final/sdc/sync_fifo_pointer.sdc"
    ),
}

original = {
    a: p.read_text()
    for a, p in paths.items()
}

Path("original_sdc").mkdir(exist_ok=True)

for a in paths:
    Path(f"original_sdc/{a}.sdc").write_text(original[a])

csv_path = Path("sweep_results.csv")

with csv_path.open("w") as f:
    csv.writer(f).writerow([
        "trial",
        "architecture",
        "clock_period_ns",
        "io_delay_ns",
        "frequency_mhz",
        "setup_wns_ns",
        "hold_wns_ns"
    ])


def run_pair(label, periods):

    evidence = Path("trial_logs") / label
    evidence.mkdir(parents=True, exist_ok=True)

    for a, period in periods.items():

        io_delay = period * 0.2

        s, count = re.subn(
            r"(^create_clock\s+-name\s+clk\s+"
            r"-period\s+)[0-9.]+",
            lambda m: m[1] + f"{period:.6f}",
            original[a],
            flags=re.M
        )

        if count != 1:
            raise RuntimeError("Clock replacement failed")

        s, count = re.subn(
            r"(^(?:set_input_delay|set_output_delay)"
            r"\s+)[0-9.]+",
            lambda m: m[1] + f"{io_delay:.6f}",
            s,
            flags=re.M
        )

        if count != 23:
            raise RuntimeError(
                f"Unexpected I/O constraint count: {count}"
            )

        paths[a].write_text(s)

        (evidence / f"{a}.sdc").write_text(s)

    result = subprocess.run(
        ["bash", "scripts/run_postroute_sta.sh"],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True
    )

    (evidence / "driver.log").write_text(result.stdout)

    if result.returncode != 0:
        raise RuntimeError(
            f"STA failed: {evidence}/driver.log"
        )

    output = re.findall(
        r"^OUTPUT=(.+)$",
        result.stdout,
        re.M
    )

    if not output:
        raise RuntimeError("Missing STA output directory")

    out = Path(output[-1].strip())

    metrics = {}

    for a, period in periods.items():

        raw = (out / f"{a}_sta.log").read_text()

        (evidence / f"{a}_sta.log").write_text(raw)

        if "POSTROUTE STA COMPLETE" not in raw:
            raise RuntimeError("Incomplete STA log")

        setup = float(re.search(
            r"SETUP_WNS_NS=([^\s]+)", raw
        )[1])

        hold = float(re.search(
            r"HOLD_WNS_NS=([^\s]+)", raw
        )[1])

        metrics[a] = (setup, hold)

        with csv_path.open("a") as f:
            csv.writer(f).writerow([
                label,
                a,
                period,
                period * 0.2,
                1000 / period,
                setup,
                hold
            ])

        print(
            f"{label} | FIFO {a} | "
            f"T={period:.6f} ns | "
            f"F={1000/period:.4f} MHz | "
            f"SETUP={setup:.9f} | "
            f"HOLD={hold:.9f}",
            flush=True
        )

    return metrics


try:

    low = {"A": 3.0, "B": 3.0}
    high = {"A": 4.0, "B": 4.0}

    lower = run_pair("00_lower", low)
    upper = run_pair("01_upper", high)

    for a in paths:

        if lower[a][0] >= 0 or upper[a][0] < 0:
            raise RuntimeError(
                f"FIFO {a}: invalid search interval"
            )

    for i in range(12):

        mid = {
            a: round((low[a] + high[a]) / 2, 6)
            for a in paths
        }

        result = run_pair(f"search_{i+1:02d}", mid)

        for a in paths:

            if result[a][0] >= 0:
                high[a] = mid[a]
            else:
                low[a] = mid[a]

    fail = run_pair("final_lower", low)
    passed = run_pair("final_upper", high)

    summary = []

    print("\n===== FINAL A05 RESULTS =====")

    for a in paths:

        setup, hold = passed[a]

        line = (
            f"FIFO {a}: "
            f"FAIL_T={low[a]:.6f} ns; "
            f"PASS_T={high[a]:.6f} ns; "
            f"SETUP_LIMITED_FMAX={1000/high[a]:.4f} MHz; "
            f"SETUP_WNS={setup:.9f} ns; "
            f"HOLD_WNS={hold:.9f} ns"
        )

        print(line)
        summary.append(line)

        if setup >= 0 and hold >= 0:
            status = f"FIFO {a}: SETUP_AND_HOLD_PASS"
        else:
            status = f"FIFO {a}: TIMING_REVIEW_REQUIRED"

        print(status)
        summary.append(status)

    Path("sweep_summary.txt").write_text(
        "\n".join(summary) + "\n"
    )

    print("A05_SWEEP_COMPLETE")

finally:

    for a, p in paths.items():
        p.write_text(original[a])

    print("ORIGINAL_SDC_RESTORED")

