#!/usr/bin/env bash

set -euo pipefail

WORK="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

source "$WORK/environment/setup_env.sh"

if [ "$#" -eq 0 ]; then
    set -- C0 C1 C2 C3 C4
fi

for CASE in "$@"; do

    echo "======================================"

    echo "ANALYZING $CASE"

    echo "======================================"

    DEST="$WORK/analysis/$CASE"

    EVID="$WORK/evidence/$CASE/analysis"

    mkdir -p "$EVID/sta"

    mkdir -p "$EVID/power"

    cd "$DEST"

    sha256sum -c \
        "$WORK/evidence/$CASE/analysis_inputs.sha256"

    echo "===== POSTROUTE STA ====="

    cp "$WORK/reference/a05/run_postroute_sta.tcl" \
        scripts/run_postroute_sta.tcl

    bash scripts/run_postroute_sta.sh \
        2>&1 | tee "$EVID/sta_execution.log"

    STA_DIR="$(sed -n 's/^OUTPUT=//p' \
        "$EVID/sta_execution.log" | tail -n 1)"

    test -n "$STA_DIR"

    for ARCH in A B; do

        grep -q 'A05_PORT_COMMAND_RETURNED' \
            "$STA_DIR/${ARCH}_sta.log"

        cp "$STA_DIR/${ARCH}_sta.log" \
            "$EVID/sta/"

    done

    echo "===== GATE LEVEL SIMULATION ====="

    bash scripts/run_power_streaming.sh \
        2>&1 | tee "$EVID/simulation_execution.log"

    STREAM_DIR="$(sed -n 's/^OUTPUT: //p' \
        "$EVID/simulation_execution.log" | tail -n 1)"

    test -n "$STREAM_DIR"

    for ARCH in A B; do

        grep -qx 'WRITES=10000' \
            "$STREAM_DIR/${ARCH}_streaming.txt"

        grep -qx 'READS=10000' \
            "$STREAM_DIR/${ARCH}_streaming.txt"

        grep -qx 'ERRORS=0' \
            "$STREAM_DIR/${ARCH}_streaming.txt"

        grep -qx 'POWER_WORKLOAD_PASS' \
            "$STREAM_DIR/${ARCH}_streaming.txt"

        cp "$STREAM_DIR/${ARCH}_streaming.txt" \
            "$EVID/power/"

    done

    echo "===== POWER ANALYSIS ====="

    bash scripts/run_power_analysis.sh "$STREAM_DIR" \
        2>&1 | tee "$EVID/power_execution.log"

    POWER_DIR="$(sed -n 's/^OUTPUT: //p' \
        "$EVID/power_execution.log" | tail -n 1)"

    test -n "$POWER_DIR"

    cp "$POWER_DIR/activity_metadata.json" \
        "$EVID/power/"

    cp "$POWER_DIR/docker_image_id.txt" \
        "$EVID/power/"

    for ARCH in A B; do

        grep -q 'Found 0 unannotated drivers' \
            "$POWER_DIR/${ARCH}_power.txt"

        grep -q 'Found 0 partially unannotated drivers' \
            "$POWER_DIR/${ARCH}_power.txt"

        grep -q 'POWER_REPORT_COMPLETED' \
            "$POWER_DIR/${ARCH}_power.txt"

        cp "$POWER_DIR/${ARCH}_power.txt" \
            "$EVID/power/"

        gzip -n -c "$POWER_DIR/${ARCH}_streaming_zero.vcd" \
            > "$EVID/power/${ARCH}_streaming_zero.vcd.gz"

    done

    python3 - "$EVID/power" <<'PY'
from pathlib import Path
import json
import re
import gzip
import sys

folder = Path(sys.argv[1])

metadata = json.loads(
    (folder / "activity_metadata.json").read_text()
)

for item in metadata["files"]:

    arch = item["architecture"]

    assert item["duration_ticks"] == 200000000

    with gzip.open(
        folder / f"{arch}_streaming_zero.vcd.gz",
        "rt"
    ) as f:

        vcd = f.read()

    assert re.search(
        r"\$timescale\s+1\s*ps\s+\$end",
        vcd
    )

    timestamps = [
        int(x)
        for x in re.findall(r"^#(\d+)\s*$", vcd, re.M)
    ]

    assert timestamps
    assert timestamps[0] == 0
    assert timestamps[-1] == 200000000
    assert timestamps == sorted(timestamps)

    print(f"FIFO {arch}: VCD 200 us PASS")
PY

    sha256sum -c \
        "$WORK/evidence/$CASE/analysis_inputs.sha256"

    echo "A07_${CASE}_STA_POWER_PASS"

done

echo "A07_SELECTED_ANALYSIS_COMPLETED"
