#!/usr/bin/env bash

set -euo pipefail

WORK="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

source "$WORK/environment/setup_env.sh"

if [ "$#" -eq 0 ]; then
    set -- C0 C1 C2 C3 C4
fi

for CASE in "$@"; do

    echo "======================================"

    echo "20 PERCENT IO SWEEP: $CASE"

    echo "======================================"

    DEST="$WORK/analysis/$CASE"

    EVID="$WORK/evidence/$CASE/ratio_20pct"

    mkdir -p "$EVID"

    cd "$DEST"

    sha256sum -c \
        "$WORK/evidence/$CASE/analysis_inputs.sha256"

    cp "$WORK/reference/a05/run_postroute_sta_original.tcl" \
        scripts/run_postroute_sta.tcl

    cp "$WORK/scripts/sweep_a07_ratio.py" \
        sweep_a07_ratio.py

    python3 sweep_a07_ratio.py \
        2>&1 | tee "$EVID/sweep_execution.log"

    cp sweep_results.csv "$EVID/"

    cp sweep_summary.txt "$EVID/"

    cp -a original_sdc "$EVID/"

    cp -a trial_logs "$EVID/"

    grep -q 'FIFO A: SETUP_AND_HOLD_PASS' \
        "$EVID/sweep_summary.txt"

    grep -q 'FIFO B: SETUP_AND_HOLD_PASS' \
        "$EVID/sweep_summary.txt"

    cp "$WORK/reference/a05/run_postroute_sta.tcl" \
        scripts/run_postroute_sta.tcl

    sha256sum -c \
        "$WORK/evidence/$CASE/analysis_inputs.sha256"

    echo "A07_${CASE}_RATIO_SWEEP_PASS"

done

echo "A07_ALL_SELECTED_RATIO_SWEEPS_PASS"
