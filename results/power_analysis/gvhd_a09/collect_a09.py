from pathlib import Path
import shutil
import hashlib
import gzip
import json
import re

dest = Path("evidence_a09")

dest.mkdir(exist_ok=False)

def sha(p):
    return hashlib.sha256(
        p.read_bytes()
    ).hexdigest()

def copy(p, name=None):
    target = dest / (name or p)
    target.parent.mkdir(
        parents=True, exist_ok=True
    )
    shutil.copy2(p, target)

def output_path(log):
    paths = re.findall(
        r"^OUTPUT: (.+)$",
        Path(log).read_text(),
        re.M
    )
    assert paths, log
    return Path(paths[-1].strip())

for file in [
    "source_commit.txt",
    "prepare_a09.py",
    "fix_a09_mode.py",
    "summarize_a09.py",
    "collect_a09.py",
    "a09_power_no_vcd.csv",
    "a09_power_all_workloads.csv",
    "a09_power_comparison.csv",
    "a09_summary.log",
    "tb/tb_fifo_power_a09.sv",
    "scripts/run_a09_simulation.sh",
    "scripts/run_a09_power.sh",
    "scripts/analyze_power_a09.tcl",
    "reproducibility/versions.sh"
]:
    copy(file)

for mode in [
    "streaming",
    "fill_drain",
    "idle"
]:

    simlog = f"a09_{mode}_simulation.log"
    powerlog = f"a09_{mode}_power.log"

    sim = output_path(simlog)
    power = output_path(powerlog)

    copy(simlog, f"{mode}/simulation.log")
    copy(powerlog, f"{mode}/power.log")

    copy(
        power / "activity_metadata.json",
        f"{mode}/activity_metadata.json"
    )

    copy(
        power / "docker_image_id.txt",
        f"{mode}/docker_image_id.txt"
    )

    suffix = (
        "streaming"
        if mode == "streaming"
        else "activity"
    )

    metadata = json.loads(
        (power / "activity_metadata.json").read_text()
    )

    for arch in ["A", "B"]:

        copy(
            sim / f"{arch}_{suffix}.txt",
            f"{mode}/{arch}_simulation.txt"
        )

        copy(
            power / f"{arch}_power.txt",
            f"{mode}/{arch}_power.txt"
        )

        f = next(
            f for f in metadata["files"]
            if f["architecture"] == arch
        )

        vcd = power / f["normalized_file"]

        output = (
            dest / mode
            / f"{arch}_activity_zero.vcd.gz"
        )

        with vcd.open("rb") as src:

            with gzip.GzipFile(
                filename=str(output),
                mode="wb",
                mtime=0
            ) as out:

                shutil.copyfileobj(src, out)

        with gzip.open(output, "rb") as inp:

            actual = hashlib.sha256(
                inp.read()
            ).hexdigest()

        assert actual == sha(vcd)

        print(f"VCD_OK: {mode} {arch}")

# Record checksums of original source inputs.

inputs = [
    Path("tb/tb_fifo_power.sv"),
    Path("scripts/run_power_streaming.sh"),
    Path("scripts/run_power_analysis.sh"),
    Path("scripts/analyze_power_streaming.tcl"),
    Path("reproducibility/versions.sh")
]

for arch, name in [
    ("A", "count"),
    ("B", "pointer")
]:

    group = f"physical_{arch.lower()}"

    base = Path(
        f"results/{group}/PHYS_{arch}_50MHZ/final"
    )

    top = f"sync_fifo_{name}"

    inputs += [
        base / f"def/{top}.def",
        base / f"sdc/{top}.sdc",
        base / f"spef/multicorner/{top}.nom.spef",
        base / f"verilog/gl/{top}.nl.v"
    ]

    no_vcd = Path(
        f"openlane/sync_fifo_{name}_phys/"
        f"runs/PHYS_{arch}_50MHZ/reports/"
        "signoff/30-mca/rcx_nom_sta.power.rpt"
    )

    inputs.append(no_vcd)

    copy(
        no_vcd,
        f"no_vcd/{arch}_rcx_nom_sta.power.rpt"
    )

with (
    dest / "source_inputs.sha256"
).open("w") as f:

    for p in sorted(inputs):
        f.write(f"{sha(p)}  {p}\n")

print("A09_EVIDENCE_COLLECTION_PASS")
