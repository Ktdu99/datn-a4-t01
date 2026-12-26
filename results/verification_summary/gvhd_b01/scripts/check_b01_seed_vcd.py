from pathlib import Path
import hashlib
import csv

ROOT = Path("results/gvhd_b01/seed_fix")

SIGNALS = {
    "clk", "rst_n",
    "wr_en", "wr_data",
    "rd_en", "rd_data",
    "full", "empty",
    "overflow", "underflow"
}

SEEDS = [1, 2, 3, 4, 5, 20260924]

TOPS = {
    "A": "sync_fifo_count",
    "B": "sync_fifo_pointer"
}


def trace_digest(path):

    scopes = []
    ids = {}
    seen = set()

    digest = hashlib.sha256()

    timestamp = 0
    group = []
    events = 0

    def flush():

        nonlocal events

        for name, value in sorted(group):

            digest.update(
                f"{timestamp},{name},{value}\n".encode()
            )

            events += 1

        group.clear()

    with path.open() as f:

        for raw in f:

            line = raw.strip()

            if line.startswith("$scope "):
                scopes.append(line.split()[2])

            elif line.startswith("$upscope"):
                scopes.pop()

            elif line.startswith("$var "):

                parts = line.split()

                code = parts[3]
                name = parts[4]

                if len(scopes) == 1 and name in SIGNALS:

                    ids.setdefault(code, []).append(name)

            elif line.startswith("$enddefinitions"):
                break

        assert {
            name
            for names in ids.values()
            for name in names
        } == SIGNALS, path

        for raw in f:

            line = raw.strip()

            if not line:
                continue

            if line.startswith("#"):

                flush()

                timestamp = int(line[1:])

                continue

            if line[0] in "01xXzZ":

                value = line[0].lower()
                code = line[1:]

            elif line[0] in "bB":

                parts = line.split()

                if len(parts) != 2:
                    continue

                value = parts[0][1:].lower()
                code = parts[1]

            else:
                continue

            for name in ids.get(code, []):

                seen.add(name)
                group.append((name, value))

        flush()

    assert seen == SIGNALS

    return digest.hexdigest(), events


rows = []

for arch, top in TOPS.items():

    for seed in SEEDS:

        before = (
            ROOT / arch / "before" / f"seed_{seed}"
            / "sim/waveforms" / f"{top}.vcd"
        )

        after = (
            ROOT / arch / "after" / f"seed_{seed}"
            / "sim/waveforms" / f"{top}.vcd"
        )

        h_before, n_before = trace_digest(before)
        h_after, n_after = trace_digest(after)

        assert h_before == h_after, (arch, seed)
        assert n_before == n_after

        rows.append({
            "architecture": arch,
            "seed": seed,
            "signals_compared": len(SIGNALS),
            "value_change_events": n_before,
            "before_sha256": h_before,
            "after_sha256": h_after,
            "status": "MATCH"
        })

        print(
            f"FIFO {arch} | seed={seed} | "
            f"signals=10 | events={n_before} | MATCH"
        )

with (ROOT / "seed_vcd_comparison.csv").open(
    "w", newline=""
) as f:

    writer = csv.DictWriter(
        f, fieldnames=list(rows[0])
    )

    writer.writeheader()
    writer.writerows(rows)

assert len(rows) == 12

print("VCD_MATCHED_PAIRS = 12/12")
print("B01_SEED_WAVEFORM_EQUIVALENCE_PASS")
