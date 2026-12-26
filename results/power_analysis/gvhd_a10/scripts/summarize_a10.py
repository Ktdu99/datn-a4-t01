from pathlib import Path
from decimal import Decimal as D
import csv
import re

OUT = Path("results/gvhd_a10")

A09 = Path("results/power_analysis/gvhd_a09/streaming")

METRICS = ["internal", "switching", "leakage", "total"]

ZERO = tuple(D(0) for _ in METRICS)

SCALE = D("1000000")

CONFIG = {
    "A": ("physical_a", "sync_fifo_count", 2425, 151),
    "B": ("physical_b", "sync_fifo_pointer", 2345, 148),
}

def sum_power(rows):

    return tuple(
        sum((x[i] for x in rows), D(0))
        for i in range(4)
    )

def uw(x):

    return format(x * SCALE, "f")

def write_csv(path, header, rows):

    with path.open("w", newline="") as f:

        writer = csv.writer(f)

        writer.writerow(header)

        writer.writerows(rows)

def section(text, name):

    match = re.search(
        rf"(?ms)^{name}\s+\d+\s*;\s*(.*?)^END {name}",
        text
    )

    assert match, f"Missing DEF section {name}"

    return match.group(1)

def group_report(text, name):

    for line in text.splitlines():

        parts = line.split()

        if parts and parts[0] == name:

            return tuple(D(x) for x in parts[1:5])

    raise RuntimeError(f"Missing report group: {name}")

def validate(label, actual, reference):

    for metric, a, b in zip(METRICS, actual, reference):

        tolerance = max(
            D("1e-12"),
            abs(b) * D("0.00005")
        )

        assert abs(a - b) <= tolerance, (
            label, metric, a, b
        )

        validation_rows.append([
            label, metric, uw(a), uw(b),
            uw(a - b), "PASS"
        ])

validation_rows = []

instance_rows = []

group_rows = []

pointer_rows = []

results = {}

pointer_power = {}

for arch, (folder, top, expected_cells, expected_ff) in CONFIG.items():

    print(f"\n========== FIFO {arch} ==========")

    def_path = Path(
        f"results/{folder}/PHYS_{arch}_50MHZ/final/"
        f"def/{top}.def"
    )

    text = def_path.read_text()

    masters = dict(re.findall(
        r"(?m)^\s*-\s+(\S+)\s+(\S+)",
        section(text, "COMPONENTS")
    ))

    assert len(masters) == expected_cells

    nets = {}

    clock_nets = {}

    for name, body in re.findall(
        r"(?ms)^\s*-\s+(\S+)\s+(.*?);",
        section(text, "NETS")
    ):

        pairs = re.findall(
            r"\(\s+(\S+)\s+(\S+)\s+\)",
            body.split("+", 1)[0]
        )

        nets[name] = pairs

        if re.search(r"\+\s+USE\s+CLOCK\b", body):

            clock_nets[name] = pairs

    registers = {
        inst for inst, master in masters.items()
        if re.fullmatch(
            r"sky130_fd_sc_hd__dfxtp_\d+",
            master
        )
    }

    clock = {
        inst
        for pins in clock_nets.values()
        for inst, pin in pins
        if inst in masters and pin == "X"
    }

    clock_inputs = {
        inst
        for pins in clock_nets.values()
        for inst, pin in pins
        if inst in masters and pin == "A"
    }

    clock_loads = {
        inst
        for pins in clock_nets.values()
        for inst, pin in pins
        if inst in masters and pin == "CLK"
    }

    assert len(clock_nets) == 18
    assert len(clock) == 17
    assert clock == clock_inputs
    assert len(registers) == expected_ff
    assert registers == clock_loads
    assert not clock & registers

    assert all(
        "__clkbuf_" in masters[x]
        for x in clock
    )

    physical = {
        inst for inst, master in masters.items()
        if re.search(
            r"__(?:fill|decap|tapvpwrvgnd)_?\d*$",
            master
        )
    }

    logic = set(masters) - clock - registers - physical

    assert not physical & (clock | registers)

    log_path = OUT / "streaming" / f"{arch}_instance_power.log"

    log = log_path.read_text()

    assert "A10_INSTANCE_REPORT_COMPLETED" in log

    cell_count = re.search(
        r"A10_CELL_COUNT:\s*(\d+)", log
    )

    assert cell_count
    assert int(cell_count.group(1)) == expected_cells

    block = log.split(
        "=== A10 INSTANCE POWER BEGIN ===", 1
    )[1].split(
        "=== A10 INSTANCE POWER END ===", 1
    )[0]

    powers = {}

    for line in block.splitlines():

        p = line.split()

        if len(p) != 5:
            continue

        try:

            values = tuple(D(x) for x in p[:4])

        except Exception:

            continue

        name = p[4]

        assert all(x.is_finite() for x in values)
        assert name not in powers, name

        powers[name] = values

    assert powers

    unknown = set(powers) - set(masters)

    assert not unknown, unknown

    missing = set(masters) - set(powers)

    assert missing <= physical, (
        "Missing functional cells", missing - physical
    )

    groups = {
        "clock": clock,
        "registers": registers,
        "logic": logic,
        "physical_only": physical,
    }

    results[arch] = {}

    for label, names in groups.items():

        rows = [
            powers[x]
            for x in sorted(names)
            if x in powers
        ]

        summed = sum_power(rows)

        results[arch][label] = summed

        group_rows.append([
            arch, label, len(names), len(rows),
            *(uw(x) for x in summed)
        ])

        print(
            f"{label:15s} "
            f"cells={len(names):4d} "
            f"reported={len(rows):4d} "
            f"internal={summed[0]*SCALE:.6f} "
            f"switching={summed[1]*SCALE:.6f} "
            f"leakage={summed[2]*SCALE:.9f} "
            f"total={summed[3]*SCALE:.6f} uW"
        )

        for inst in sorted(names):

            instance_rows.append([
                arch, inst, masters[inst], label,
                "REPORTED" if inst in powers else "NOT_REPORTED",
                *(
                    [uw(x) for x in powers[inst]]
                    if inst in powers else [""] * 4
                )
            ])

    actual_total = sum_power(list(powers.values()))

    results[arch]["total"] = actual_total

    group_rows.append([
        arch, "total", len(masters), len(powers),
        *(uw(x) for x in actual_total)
    ])

    reference = group_report(log, "Total")

    old_report = (A09 / f"{arch}_power.txt").read_text()

    old_total = group_report(old_report, "Total")

    assert reference == old_total

    validate(
        arch + "_all_instances",
        actual_total,
        reference
    )

    validate(
        arch + "_registers",
        results[arch]["registers"],
        group_report(log, "Sequential")
    )

    combinational = sum_power([
        results[arch]["clock"],
        results[arch]["logic"],
        results[arch]["physical_only"]
    ])

    validate(
        arch + "_combinational",
        combinational,
        group_report(log, "Combinational")
    )

    print("A09_TOTAL_MATCH: PASS")
    print("INSTANCE_POWER_CLOSURE: PASS")

    rp_net, rp_pins = next(
        (name, pins)
        for name, pins in nets.items()
        if name.replace("\\", "") == "read_pointer[0]"
    )

    driver = next(
        inst for inst, pin in rp_pins
        if pin == "Q" and inst in registers
    )

    expected_driver = "_1038_" if arch == "A" else "_983_"

    assert driver == expected_driver

    path_cells = [driver]

    pointer_rows.append([
        arch, rp_net, driver, masters[driver],
        len(rp_pins) - 1,
        *(uw(x) for x in powers[driver])
    ])

    if arch == "B":

        assert ("_426_", "A") in rp_pins
        assert "_426_" in logic

        next_net, next_pins = next(
            (name, pins)
            for name, pins in nets.items()
            if ("_426_", "X") in pins
        )

        path_cells.append("_426_")

        pointer_rows.append([
            arch, next_net, "_426_", masters["_426_"],
            len(next_pins) - 1,
            *(uw(x) for x in powers["_426_"])
        ])

    pointer_power[arch] = sum_power([
        powers[x] for x in path_cells
    ])

    print(
        f"READ_POINTER_0: driver={driver}, "
        f"fanout={len(rp_pins)-1}"
    )

    print(
        f"READ_POINTER_PATH_SWITCHING="
        f"{pointer_power[arch][1]*SCALE:.6f} uW"
    )

comparison = []

print("\n========== POWER COMPARISON (uW) ==========")

for group in [
    "clock",
    "registers",
    "logic",
    "physical_only",
    "total"
]:

    for i, metric in enumerate(METRICS):

        a = results["A"][group][i]
        b = results["B"][group][i]

        comparison.append([
            group, metric, uw(a), uw(b), uw(b-a)
        ])

        print(
            f"{group:15s} {metric:10s} "
            f"A={a*SCALE:.6f} "
            f"B={b*SCALE:.6f} "
            f"B-A={(b-a)*SCALE:+.6f}"
        )

print("\n========== CLOCK SWITCHING SHARE ==========")

for arch in ("A", "B"):

    clock_sw = results[arch]["clock"][1]

    combo_sw = sum(
        results[arch][g][1]
        for g in ("clock", "logic", "physical_only")
    )

    share = D(100) * clock_sw / combo_sw

    print(f"{arch}: {share:.6f}%")

print("\n========== REGISTER INTERNAL POWER ==========")

avg_a = results["A"]["registers"][0] / D(151)
avg_b = results["B"]["registers"][0] / D(148)

print(f"A average: {avg_a*SCALE:.6f} uW/FF")
print(f"B average: {avg_b*SCALE:.6f} uW/FF")

count_effect = D(3) * avg_b

actual_reduction = (
    results["A"]["registers"][0]
    - results["B"]["registers"][0]
)

print(f"Three FF count effect: {count_effect*SCALE:.6f} uW")

print(
    f"Actual register internal reduction: "
    f"{actual_reduction*SCALE:.6f} uW"
)

write_csv(
    OUT / "a10_instance_classification.csv",
    ["FIFO", "instance", "master", "group", "status",
     "internal_uw", "switching_uw", "leakage_uw", "total_uw"],
    instance_rows
)

write_csv(
    OUT / "a10_power_groups.csv",
    ["FIFO", "group", "DEF_cells", "reported_cells",
     "internal_uw", "switching_uw", "leakage_uw", "total_uw"],
    group_rows
)

write_csv(
    OUT / "a10_power_comparison.csv",
    ["group", "metric", "A_uw", "B_uw", "B_minus_A_uw"],
    comparison
)

write_csv(
    OUT / "a10_power_validation.csv",
    ["check", "metric", "calculated_uw", "reference_uw",
     "difference_uw", "status"],
    validation_rows
)

write_csv(
    OUT / "a10_read_pointer_path.csv",
    ["FIFO", "net", "driver", "master", "fanout",
     "internal_uw", "switching_uw", "leakage_uw", "total_uw"],
    pointer_rows
)

print("\nA10_ALL_VALIDATION_PASS")
