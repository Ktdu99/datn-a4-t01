#!/usr/bin/env bash

set -euo pipefail

WORK="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

source "$WORK/environment/setup_env.sh"

CASE="${1:?Specify C25, C10 or C5}"

case "$CASE" in
    C25|C10|C5) ;;
    *) exit 1 ;;
esac

DEST="$WORK/analysis/$CASE"

OUT="$WORK/evidence/$CASE/power"

mkdir -p "$OUT"

cd "$DEST"

echo "===== GATE LEVEL SIMULATION: $CASE ====="

bash scripts/run_power_streaming.sh \
    2>&1 | tee "$OUT/simulation_execution.log"

STREAM_DIR="$(sed -n \
    's/^OUTPUT: //p' \
    "$OUT/simulation_execution.log" \
    | tail -n 1)"

test -d "$STREAM_DIR"

for ARCH in A B; do

    LOG="$STREAM_DIR/${ARCH}_streaming.txt"

    grep -qx 'WRITES=10000' "$LOG"

    grep -qx 'READS=10000' "$LOG"

    grep -qx 'ERRORS=0' "$LOG"

    grep -qx 'POWER_WORKLOAD_PASS' "$LOG"

    cp "$LOG" "$OUT/"

done

echo "===== POWER ANALYSIS: $CASE ====="

bash scripts/run_power_analysis.sh \
    "$STREAM_DIR" \
    2>&1 | tee "$OUT/power_execution.log"

POWER_DIR="$(sed -n \
    's/^OUTPUT: //p' \
    "$OUT/power_execution.log" \
    | tail -n 1)"

test -d "$POWER_DIR"

cp "$POWER_DIR/activity_metadata.json" "$OUT/"

cp "$POWER_DIR/docker_image_id.txt" "$OUT/"

for ARCH in A B; do

    LOG="$POWER_DIR/${ARCH}_power.txt"

    grep -q 'Found 0 unannotated drivers' "$LOG"

    grep -q 'Found 0 partially unannotated drivers' "$LOG"

    grep -q 'B03_CTS_BUFFER_COUNT: 17' "$LOG"

    grep -q 'POWER_REPORT_COMPLETED' "$LOG"

    cp "$LOG" "$OUT/"

    gzip -n -c \
        "$POWER_DIR/${ARCH}_streaming_zero.vcd" \
        > "$OUT/${ARCH}_activity_zero.vcd.gz"

    echo "B03_${CASE}_${ARCH}_POWER_PASS"

done

echo "B03_${CASE}_AB_POWER_PASS"
