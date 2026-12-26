from pathlib import Path
import csv
import re
import gzip

root = Path("evidence")

cases = ("C25", "C10", "C5")

architectures = ("A", "B")

def load(name):

    with (root / name).open() as f:

        return list(csv.DictReader(f))

clock = load("b03_clock_tree_summary.csv")

detail = load("b03_clock_tree_detail.csv")

area = load("b03_area_summary.csv")

power = load("b03_power_summary.csv")

timing = load("b03_signoff_summary.csv")

assert len(clock) == 6

assert len(detail) == 102

assert len(area) == 6

assert len(power) == 6

assert len(timing) == 18

for arch in architectures:

    for case in cases:

        c = next(
            r for r in clock
            if r["case"] == case
            and r["architecture"] == arch
        )

        assert int(c["clock_buffers"]) == 17

        assert int(c["root_fanout"]) == 16

        assert int(c["root_buffer_loads"]) == 16

        assert int(c["root_register_loads"]) == 0

        assert int(c["def_clock_violations"]) == 6

        assert int(c["sta_violations"]) == 6

        assert c["count_match"] == "MATCH"

        tree = {
            r["driver"] + "/X": int(r["fanout"])
            for r in detail
            if r["case"] == case
            and r["architecture"] == arch
            and int(r["fanout"]) > 10
        }

        report = (
            root / case / arch / "final_checks.rpt"
        ).read_text()

        sta = {}

        for pin, fanout in re.findall(
            r"(?m)^\s*(\S+/X)\s+10\s+(\d+)"
            r"\s*[^\n]*\(VIOLATED\)",
            report
        ):

            if pin in sta:

                assert sta[pin] == int(fanout)

            sta[pin] = int(fanout)

        assert tree == sta, (case, arch)

        assert len(sta) == 6

        a = next(
            r for r in area
            if r["case"] == case
            and r["architecture"] == arch
        )

        assert int(a["magic_drc"]) == 0

        assert int(a["lvs_errors"]) == 0

        assert int(a["routing_violations"]) == 0

        p = next(
            r for r in power
            if r["case"] == case
            and r["architecture"] == arch
        )

        assert int(p["writes"]) == 10000

        assert int(p["reads"]) == 10000

        assert int(p["duration_us"]) == 200

        assert int(p["cts_buffers"]) == 17

        vcd_path = (
            root / case / "power"
            / f"{arch}_activity_zero.vcd.gz"
        )

        first = None

        last = None

        with gzip.open(vcd_path, "rt") as f:

            for line in f:

                line = line.strip()

                if re.fullmatch(r"#\d+", line):

                    t = int(line[1:])

                    if first is None:

                        first = t

                    if last is not None:

                        assert t >= last

                    last = t

        assert first == 0

        assert last == 200000000

        print(
            f"{case} FIFO {arch} | "
            "FANOUT_PIN_MATCH | "
            "DRC_LVS_PASS | "
            "ACTIVITY_PASS"
        )

for r in timing:

    assert float(r["setup_worst_ns"]) >= 0

    assert float(r["hold_worst_ns"]) >= 0

    assert int(r["cap"]) == 0

    assert int(r["fanout"]) == 6

for name, data in (
    ("clock", clock),
    ("area", area),
    ("power", power),
    ("timing", timing),
):

    for arch in architectures:

        baseline = [
            {k: v for k, v in r.items() if k != "case"}
            for r in data
            if r["case"] == "C25"
            and r["architecture"] == arch
        ]

        for case in ("C10", "C5"):

            compared = [
                {k: v for k, v in r.items() if k != "case"}
                for r in data
                if r["case"] == case
                and r["architecture"] == arch
            ]

            assert baseline == compared, (
                name, arch, case
            )

        print(
            f"{name.upper()} FIFO {arch}: "
            "C25_C10_C5_MATCH"
        )

tops = {
    "A": "sync_fifo_count",
    "B": "sync_fifo_pointer"
}

for arch, top in tops.items():

    base = Path(
        f"openlane/b03_C25_{arch}/"
        f"runs/B03_C25_{arch}/results/final"
    )

    for case in ("C10", "C5"):

        target = Path(
            f"openlane/b03_{case}_{arch}/"
            f"runs/B03_{case}_{arch}/results/final"
        )

        for item in (
            f"def/{top}.def",
            f"verilog/gl/{top}.nl.v"
        ):

            assert (
                base / item
            ).read_bytes() == (
                target / item
            ).read_bytes()

print("TOTAL_PHYSICAL_RUNS=6/6")

print("PIN_LEVEL_FANOUT_MATCH=6/6")

print("SETUP_HOLD_REPORTS_PASS=18/18")

print("POWER_VALIDATION_PASS=6/6")

print("NETLIST_DEF_MATCH=4/4")

print("B03_FINAL_VALIDATION_PASS")

print("B03_FANOUT_VIOLATIONS_REMAIN=6_PER_DESIGN")
