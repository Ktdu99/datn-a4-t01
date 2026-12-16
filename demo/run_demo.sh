#!/usr/bin/env bash

# ============================================================
# GRADUATION PROJECT A4-T01
# SYNCHRONOUS FIFO IP - RTL TO GDSII
# DEMONSTRATION PROGRAM V2.0
# ============================================================

set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)" || exit 1
cd "$ROOT" || exit 1

LOG_ROOT="$HOME/fifo-demo-logs"

mkdir -p "$LOG_ROOT" || exit 1

SESSION="$(mktemp -d \
    "$LOG_ROOT/$(date +%Y%m%d_%H%M%S)_XXXXXX")" || exit 1

LOG_FILE="$SESSION/demo.log"

touch "$LOG_FILE" || exit 1

if [[ -t 1 && -z "${NO_COLOR:-}" ]]; then
    GREEN=$'\033[1;32m'
    RED=$'\033[1;31m'
    YELLOW=$'\033[1;33m'
    CYAN=$'\033[1;36m'
    RESET=$'\033[0m'
else
    GREEN=""
    RED=""
    YELLOW=""
    CYAN=""
    RESET=""
fi

exec > >(tee -a "$LOG_FILE") 2>&1

line() {
    echo "============================================================"
}

success() {
    printf '%s[PASS] %s%s\n' "$GREEN" "$1" "$RESET"
}

failure() {
    printf '%s[FAIL] %s%s\n' "$RED" "$1" "$RESET"
}

warning() {
    printf '%s[WARNING] %s%s\n' "$YELLOW" "$1" "$RESET"
}

title() {
    echo
    line
    printf '%s%s%s\n' "$CYAN" "$1" "$RESET"
    line
}

show_header() {
    echo
    line
    echo "             GRADUATION PROJECT A4-T01"
    echo "              SYNCHRONOUS FIFO IP"
    echo "          RTL TO GDSII - OPEN SOURCE EDA"
    echo "              DEMONSTRATION V2.0"
    line
    echo "Student      : Khong Thi Dung"
    echo "Student ID   : 21012374"
    echo "Supervisor   : ThS. Dinh Van Nam"
    echo "Technology   : SKY130A"
    echo "Library      : sky130_fd_sc_hd"
    echo "FIFO         : 16 words x 8 bits"
    echo "Clock        : 50 MHz / 20 ns"
    echo "Architecture : Count / Extended pointer"
    echo "Log          : $LOG_FILE"
    line
}

show_menu() {
    show_header

    echo
    echo " BASIC DEMONSTRATION"
    echo
    echo "  1. Check environment"
    echo "  2. Functional verification A/B [LIVE]"
    echo "  3. Waveform - GTKWave [SAVED]"
    echo "  4. Layout FIFO A [SAVED]"
    echo "  5. Layout FIFO B [SAVED]"
    echo "  6. Open both layouts A/B [SAVED]"
    echo "  7. PPA comparison [REPORT]"
    echo "  8. Backup demonstration"
    echo "  9. Automatic quick checks"
    echo
    echo " EXTENDED DEMONSTRATION"
    echo
    echo " 10. Project information and specification"
    echo " 11. Architecture A/B comparison"
    echo " 12. T16 parameter verification [LIVE]"
    echo " 13. T17 equivalence verification [LIVE]"
    echo " 14. Physical verification and STA [REPORT]"
    echo " 15. Automatic extended checks"
    echo
    echo "  0. Exit"
    echo
    line
}

project_info() {
    title "PROJECT INFORMATION"

    cat <<'INFO'
Project:
Design and Evaluation of a Digital FIFO IP
from RTL to GDSII Using an Open-Source EDA Flow.

OBJECTIVES
------------------------------------------------------------
1. Design two synchronous FIFO architectures.
2. Verify functional correctness.
3. Verify parameterized configurations.
4. Compare architecture A and architecture B.
5. Implement the FIFO using an ASIC design flow.
6. Evaluate power, performance and area.

DESIGN SPECIFICATION
------------------------------------------------------------
FIFO type       : Synchronous FIFO
DATA_WIDTH      : 8 bits
DEPTH           : 16 words
Storage         : 128 bits
Clock frequency : 50 MHz
Clock period    : 20 ns
Clock edge      : Rising edge
Reset           : Active-low synchronous reset
Read output     : Registered

INTERFACE
------------------------------------------------------------
clk             : System clock
rst_n           : Active-low reset
wr_en           : Write request
rd_en           : Read request
wr_data         : Input data
rd_data         : Output data
full            : FIFO full
empty           : FIFO empty
overflow        : Invalid write request
underflow       : Invalid read request

OPERATION RULES
------------------------------------------------------------
Write accepted  : wr_en && !full
Read accepted   : rd_en && !empty

Both requests at FULL:
- Read accepted.
- Write rejected.
- Overflow asserted.

Both requests at EMPTY:
- Write accepted.
- Read rejected.
- Underflow asserted.

Both requests in normal state:
- Read and write accepted.
- Occupancy remains unchanged.

RTL TO GDSII FLOW
------------------------------------------------------------
RTL design
Functional verification
Logic synthesis
Floorplanning
Placement
Clock tree synthesis
Routing
Static timing analysis
Physical verification
GDSII generation
PPA evaluation
INFO
}

architecture_info() {
    title "ARCHITECTURE A/B COMPARISON"

    cat <<'INFO'
ARCHITECTURE A - COUNT-BASED FIFO
------------------------------------------------------------
RTL file       : rtl/sync_fifo_count.v
Top module     : sync_fifo_count
Write pointer  : 4 bits
Read pointer   : 4 bits
Data counter   : 5 bits

EMPTY condition:
data_count == 0

FULL condition:
data_count == DEPTH

The occupancy counter tracks the number
of valid words stored in the FIFO.

ARCHITECTURE B - EXTENDED-POINTER FIFO
------------------------------------------------------------
RTL file       : rtl/sync_fifo_pointer.v
Top module     : sync_fifo_pointer
Write pointer  : 5 bits
Read pointer   : 5 bits
Extra bit      : Wrap-around phase

EMPTY condition:
Write pointer equals read pointer.

FULL condition:
Address bits are equal and phase bits differ.

COMPARISON
------------------------------------------------------------
Metric                        A             B
------------------------------------------------------------
Storage bits                 128           128
Write pointer bits             4             5
Read pointer bits              4             5
Occupancy counter bits         5             0
Pointer and counter bits      13            10
------------------------------------------------------------

Both architectures use identical external
interfaces and FIFO operation rules.

The comparison evaluates the impact of
different occupancy-control mechanisms.

Use option 7 for measured PPA results.
INFO
}

check_environment() {
    title "ENVIRONMENT CHECK"

    bash demo/check_environment.sh || return 1

    local item

    for item in \
        demo/run_demo_verification.sh \
        demo/run_demo_waveform.sh \
        demo/run_demo_layout.sh \
        demo/run_demo_backup.sh \
        demo/run_demo_ppa.py \
        scripts/run_t16_parameter_matrix.py \
        scripts/run_t17_equivalence_matrix.py \
        results/ppa_root_cause/cell_and_timing_comparison.md \
        results/power_summary/A_power.txt \
        results/power_summary/B_power.txt \
        results/physical_a/PHYS_A_50MHZ/key_metrics.txt \
        results/physical_b/PHYS_B_50MHZ/key_metrics.txt
    do
        if [[ ! -s "$item" ]]; then
            failure "Missing file: $item"
            return 1
        fi

        echo "[OK] $item"
    done

    echo
    echo "Optional physical design environment"

    if command -v docker >/dev/null 2>&1; then
        docker --version
    else
        warning "Docker is unavailable."
    fi

    if [[ -f "$HOME/OpenLane/flow.tcl" ]]; then
        echo "[OK] OpenLane flow.tcl found"
    else
        warning "OpenLane flow.tcl not found."
    fi

    if [[ -d "$HOME/.ciel/sky130A" ]]; then
        echo "[OK] SKY130A directory found"
    else
        warning "SKY130A directory not found."
    fi

    echo
    echo "Docker and PDK checks are informational."
    echo "Physical implementation is not run here."

    success "DEMO_ENVIRONMENT_PASS"
}

functional_verification() {
    title "LIVE FUNCTIONAL VERIFICATION A/B"

    echo "Input seed    : 1"
    echo "Random cycles : 300"
    echo "Mode          : Fresh simulation"
    echo

    SEED=1 RANDOM_CYCLES=300 \
        bash demo/run_demo_verification.sh
}

run_matrix() {
    local test="$1"
    local script
    local marker
    local work

    case "$test" in
        T16)
            script="scripts/run_t16_parameter_matrix.py"
            marker="T16_PARAMETER_MATRIX_PASS"
            ;;
        T17)
            script="scripts/run_t17_equivalence_matrix.py"
            marker="T17_EQUIVALENCE_MATRIX_PASS"
            ;;
        *)
            return 1
            ;;
    esac

    title "$test - LIVE VERIFICATION"

    work="$(mktemp -d "$SESSION/${test}_XXXXXX")" \
        || return 1

    echo "Working directory: $work"
    echo "Source: current RTL and testbench files"
    echo "Random cycles per test: 2000"
    echo "Seeds: 1 and 20260924"
    echo

    mkdir -p "$work/rtl" "$work/tb" "$work/scripts" \
        || return 1

    cp rtl/sync_fifo_count.v \
       rtl/sync_fifo_pointer.v \
       "$work/rtl/" || return 1

    cp tb/tb_sync_fifo_count.sv \
       tb/tb_sync_fifo_pointer.sv \
       tb/tb_fifo_equivalence.sv \
       "$work/tb/" || return 1

    cp "$script" "$work/scripts/" || return 1

    git init -q "$work" || return 1

    (
        cd "$work" || exit 1

        sha256sum rtl/*.v tb/*.sv scripts/*.py \
            > source_hashes.txt || exit 1

        python3 "$script" 2>&1 | tee matrix.log \
            || exit 1

        grep -Fq "$marker" matrix.log || exit 1

        sha256sum -c source_hashes.txt || exit 1
    ) || {
        failure "$test verification failed"
        echo "Review: $work/matrix.log"
        return 1
    }

    echo
    success "$marker"
    echo "Generated evidence: $work/results/"
}

open_gui() {
    local mode="$1"
    local logfile
    local pid

    if [[ -z "${DISPLAY:-}" &&
          -z "${WAYLAND_DISPLAY:-}" ]]; then

        warning "Graphical display unavailable."
        echo "Use option 8 for backup evidence."
        return 1
    fi

    logfile="$(mktemp "$SESSION/${mode}_XXXXXX.log")" \
        || return 1

    case "$mode" in
        waveform)
            bash demo/run_demo_waveform.sh \
                > "$logfile" 2>&1 < /dev/null &
            ;;

        A|B)
            bash demo/run_demo_layout.sh "$mode" \
                > "$logfile" 2>&1 < /dev/null &
            ;;

        *)
            return 1
            ;;
    esac

    pid=$!

    sleep 1

    if ! kill -0 "$pid" 2>/dev/null; then
        if ! wait "$pid"; then
            failure "Cannot launch $mode"
            cat "$logfile"
            return 1
        fi
    fi

    echo "GUI launch requested: $mode"
    echo "GUI log: $logfile"
    echo "Check the graphical window manually."
}

show_ppa() {
    title "PPA COMPARISON - SAVED REPORTS"

    echo "Reading existing synthesis, STA and power reports."
    echo "No new physical implementation is performed."
    echo

    python3 demo/run_demo_ppa.py || return 1

    echo
    warning "Review clock fanout violations separately."
}

show_physical() {
    title "PHYSICAL VERIFICATION AND STA"

    local report

    for report in \
        results/physical_summary/physical_comparison.md \
        results/sta_summary/sta_comparison.md
    do
        if [[ ! -s "$report" ]]; then
            failure "Missing report: $report"
            return 1
        fi

        echo
        echo "SOURCE: $report"
        line

        cat "$report" || return 1
    done

    echo
    line
    echo "These are previously generated reports."
    echo "DRC, LVS and STA are not rerun here."
    warning "Each design has 6 reported clock fanout violations."
}

quick_checks() {
    title "AUTOMATIC QUICK CHECKS"

    check_environment || return 1
    functional_verification || return 1
    show_ppa || return 1

    echo
    success "AUTOMATIC_CHECKS_PASS"
}

extended_checks() {
    title "AUTOMATIC EXTENDED CHECKS"

    check_environment || return 1
    functional_verification || return 1
    run_matrix T16 || return 1
    run_matrix T17 || return 1
    show_ppa || return 1
    show_physical || return 1

    echo
    line
    success "EXTENDED_CHECKS_PASS"

    echo "Live functional verification completed."
    echo "T16 and T17 matrices completed."
    echo "Stored PPA and physical reports displayed."
    echo "No new GDSII generation was performed."

    line
}

execute_option() {
    case "$1" in
        1) check_environment ;;
        2) functional_verification ;;
        3) open_gui waveform ;;
        4) open_gui A ;;
        5) open_gui B ;;
        6)
            open_gui A && open_gui B
            ;;
        7) show_ppa ;;
        8) bash demo/run_demo_backup.sh ;;
        9) quick_checks ;;
        10) project_info ;;
        11) architecture_info ;;
        12) run_matrix T16 ;;
        13) run_matrix T17 ;;
        14) show_physical ;;
        15) extended_checks ;;
        *)
            failure "Invalid option."
            return 1
            ;;
    esac
}

run_option() {
    local choice="$1"
    local start
    local elapsed
    local status

    start=$SECONDS

    echo
    echo "Selected option: $choice"
    echo "Started: $(date '+%Y-%m-%d %H:%M:%S')"

    execute_option "$choice"

    status=$?
    elapsed=$((SECONDS - start))

    echo
    line

    if [[ "$status" -eq 0 ]]; then
        echo "Command completed."
    else
        failure "Option $choice failed."

        if [[ "$choice" == "9" ]]; then
            echo "AUTOMATIC_CHECKS_FAIL"
        fi

        if [[ "$choice" == "15" ]]; then
            echo "EXTENDED_CHECKS_FAIL"
        fi

        echo "Review the log or use option 8."
    fi

    echo "Elapsed time: $elapsed seconds"
    echo "Session log: $LOG_FILE"
    line

    return "$status"
}

echo "Session started: $(date)"
echo "Project directory: $ROOT"
echo "Session directory: $SESSION"

git rev-parse HEAD 2>/dev/null || true

git status --short -- rtl/ tb/ scripts/ demo/ \
    2>/dev/null || true

# Non-interactive command line mode

if [[ $# -gt 0 ]]; then
    case "$1" in
        --quick) run_option 9 ;;
        --full) run_option 15 ;;
        --t16) run_option 12 ;;
        --t17) run_option 13 ;;
        --ppa) run_option 7 ;;
        --physical) run_option 14 ;;
        *)
            echo "Usage:"
            echo "bash demo/run_demo.sh"
            echo "bash demo/run_demo.sh --quick"
            echo "bash demo/run_demo.sh --full"
            echo "bash demo/run_demo.sh --t16"
            echo "bash demo/run_demo.sh --t17"
            echo "bash demo/run_demo.sh --ppa"
            echo "bash demo/run_demo.sh --physical"
            exit 2
            ;;
    esac

    exit $?
fi

# Interactive menu

while true
do
    show_menu

    read -rp "Select option [0-15]: " choice || break

    if [[ "$choice" == "0" ]]; then
        break
    fi

    run_option "$choice"

    echo
    read -rp "Press ENTER to return to menu..." || break
done

echo
echo "Demo finished."
echo "Saved log: $LOG_FILE"

exit 0
