from pathlib import Path
import json
import csv

configs = [
    ("C0", 20.0, 0.45),
    ("C1", 20.0, 0.40),
    ("C2", 20.0, 0.50),
    ("C3", 5.0, 0.45),
    ("C4", 4.0, 0.45),
]

architectures = {
    "A": "sync_fifo_count_phys",
    "B": "sync_fifo_pointer_phys",
}

rows = []

for case, period, density in configs:

    for arch, design in architectures.items():

        source = Path(
            f"openlane/{design}/config.json"
        )

        original = json.loads(source.read_text())

        config = original.copy()

        config["CLOCK_PERIOD"] = period

        config["PL_TARGET_DENSITY"] = density

        changed = {
            k for k in config
            if config[k] != original[k]
        }

        assert changed <= {
            "CLOCK_PERIOD",
            "PL_TARGET_DENSITY"
        }

        target = Path(
            f"openlane/a07_{case}_{arch}"
        )

        target.mkdir(parents=True, exist_ok=True)

        (target / "config.json").write_text(
            json.dumps(config, indent=2) + "\n"
        )

        rows.append([
            case,
            arch,
            config["DESIGN_NAME"],
            period,
            density,
            config["SYNTH_STRATEGY"],
            str(target)
        ])

        print(
            f"{case} FIFO {arch}: "
            f"CLOCK_PERIOD={period}, "
            f"PL_TARGET_DENSITY={density}"
        )

with open("evidence/a07_matrix.csv", "w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow([
        "case",
        "FIFO",
        "top",
        "clock_period_ns",
        "placement_density",
        "synth_strategy",
        "design_dir"
    ])

    writer.writerows(rows)

assert len(rows) == 10

print("A07_MATRIX_PREPARATION_PASS")
