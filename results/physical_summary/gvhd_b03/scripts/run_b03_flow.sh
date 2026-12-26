#!/usr/bin/env bash

set -euo pipefail

WORK="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

cd "$WORK"

source environment/setup_env.sh

CASE="${1:?Specify C25, C10 or C5}"
ARCH="${2:?Specify A or B}"

case "$CASE" in
    C25) SIZE=25 ;;
    C10) SIZE=10 ;;
    C5) SIZE=5 ;;
    *) echo "Invalid case"; exit 1 ;;
esac

case "$ARCH" in
    A) TOP="sync_fifo_count" ;;
    B) TOP="sync_fifo_pointer" ;;
    *) echo "Invalid architecture"; exit 1 ;;
esac

DESIGN="$WORK/openlane/b03_${CASE}_${ARCH}"

TAG="B03_${CASE}_${ARCH}"

RUN="$DESIGN/runs/$TAG"

OUT="$WORK/evidence/$CASE/$ARCH"

mkdir -p "$OUT"

if [ -e "$RUN" ]; then

    echo "RUN_ALREADY_EXISTS=$RUN"

    exit 1

fi

echo "================================"

echo "CASE=$CASE"

echo "FIFO=$ARCH"

echo "CLUSTER_SIZE=$SIZE"

echo "MAX_FANOUT=10"

echo "================================"

START=$SECONDS

if docker run --rm \
    --user "$(id -u):$(id -g)" \
    --mount "type=bind,source=$WORK,target=$WORK" \
    --mount "type=bind,source=$OPENLANE_ROOT,target=/openlane,readonly" \
    --mount "type=bind,source=$PDK_ROOT,target=$PDK_ROOT,readonly" \
    -e "PDK_ROOT=$PDK_ROOT" \
    -e "PDK=$PDK" \
    -e "STD_CELL_LIBRARY=$STD_CELL_LIBRARY" \
    -e "OPENLANE_ROOT=/openlane" \
    -e "HOME=/tmp" \
    -w "$WORK" \
    --entrypoint bash \
    "$FIFO_IMAGE" \
    -lc 'exec /openlane/flow.tcl -design "$1" -tag "$2"' \
    bash "$DESIGN" "$TAG" \
    2>&1 | tee "$OUT/flow.log"

then

    RC=0

else

    RC=$?

fi

{
    echo "CASE=$CASE"
    echo "ARCH=$ARCH"
    echo "FLOW_EXIT_CODE=$RC"
    echo "ELAPSED_SECONDS=$((SECONDS - START))"
} > "$OUT/status.txt"

if [ "$RC" -ne 0 ]; then

    echo "FLOW_STATUS=FAILED" >> "$OUT/status.txt"

    exit 1

fi

for FILE in \
    "$RUN/results/final/gds/$TOP.gds" \
    "$RUN/results/final/def/$TOP.def" \
    "$RUN/results/final/sdc/$TOP.sdc" \
    "$RUN/results/final/verilog/gl/$TOP.nl.v" \
    "$RUN/results/final/spef/multicorner/$TOP.nom.spef" \
    "$RUN/reports/metrics.csv" \
    "$RUN/logs/cts/12-cts.log" \
    "$RUN/reports/signoff/30-mca/rcx_nom_sta.checks.rpt" \
    "$RUN/reports/signoff/30-mca/rcx_nom_sta.skew.rpt"

do

    test -s "$FILE"

done

cp "$RUN/config.tcl" \
    "$OUT/effective_config.tcl"

cp "$DESIGN/config.json" \
    "$OUT/input_config.json"

cp "$RUN/reports/metrics.csv" \
    "$OUT/metrics.csv"

cp "$RUN/logs/cts/12-cts.log" \
    "$OUT/cts.log"

cp "$RUN/reports/signoff/30-mca/rcx_nom_sta.checks.rpt" \
    "$OUT/final_checks.rpt"

cp "$RUN/reports/signoff/30-mca/rcx_nom_sta.skew.rpt" \
    "$OUT/final_skew.rpt"

cp "$RUN/reports/signoff/30-mca/rcx_nom_sta.summary.rpt" \
    "$OUT/final_summary.rpt"

grep -F 'MAX_FANOUT_CONSTRAINT) "10"' \
    "$OUT/effective_config.tcl"

grep -F "CTS_SINK_CLUSTERING_SIZE) \"$SIZE\"" \
    "$OUT/effective_config.tcl"

grep -F "groups of up to $SIZE " \
    "$OUT/cts.log"

echo "FLOW_STATUS=COMPLETED" >> "$OUT/status.txt"

cat "$OUT/status.txt"

echo "B03_${CASE}_${ARCH}_FLOW_PASS"
