from pathlib import Path
import json
import csv

rows = []

matrix = Path("evidence/b03_matrix.csv")

with matrix.open() as f:

    old_rows = list(csv.DictReader(f))

for arch in ("A", "B"):

    source = Path(
        f"openlane/b03_C25_{arch}/config.json"
    )

    original = json.loads(source.read_text())

    config = original.copy()

    config["CTS_SINK_CLUSTERING_SIZE"] = 5

    assert config["MAX_FANOUT_CONSTRAINT"] == 10

    changed = {
        key
        for key in config
        if config[key] != original[key]
    }

    assert changed == {
        "CTS_SINK_CLUSTERING_SIZE"
    }

    target = Path(
        f"openlane/b03_C5_{arch}"
    )

    target.mkdir(
        parents=True,
        exist_ok=True
    )

    (target / "config.json").write_text(
        json.dumps(config, indent=2) + "\n"
    )

    rows.append({
        "case": "C5",
        "architecture": arch,
        "top": config["DESIGN_NAME"],
        "clock_period_ns": config["CLOCK_PERIOD"],
        "placement_density": config["PL_TARGET_DENSITY"],
        "max_fanout": 10,
        "cluster_size": 5,
        "design_dir": str(target)
    })

    print(
        f"C5 FIFO {arch}: "
        "CLUSTER_SIZE=5 | "
        "MAX_FANOUT=10 | "
        "CONFIG_DIFFERENCE_PASS"
    )

old_rows = [
    r for r in old_rows
    if r["case"] != "C5"
]

all_rows = old_rows + rows

with matrix.open("w", newline="") as f:

    writer = csv.DictWriter(
        f,
        fieldnames=list(all_rows[0])
    )

    writer.writeheader()

    writer.writerows(all_rows)

assert len(all_rows) == 6

print("B03_C5_PREPARATION_PASS")
