from pathlib import Path
import re
import csv

rows = []
summary = []

tops = {
    "A": "sync_fifo_count",
    "B": "sync_fifo_pointer",
}

def parse_def(path):

    text = path.read_text()

    comp_section = re.search(
        r"(?ms)^\s*COMPONENTS\s+\d+\s*;(.*?)"
        r"^\s*END COMPONENTS",
        text
    )

    assert comp_section, path

    components = dict(re.findall(
        r"(?m)^\s*-\s+(\S+)\s+(\S+)",
        comp_section.group(1)
    ))

    net_section = re.search(
        r"(?ms)^\s*NETS\s+\d+\s*;(.*?)"
        r"^\s*END NETS",
        text
    )

    assert net_section, path

    result = []

    for net, body in re.findall(
        r"(?ms)^\s*-\s+(\S+)\s+(.*?);",
        net_section.group(1)
    ):

        connections = body.split("+", 1)[0]

        pins = re.findall(
            r"\(\s*(\S+)\s+(\S+)\s*\)",
            connections
        )

        drivers = [
            pair for pair in pins
            if pair[0].startswith("clkbuf_")
            and pair[1] == "X"
            and "__clkbuf_" in components.get(
                pair[0], ""
            )
        ]

        if not drivers:
            continue

        assert len(drivers) == 1

        driver = drivers[0]

        loads = [
            pair for pair in pins
            if pair != driver
        ]

        buffer_loads = sum(
            "__clkbuf_" in components.get(
                inst, ""
            )
            for inst, pin in loads
        )

        register_loads = sum(
            pin == "CLK"
            and "__df" in components.get(
                inst, ""
            )
            for inst, pin in loads
        )

        result.append({
            "driver": driver[0],
            "cell": components[driver[0]],
            "net": net,
            "fanout": len(loads),
            "clock_buffer_loads": buffer_loads,
            "register_clock_loads": register_loads,
            "other_loads": (
                len(loads)
                - buffer_loads
                - register_loads
            ),
            "violation": int(len(loads) > 10),
            "load_pins": ";".join(
                f"{inst}/{pin}"
                for inst, pin in sorted(loads)
            )
        })

    assert result, path

    return result

for case in ("C25", "C10", "C5"):

    for arch, top in tops.items():

        path = Path(
            f"openlane/b03_{case}_{arch}/"
            f"runs/B03_{case}_{arch}/"
            f"results/final/def/{top}.def"
        )

        data = parse_def(path)

        root = [
            row for row in data
            if row["driver"] == "clkbuf_0_clk"
        ]

        assert len(root) == 1

        root = root[0]

        violations = sum(
            row["violation"]
            for row in data
        )

        report = Path(
            f"evidence/{case}/{arch}/"
            "final_checks.rpt"
        ).read_text()

        match = re.search(
            r"max fanout violation count\s+(\d+)",
            report
        )

        assert match

        sta_count = int(match.group(1))

        print(
            f"{case} FIFO {arch} | "
            f"buffers={len(data)} | "
            f"root_fanout={root['fanout']} | "
            f"root_buffer_loads={root['clock_buffer_loads']} | "
            f"root_register_loads={root['register_clock_loads']} | "
            f"DEF_clock_violations={violations} | "
            f"STA_violations={sta_count}"
        )

        summary.append({
            "case": case,
            "architecture": arch,
            "clock_buffers": len(data),
            "root_fanout": root["fanout"],
            "root_buffer_loads": root["clock_buffer_loads"],
            "root_register_loads": root["register_clock_loads"],
            "def_clock_violations": violations,
            "sta_violations": sta_count,
            "count_match": (
                "MATCH"
                if violations == sta_count
                else "DIFFERENT"
            )
        })

        for row in data:

            rows.append({
                "case": case,
                "architecture": arch,
                **row
            })

def save(path, data):

    with Path(path).open("w", newline="") as f:

        writer = csv.DictWriter(
            f,
            fieldnames=list(data[0])
        )

        writer.writeheader()
        writer.writerows(data)

save(
    "evidence/b03_clock_tree_detail.csv",
    rows
)

save(
    "evidence/b03_clock_tree_summary.csv",
    summary
)

print("B03_CLOCK_TREE_EXTRACTION_COMPLETED")
