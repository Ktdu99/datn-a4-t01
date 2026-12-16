#!/usr/bin/env bash

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

VCD="results/verification_t17/matrix_20261023_163641_700949/W8_D16/seed_1/t17.vcd"

GTKW="demo/fifo_t17_w8_d16.gtkw"

echo "========================================"
echo " FIFO A/B - WAVEFORM DEMONSTRATION"
echo "========================================"

echo "DATA_WIDTH = 8"
echo "DEPTH      = 16"
echo "CLOCK      = 50 MHz"
echo "PERIOD     = 20 ns"
echo "TEST       = T17"
echo "SEED       = 1"

echo
echo "Important waveform markers:"
echo "450 ns : FIFO FULL - Read only"
echo "470 ns : Simultaneous read and write"
echo "950 ns : FIFO EMPTY - Write only"

if ! command -v gtkwave >/dev/null 2>&1; then
    echo "[ERROR] GTKWave is not installed"
    echo "Backup: demo/screenshots/01_gtkwave_fifo_ab.png"
    exit 1
fi

if [[ ! -s "$VCD" || ! -s "$GTKW" ]]; then
    echo "[ERROR] Missing VCD or GTKW file"
    echo "Backup: demo/screenshots/01_gtkwave_fifo_ab.png"
    exit 1
fi

echo
echo "Opening GTKWave..."

gtkwave "$VCD" "$GTKW"
