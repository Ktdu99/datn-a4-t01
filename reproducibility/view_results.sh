#!/usr/bin/env bash

set -Eeuo pipefail

LATEST="$HOME/fifo_latest_full_reproduction.txt"

echo "=================================================="
echo " FIFO IP - VIEW REPRODUCED GDSII LAYOUTS"
echo "=================================================="

if [[ ! -s "$LATEST" ]]; then

    echo "[ERROR] No reproduction directory found."
    echo "Run bash fifo.sh full first."
    exit 1

fi

RUN_DIR="$(cat "$LATEST")"

echo "Latest reproduction:"
echo "$RUN_DIR"

if [[ ! -d "$RUN_DIR" ]]; then

    echo "[ERROR] Reproduction directory does not exist."
    exit 1

fi

A_PATH="$RUN_DIR/environment/latest_output_A.txt"

B_PATH="$RUN_DIR/environment/latest_output_B.txt"

REPORT="$RUN_DIR/reproduction_summary/REPRODUCTION_RESULTS.md"

LOG="$RUN_DIR/logs/full_reproduction.log"

if [[ ! -s "$A_PATH" || ! -s "$B_PATH" ]]; then

    echo "[ERROR] Missing physical output paths."
    echo "Check whether both architectures completed."
    exit 1

fi

OUTPUT_A="$(cat "$A_PATH")"
OUTPUT_B="$(cat "$B_PATH")"

GDS_A="$OUTPUT_A/final/gds/sync_fifo_count.gds"

GDS_B="$OUTPUT_B/final/gds/sync_fifo_pointer.gds"

echo
echo "Architecture A: Count-based FIFO"
echo "$GDS_A"

echo
echo "Architecture B: Extended-pointer FIFO"
echo "$GDS_B"

for file in "$GDS_A" "$GDS_B"
do
    if [[ -s "$file" ]]; then
        echo "[OK] $file"
    else
        echo "[ERROR] Missing GDSII: $file"
        exit 1
    fi
done

echo
echo "GDSII FILE INFORMATION"

ls -lh "$GDS_A" "$GDS_B"

echo
echo "SHA256 CHECKSUM"

sha256sum "$GDS_A" "$GDS_B"

echo
echo "REPRODUCTION STATUS"

if [[ -s "$LOG" ]] &&
   grep -q '^FULL_RTL_TO_GDSII_REPRODUCTION_PASS$' "$LOG"
then
    echo "FULL_REPRODUCTION_CONFIRMED"
else
    echo "[WARNING] Full reproduction PASS not confirmed."
fi

if [[ -s "$REPORT" ]]; then
    echo "Comparison report:"
    echo "$REPORT"
else
    echo "[WARNING] Comparison report unavailable."
fi

if ! command -v klayout >/dev/null 2>&1; then

    echo "[ERROR] KLayout is not installed."
    echo "Run bash fifo.sh gui"
    exit 1

fi

if [[ -z "${DISPLAY:-}" &&
      -z "${WAYLAND_DISPLAY:-}" ]]; then

    echo "[WARNING] No graphical display available."
    echo "GDSII files are available at the paths above."
    exit 1

fi

echo
echo "Opening both layouts..."

klayout "$GDS_A" &
PID_A=$!

klayout "$GDS_B" &
PID_B=$!

echo "KLayout A PID: $PID_A"
echo "KLayout B PID: $PID_B"

echo
echo "Close both windows to finish."

STATUS=0

wait "$PID_A" || STATUS=1

wait "$PID_B" || STATUS=1

if [[ "$STATUS" -eq 0 ]]; then
    echo "LAYOUT_VIEW_COMPLETED"
else
    echo "LAYOUT_VIEW_FAILED"
    exit 1
fi
