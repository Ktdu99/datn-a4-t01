from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]

ARCHS = {
    "A": "sync_fifo_count",
    "B": "sync_fifo_pointer"
}

for arch, top in ARCHS.items():

    source = ROOT / "openlane" / f"{top}_phys" / "config.json"

    original = json.loads(source.read_text())

    assert original["SYNTH_PARAMETERS"] == \
        "DATA_WIDTH=8 DEPTH=16"

    assert original["CLOCK_PERIOD"] == 20.0

    assert original["SYNTH_STRATEGY"] == "AREA 0"

    for depth in [8, 16, 32]:

        config = original.copy()

        config["SYNTH_PARAMETERS"] = \
            f"DATA_WIDTH=8 DEPTH={depth}"

        folder = ROOT / "openlane" / f"b02_{arch}_D{depth}"

        folder.mkdir(parents=True, exist_ok=True)

        (folder / "config.json").write_text(
            json.dumps(config, indent=2) + "\n"
        )

        changed = [
            key for key in original
            if original[key] != config[key]
        ]

        assert changed == (
            [] if depth == 16
            else ["SYNTH_PARAMETERS"]
        )

        print(
            f"FIFO {arch} | W=8 | D={depth} | "
            f"CLOCK=20 ns | AREA 0"
        )

print("B02_CONFIGURATIONS_READY_PASS")
