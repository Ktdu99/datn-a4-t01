from pathlib import Path
import json
import csv

designs = {
    "A": "sync_fifo_count_phys",
    "B": "sync_fifo_pointer_phys",
}

cases = {
    "C25": 25,
    "C10": 10,
}

rows = []

for arch, design in designs.items():

    source = Path(
        f"openlane/{design}/config.json"
    )

    original = json.loads(source.read_text())

    configs = {}

    for case, cluster_size in cases.items():

        config = original.copy()

        assert float(config["CLOCK_PERIOD"]) == 20.0

        assert float(config["PL_TARGET_DENSITY"]) == 0.45

        assert config["SYNTH_STRATEGY"] == "AREA 0"

        assert config["SYNTH_PARAMETERS"] == \
            "DATA_WIDTH=8 DEPTH=16"

        config["MAX_FANOUT_CONSTRAINT"] = 10

        config["CTS_SINK_CLUSTERING_SIZE"] = cluster_size

        target = Path(
            f"openlane/b03_{case}_{arch}"
        )

        target.mkdir(
            parents=True,
            exist_ok=True
        )

        (target / "config.json").write_text(
            json.dumps(config, indent=2) + "\n"
        )

        configs[case] = config

        rows.append({
            "case": case,
            "architecture": arch,
            "top": config["DESIGN_NAME"],
            "clock_period_ns": config["CLOCK_PERIOD"],
            "placement_density": config["PL_TARGET_DENSITY"],
            "max_fanout": 10,
            "cluster_size": cluster_size,
            "design_dir": str(target)
        })

        print(
            f"{case} FIFO {arch}: "
            f"CLOCK=20 ns | "
            f"MAX_FANOUT=10 | "
            f"CLUSTER_SIZE={cluster_size}"
        )

    changed = {
        key
        for key in configs["C25"]
        if configs["C25"][key] != configs["C10"][key]
    }

    assert changed == {
        "CTS_SINK_CLUSTERING_SIZE"
    }

    print(
        f"FIFO {arch}: CONFIG_DIFFERENCE_PASS"
    )

with open(
    "evidence/b03_matrix.csv",
    "w",
    newline=""
) as f:

    writer = csv.DictWriter(
        f,
        fieldnames=list(rows[0])
    )

    writer.writeheader()
    writer.writerows(rows)

assert len(rows) == 4

print("B03_MATRIX_PREPARATION_PASS")
