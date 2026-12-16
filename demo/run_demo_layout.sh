#!/usr/bin/env bash

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

GDS_A="results/physical_a/PHYS_A_50MHZ/final/gds/sync_fifo_count.gds"

GDS_B="results/physical_b/PHYS_B_50MHZ/final/gds/sync_fifo_pointer.gds"

echo "========================================"
echo " FIFO IP - GDSII LAYOUT DEMO"
echo "========================================"

echo "Technology : SKY130A"
echo "Library    : sky130_fd_sc_hd"
echo "Clock      : 50 MHz"
echo "FIFO       : 16 x 8"

case "${1:-}" in
   AB|ab)
        echo "Opening both FIFO A and FIFO B..."

        bash "$ROOT/demo/run_demo_layout.sh" A &
        bash "$ROOT/demo/run_demo_layout.sh" B &

        exit 0
        ;;
    A|a)
        FILE="$GDS_A"
        TOP="sync_fifo_count"
        BACKUP="demo/screenshots/02_klayout_fifo_a.png"
        ;;
    B|b)
        FILE="$GDS_B"
        TOP="sync_fifo_pointer"
        BACKUP="demo/screenshots/03_klayout_fifo_b.png"
        ;;
    *)
        echo "Usage: bash demo/run_demo_layout.sh A"
        echo "Usage: bash demo/run_demo_layout.sh B"
        exit 1
        ;;
esac

if ! command -v klayout >/dev/null 2>&1; then
    echo "[ERROR] KLayout is not installed"
    echo "Backup: $BACKUP"
    exit 1
fi

if [[ ! -s "$FILE" ]]; then
    echo "[ERROR] GDSII file not found"
    echo "Backup: $BACKUP"
    exit 1
fi

echo
echo "Top cell: $TOP"
echo "GDSII: $FILE"
echo "Opening KLayout..."

klayout "$FILE"
