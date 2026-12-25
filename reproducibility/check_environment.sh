#!/usr/bin/env bash

set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

cd "$ROOT" || exit 1

source "$ROOT/reproducibility/versions.sh" || exit 1

ERRORS=0
WARNINGS=0

pass_check() {
    echo "[OK] $1"
}

fail_check() {
    echo "[ERROR] $1"
    ERRORS=$((ERRORS + 1))
}

warn_check() {
    echo "[WARNING] $1"
    WARNINGS=$((WARNINGS + 1))
}

echo "=================================================="
echo " FIFO IP - REPRODUCTION ENVIRONMENT CHECK"
echo "=================================================="

echo
echo "1. SYSTEM INFORMATION"

if [[ -f /etc/os-release ]]; then
    source /etc/os-release
    echo "OS: $PRETTY_NAME"
fi

echo "CPU architecture: $(uname -m)"
echo "CPU cores: $(nproc)"

free -h

df -h "$HOME"

if [[ "$(uname -m)" == "x86_64" ]]; then
    pass_check "CPU architecture supported"
else
    fail_check "Reference Docker image requires amd64"
fi

echo
echo "2. BASIC SOFTWARE"

for tool in git python3 iverilog vvp \
    docker sha256sum diff tar gzip
do
    if command -v "$tool" >/dev/null 2>&1; then
        pass_check "$tool"
    else
        fail_check "Missing $tool"
    fi
done

echo
echo "3. OPTIONAL GUI SOFTWARE"

for tool in gtkwave klayout yosys
do
    if command -v "$tool" >/dev/null 2>&1; then
        pass_check "$tool"
    else
        warn_check "Optional tool missing: $tool"
    fi
done

echo
echo "4. DOCKER ENGINE"

if docker info >/dev/null 2>&1; then
    pass_check "Docker Engine is running"

    docker --version
else
    fail_check "Docker Engine unavailable"
fi

echo
echo "5. OPENLANE"

if [[ -x "$OPENLANE_ROOT/flow.tcl" ]]; then
    pass_check "OpenLane flow.tcl"
else
    fail_check "Missing OpenLane flow.tcl"
fi

ACTUAL_OPENLANE="$(
    git -C "$OPENLANE_ROOT" rev-parse HEAD 2>/dev/null || true
)"

echo "Expected: $FIFO_OPENLANE_COMMIT"
echo "Actual  : $ACTUAL_OPENLANE"

if [[ "$ACTUAL_OPENLANE" == "$FIFO_OPENLANE_COMMIT" ]]; then
    pass_check "OpenLane commit matched"
else
    fail_check "OpenLane commit mismatch"
fi

echo
echo "6. DOCKER IMAGE"

ACTUAL_IMAGE_ID="$(
    docker image inspect \
        --format '{{.Id}}' \
        "$FIFO_IMAGE" 2>/dev/null || true
)"

echo "Expected: $FIFO_IMAGE_ID"
echo "Actual  : $ACTUAL_IMAGE_ID"

if [[ "$ACTUAL_IMAGE_ID" == "$FIFO_IMAGE_ID" ]]; then
    pass_check "Docker image ID matched"
else
    fail_check "Docker image missing or different"
fi

echo
echo "7. SKY130A PDK"

if [[ -d "$FIFO_PDK" ]]; then

    pass_check "SKY130A directory found"

    REAL_PDK="$(readlink -f "$FIFO_PDK")"

    ACTUAL_PDK="$(basename "$(dirname "$REAL_PDK")")"

    echo "Expected: $FIFO_PDK_COMMIT"
    echo "Actual  : $ACTUAL_PDK"

    if [[ "$ACTUAL_PDK" == "$FIFO_PDK_COMMIT" ]]; then
        pass_check "PDK revision matched"
    else
        fail_check "PDK revision mismatch"
    fi

else
    fail_check "SKY130A PDK not found"
fi

echo
echo "8. TECHNOLOGY FILES"

PDK_FILES=(
"libs.tech/openlane/config.tcl"
"libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib"
"libs.ref/sky130_fd_sc_hd/lef/sky130_fd_sc_hd.lef"
"libs.ref/sky130_fd_sc_hd/techlef/sky130_fd_sc_hd__nom.tlef"
"libs.ref/sky130_fd_sc_hd/verilog/primitives.v"
"libs.ref/sky130_fd_sc_hd/verilog/sky130_fd_sc_hd.v"
"libs.ref/sky130_fd_sc_hd/lef/sky130_ef_sc_hd.lef"
)

for file in "${PDK_FILES[@]}"
do
    if [[ -s "$FIFO_PDK/$file" ]]; then
        pass_check "$file"
    else
        fail_check "Missing $file"
    fi
done

echo
echo "9. PROJECT INPUT FILES"

FILES=(
"rtl/sync_fifo_count.v"
"rtl/sync_fifo_pointer.v"
"tb/tb_sync_fifo_count.sv"
"tb/tb_sync_fifo_pointer.sv"
"tb/tb_fifo_equivalence.sv"
"tb/tb_fifo_power.sv"
"openlane/sync_fifo_count_phys/config.json"
"openlane/sync_fifo_pointer_phys/config.json"
"demo/run_demo_verification.sh"
"scripts/run_sim_a.sh"
"scripts/run_sim_b.sh"
"scripts/run_t16_parameter_matrix.py"
"scripts/run_t17_equivalence_matrix.py"
"scripts/run_rtl2gds_ab.sh"
"scripts/run_fifo_openlane.sh"
"scripts/collect_physical_a.py"
"scripts/collect_physical_b.py"
"scripts/run_postroute_sta.sh"
"scripts/run_postroute_sta.tcl"
"scripts/run_power_streaming.sh"
"scripts/run_power_analysis.sh"
"scripts/analyze_power_streaming.tcl"
"scripts/check_reproduced_results.py"
)

for file in "${FILES[@]}"
do
    if [[ -s "$file" ]]; then
        pass_check "$file"
    else
        fail_check "Missing $file"
    fi
done

echo
echo "10. GIT REPOSITORY"

if git rev-parse --verify HEAD >/dev/null 2>&1; then
    pass_check "Git repository detected"
    git log -1 --oneline
else
    fail_check "Please clone the GitHub repository"
fi

echo
echo "11. CIEL PDK MANAGER"

if command -v ciel >/dev/null 2>&1; then
    pass_check "Ciel available"
elif [[ -x "$FIFO_TOOLS/venv/bin/ciel" ]]; then
    pass_check "Ciel available in virtual environment"
else
    warn_check "Ciel unavailable. Required for new PDK installation."
fi

echo
echo "12. GRAPHICAL DISPLAY"

if [[ -n "${DISPLAY:-}" || -n "${WAYLAND_DISPLAY:-}" ]]; then
    pass_check "Graphical display configured"
else
    warn_check "No graphical display configured"
fi

echo
echo "13. SOURCE CODE INTEGRITY"

if [[ -s reproducibility/input.sha256 ]]; then

    if sha256sum -c reproducibility/input.sha256; then

        pass_check "All reference input files matched"

        echo "SOURCE_INTEGRITY_PASS"

    else

        fail_check "Source file checksum mismatch"

        echo "SOURCE_INTEGRITY_FAIL"

    fi

else

    fail_check "Missing reproducibility/input.sha256"

fi

echo
echo "=================================================="
echo " ENVIRONMENT SUMMARY"
echo "=================================================="

echo "Errors   : $ERRORS"
echo "Warnings : $WARNINGS"

if [[ "$ERRORS" -eq 0 ]]; then
    echo "REPRODUCTION_ENVIRONMENT_PASS"
else
    echo "REPRODUCTION_ENVIRONMENT_FAIL"
    exit 1
fi
