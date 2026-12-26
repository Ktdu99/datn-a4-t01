from pathlib import Path
from decimal import Decimal
import re
import csv
import hashlib

root = Path.cwd()

arch = {
    "A": "count",
    "B": "pointer"
}

corners = {
    "SS": "Slowest",
    "TT": "Typical",
    "FF": "Fastest"
}

rc_dirs = {
    "min": "26-mca",
    "nom": "30-mca",
    "max": "28-mca"
}

sources = []
rows = []
details = []

def read(p):
    sources.append(p)
    return p.read_text()

def slack(p):
    data = {c: [] for c in corners.values()}
    c = None

    for line in read(p).splitlines():
        m = re.match(r"^Corner:\s*(\w+)", line)

        if m:
            c = m[1]

        m = re.match(
            r"^\s*([-+]?\d+\.\d+)\s+slack "
            r"\((MET|VIOLATED)\)",
            line
        )

        if m:
            assert c in data, (p, line)
            assert m[2] == "MET", (p, c, line)
            data[c].append(Decimal(m[1]))

    assert all(data.values()), p

    return {c: min(v) for c, v in data.items()}


def checks(p, a, rc):

    counts = {
        c: {"slew": 0, "cap": 0, "fanout": 0}
        for c in corners.values()
    }

    raw = read(p).split(
        "report_check_types -max_slew "
        "-max_cap -max_fanout -violators", 1
    )

    assert len(raw) == 2, p

    seen = set()
    c = kind = None

    for line in raw[1].splitlines():

        if line.startswith("max slew violation count"):
            break

        m = re.search(
            r"=+\s*(Fastest|Slowest|Typical) Corner\s*=+",
            line
        )

        if m:
            c, kind = m[1], None
            seen.add(c)

        key = {
            "max slew": "slew",
            "max capacitance": "cap",
            "max cap": "cap",
            "max fanout": "fanout"
        }

        if line.strip() in key:
            kind = key[line.strip()]

        if "(VIOLATED)" in line:

            assert c in counts and kind, (p, line)

            counts[c][kind] += 1

            if kind == "slew":
                pin, limit, value, margin, _ = line.split()

                details.append([
                    a, pvt_by_corner[c], rc,
                    pin, limit, value, margin,
                    str(p.relative_to(root))
                ])

    assert seen == set(corners.values()), p

    return counts


pvt_by_corner = {
    v: k for k, v in corners.items()
}

for a, name in arch.items():

    base = (
        root / "openlane"
        / f"sync_fifo_{name}_phys"
        / "runs" / f"PHYS_{a}_50MHZ"
    )

    cfg = read(base / "config.tcl")

    clock = re.search(
        r'set ::env\(CLOCK_PERIOD\) "([^"]+)"',
        cfg
    )

    assert clock and Decimal(clock[1]) == 20, base

    for lib, expected in [
        ("SLOWEST", "ss_100C_1v60"),
        ("TYPICAL", "tt_025C_1v80"),
        ("FASTEST", "ff_n40C_1v95")
    ]:

        match = re.search(
            r'set ::env\(LIB_' + lib + r'\) "([^"]+)"',
            cfg
        )

        assert match and expected in Path(match[1]).name

    for rc, folder in rc_dirs.items():

        prefix = (
            base / "reports/signoff"
            / folder / f"rcx_{rc}_sta"
        )

        setup = slack(Path(str(prefix) + ".max.rpt"))
        hold = slack(Path(str(prefix) + ".min.rpt"))
        counts = checks(
            Path(str(prefix) + ".checks.rpt"), a, rc
        )

        summary = read(
            Path(str(prefix) + ".summary.rpt")
        )

        totals = [
            Decimal(v) for v in re.findall(
                r"^worst slack\s+([-+]?\d+\.\d+)",
                summary, re.M
            )
        ]

        assert totals == [
            min(setup.values()),
            min(hold.values())
        ], prefix

        for pvt, c in corners.items():

            rows.append([
                a, pvt, rc,
                setup[c], hold[c],
                counts[c]["slew"],
                counts[c]["cap"],
                counts[c]["fanout"]
            ])


def save(name, header, data):

    with (root / name).open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(data)


rows.sort(key=lambda r: (
    list(corners).index(r[1]),
    list(rc_dirs).index(r[2]),
    r[0]
))

save(
    "a08_pvt_rc.csv",
    [
        "FIFO", "PVT", "RC",
        "setup_ns", "hold_ns",
        "slew", "cap", "fanout"
    ],
    rows
)

worst = []

for pvt in corners:

    for a in arch:

        s = [
            r for r in rows
            if r[:2] == [a, pvt]
        ]

        assert len(s) == 3

        worst.append([
            pvt, a,
            min(r[3] for r in s),
            min(r[4] for r in s),
            max(r[5] for r in s),
            max(r[6] for r in s),
            max(r[7] for r in s)
        ])

save(
    "a08_pvt_worst.csv",
    [
        "PVT", "FIFO",
        "setup_worst_ns", "hold_worst_ns",
        "max_slew", "max_cap", "max_fanout"
    ],
    worst
)

save(
    "a08_slew_violations.csv",
    [
        "FIFO", "PVT", "RC", "pin",
        "limit_ns", "slew_ns",
        "slack_ns", "source"
    ],
    details
)

assert len(set(sources)) == 26

with (root / "a08_sources.sha256").open("w") as f:

    for p in sorted(set(sources)):

        checksum = hashlib.sha256(
            p.read_bytes()
        ).hexdigest()

        f.write(
            f"{checksum}  {p.relative_to(root)}\n"
        )

print("SOURCE_FILES=26")
print("CLOCK_PERIOD_NS=20; CLOCK_MHZ=50")

for name in [
    "a08_pvt_rc.csv",
    "a08_pvt_worst.csv",
    "a08_slew_violations.csv"
]:

    print("\n=== " + name + " ===")
    print((root / name).read_text(), end="")

assert len(rows) == 18

assert all(
    r[3] >= 0 and r[4] >= 0
    for r in rows
)

print("A08_SETUP_HOLD_50MHZ_PASS")
print("A08_EXTRACTION_PASS")
