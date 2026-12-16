#!/usr/bin/env bash

set -u

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT" || exit 1

LOG="results/verification_t17/matrix_20261023_163641_700949/W8_D16/seed_1/simulation.txt"

IMG_WAVE="demo/screenshots/01_gtkwave_fifo_ab.png"
IMG_A="demo/screenshots/02_klayout_fifo_a.png"
IMG_B="demo/screenshots/03_klayout_fifo_b.png"

open_image() {
    local file="$1"

    if [[ ! -s "$file" ]]; then
        echo "[ERROR] Missing file: $file"
        return 1
    fi

    if command -v explorer.exe >/dev/null 2>&1 &&
       command -v wslpath >/dev/null 2>&1; then
        explorer.exe "$(wslpath -w "$ROOT/$file")" &
    elif command -v xdg-open >/dev/null 2>&1; then
        xdg-open "$file" &
    else
        echo "Open manually: $ROOT/$file"
    fi
}

echo "========================================"
echo " FIFO IP - BACKUP DEMONSTRATION"
echo "========================================"
echo "Using previously saved evidence"
echo "No new simulation is performed"
echo

echo "1. Verification log"
echo "2. Waveform screenshot"
echo "3. FIFO A layout screenshot"
echo "4. FIFO B layout screenshot"
echo "5. PPA comparison"
echo "6. Physical verification"
echo "7. Open all screenshots"
echo "0. Return"

read -rp "Select option: " choice || exit 0

case "$choice" in
    1)
        cat "$LOG"
        ;;
    2)
        open_image "$IMG_WAVE"
        ;;
    3)
        open_image "$IMG_A"
        ;;
    4)
        open_image "$IMG_B"
        ;;
    5)
        cat results/ppa_summary/ppa_comparison.md
        ;;
    6)
        cat results/physical_summary/physical_comparison.md
        ;;
    7)
        open_image "$IMG_WAVE"
        open_image "$IMG_A"
        open_image "$IMG_B"
        ;;
    0)
        exit 0
        ;;
    *)
        echo "Invalid option"
        exit 1
        ;;
esac
