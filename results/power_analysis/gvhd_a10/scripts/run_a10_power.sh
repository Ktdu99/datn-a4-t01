#!/usr/bin/env bash

set -euo pipefail

: "${FIFO_IMAGE:?Missing FIFO_IMAGE}"
: "${FIFO_PDK:?Missing FIFO_PDK}"

WORK="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

cd "$WORK"

OUT="results/gvhd_a10/streaming"

mkdir -p "$OUT"

for ARCH in A B; do

    echo "===== ANALYZING FIFO $ARCH ====="

    LOG="$OUT/${ARCH}_instance_power.log"

    if ! docker run --rm \
        --mount "type=bind,source=$WORK,target=/work,readonly" \
        --mount "type=bind,source=$FIFO_PDK,target=/pdk,readonly" \
        -e "FIFO_ARCH=$ARCH" \
        -e "FIFO_WORKLOAD=streaming" \
        -e "FIFO_ACTIVITY_DIR=/work/activity/streaming" \
        --entrypoint bash \
        "$FIFO_IMAGE" \
        -lc 'openroad -exit /work/scripts/analyze_power_a10.tcl' \
        > "$LOG" 2>&1
    then

        tail -n 50 "$LOG"

        exit 1

    fi

    grep -q '^A10_INSTANCE_REPORT_COMPLETED$' "$LOG"

    grep -q '^POWER_REPORT_COMPLETED$' "$LOG"

    grep -E \
    'Annotated.*pin activities|unannotated drivers|^Total |A10_CELL_COUNT|A10_INSTANCE_REPORT_COMPLETED' \
    "$LOG"

    echo "FIFO_${ARCH}_INSTANCE_POWER_PASS"

done

echo "A10_ALL_INSTANCE_REPORTS_PASS"
