#!/usr/bin/env bash

set -Eeuo pipefail

echo "=============================================="
echo " FIFO IP - GUI TOOL INSTALLATION"
echo "=============================================="

sudo apt-get update

sudo apt-get install -y \
    gtkwave \
    klayout \
    yosys \
    xdg-utils

ERRORS=0

for tool in gtkwave klayout yosys xdg-open
do
    if command -v "$tool" >/dev/null 2>&1; then
        echo "[OK] $tool"
    else
        echo "[MISSING] $tool"
        ERRORS=$((ERRORS + 1))
    fi
done

echo
echo "Checking graphical display..."

if [[ -n "${DISPLAY:-}" || -n "${WAYLAND_DISPLAY:-}" ]]; then
    echo "[OK] Graphical display configured."
else
    echo "[WARNING] No graphical display detected."
    echo "RTL verification can still be performed."
    echo "Physical implementation can still be performed."
    echo "GUI visualization requires display support."
fi

echo

if [[ "$ERRORS" -eq 0 ]]; then
    echo "GUI_TOOLS_INSTALLATION_PASS"
else
    echo "GUI_TOOLS_INSTALLATION_FAIL"
    exit 1
fi
