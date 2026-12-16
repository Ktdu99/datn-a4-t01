#!/usr/bin/env bash

set -u

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT" || exit 1

ERRORS=0

echo "========================================"
echo " FIFO IP - ENVIRONMENT CHECK"
echo "========================================"

echo
echo "1. Checking software..."

for tool in iverilog vvp gtkwave klayout yosys python3 git
do
    if command -v "$tool" >/dev/null 2>&1; then
        echo "[OK] $tool"
    else
        echo "[MISSING] $tool"
        ERRORS=$((ERRORS + 1))
    fi
done

echo
echo "2. Checking project files..."

FILES=(
"rtl/sync_fifo_count.v"
"rtl/sync_fifo_pointer.v"
"tb/tb_sync_fifo_count.sv"
"tb/tb_sync_fifo_pointer.sv"
"tb/tb_fifo_equivalence.sv"
"scripts/run_sim_a.sh"
"scripts/run_sim_b.sh"
"demo/run_demo_verification.sh"
"demo/fifo_t17_w8_d16.gtkw"
"results/verification_t17/matrix_20261023_163641_700949/W8_D16/seed_1/t17.vcd"
"results/verification_t17/matrix_20261023_163641_700949/W8_D16/seed_1/simulation.txt"
"results/physical_a/PHYS_A_50MHZ/final/gds/sync_fifo_count.gds"
"results/physical_b/PHYS_B_50MHZ/final/gds/sync_fifo_pointer.gds"
"results/ppa_summary/ppa_comparison.md"
"results/power_summary/power_comparison.md"
"results/sta_summary/sta_comparison.md"
"results/physical_summary/physical_comparison.md"
"demo/screenshots/01_gtkwave_fifo_ab.png"
"demo/screenshots/02_klayout_fifo_a.png"
"demo/screenshots/03_klayout_fifo_b.png"
)

for file in "${FILES[@]}"
do
    if [[ -s "$file" ]]; then
        echo "[OK] $file"
    else
        echo "[MISSING] $file"
        ERRORS=$((ERRORS + 1))
    fi
done

echo
echo "3. Checking graphical environment..."

if [[ -n "${DISPLAY:-}" || -n "${WAYLAND_DISPLAY:-}" ]]; then
    echo "[OK] Graphical display configured"
else
    echo "[WARNING] No graphical display detected"
    echo "Use backup screenshots if necessary."
fi

echo
echo "========================================"

if [[ "$ERRORS" -eq 0 ]]; then
    echo "ENVIRONMENT_CHECK_PASS"
else
    echo "ENVIRONMENT_CHECK_FAIL"
    echo "Missing items: $ERRORS"
    exit 1
fi
