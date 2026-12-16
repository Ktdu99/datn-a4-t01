#!/usr/bin/env bash

# ============================================================
# GRADUATION PROJECT A4-T01
# FIFO IP - BACKUP DEMONSTRATION V2.0
# ============================================================

set -u

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT" || exit 1

LOG="results/verification_t17/matrix_20261023_163641_700949/W8_D16/seed_1/simulation.txt"

IMG_WAVE="demo/screenshots/01_gtkwave_fifo_ab.png"
IMG_A="demo/screenshots/02_klayout_fifo_a.png"
IMG_B="demo/screenshots/03_klayout_fifo_b.png"

PPA="results/ppa_summary/ppa_comparison.md"
PHYSICAL="results/physical_summary/physical_comparison.md"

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

line() {
    echo "============================================================"
}

success() {
    printf '%s[OK] %s%s\n' "$GREEN" "$1" "$RESET"
}

failure() {
    printf '%s[ERROR] %s%s\n' "$RED" "$1" "$RESET"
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

show_menu() {
    echo
    line
    echo "              GRADUATION PROJECT A4-T01"
    echo "          SYNCHRONOUS FIFO IP - BACKUP MODE"
    echo "                   VERSION 2.0"
    line

    echo "Student      : Khong Thi Dung"
    echo "Student ID   : 21012374"
    echo "Technology   : SKY130A"
    echo "Library      : sky130_fd_sc_hd"
    echo "FIFO         : 16 words x 8 bits"
    echo "Clock        : 50 MHz"

    line

    warning "Using previously saved evidence."
    warning "No new simulation is performed."

    echo
    echo " VERIFICATION"
    echo
    echo " 1. Verification log - T17"
    echo
    echo " WAVEFORM AND LAYOUT"
    echo
    echo " 2. Waveform screenshot - GTKWave"
    echo " 3. FIFO A layout - Count based"
    echo " 4. FIFO B layout - Extended pointer"
    echo " 7. Open all screenshots"
    echo
    echo " DESIGN REPORTS"
    echo
    echo " 5. PPA comparison"
    echo " 6. Physical verification - DRC/LVS"
    echo
    echo " 0. Return to main menu"
    echo

    line
}

check_file() {
    local file="$1"

    if [[ ! -s "$file" ]]; then
        failure "Missing or empty file: $file"
        return 1
    fi

    if [[ ! -r "$file" ]]; then
        failure "Cannot read file: $file"
        return 1
    fi

    return 0
}

show_report() {
    local file="$1"

    check_file "$file" || return 1

    echo
    echo "Source: $file"
    line
    echo

    if cat "$file"; then
        echo
        line
        success "Report displayed successfully."
    else
        failure "Unable to display report."
        return 1
    fi
}

open_image() {
    local file="$1"
    local winpath

    check_file "$file" || return 1

    echo
    echo "Image: $file"

    if command -v explorer.exe >/dev/null 2>&1 &&
       command -v wslpath >/dev/null 2>&1; then

        winpath="$(wslpath -w "$ROOT/$file")" || return 1

        explorer.exe "$winpath" </dev/null &

        success "Image launch requested using Windows."

    elif command -v xdg-open >/dev/null 2>&1; then

        xdg-open "$file" </dev/null &

        success "Image launch requested using Ubuntu."

    else

        warning "No graphical image viewer found."

        echo "Open manually:"
        echo "$ROOT/$file"

        return 1
    fi
}

show_verification() {
    title "T17 - FUNCTIONAL EQUIVALENCE VERIFICATION"

    echo "Architecture A : Count-based FIFO"
    echo "Architecture B : Extended-pointer FIFO"
    echo "DATA_WIDTH     : 8 bits"
    echo "DEPTH          : 16"
    echo "SEED           : 1"
    echo "Mode           : Saved verification log"

    show_report "$LOG" || return 1

    if grep -q "T17_EQUIVALENCE_PASS" "$LOG" &&
       grep -Eq '^T17_ERRORS=0[[:space:]]*$' "$LOG"; then

        success "Saved T17 verification passed."
    else
        failure "Verification result could not be confirmed."
        return 1
    fi
}

show_waveform() {
    title "GTKWAVE - FIFO A/B WAVEFORM"

    echo "Important waveform markers:"
    echo
    echo "450 ns : FULL - Read accepted"
    echo "470 ns : Simultaneous read and write"
    echo "950 ns : EMPTY - Write accepted"
    echo

    open_image "$IMG_WAVE"
}

show_layout_a() {
    title "FIFO A - COUNT-BASED ARCHITECTURE"

    echo "Top cell   : sync_fifo_count"
    echo "Technology : SKY130A"
    echo "Clock      : 50 MHz"
    echo

    open_image "$IMG_A"
}

show_layout_b() {
    title "FIFO B - EXTENDED-POINTER ARCHITECTURE"

    echo "Top cell   : sync_fifo_pointer"
    echo "Technology : SKY130A"
    echo "Clock      : 50 MHz"
    echo

    open_image "$IMG_B"
}

show_ppa() {
    title "POWER - PERFORMANCE - AREA COMPARISON"

    echo "Architecture A : Count-based FIFO"
    echo "Architecture B : Extended-pointer FIFO"
    echo "Mode           : Saved PPA report"

    show_report "$PPA"
}

show_physical() {
    title "PHYSICAL VERIFICATION - DRC/LVS"

    echo "Mode: Saved physical verification report"

    show_report "$PHYSICAL" || return 1

    echo
    warning "Both designs have 6 reported clock fanout violations."
}

open_all_images() {
    title "OPEN ALL BACKUP SCREENSHOTS"

    local errors=0

    echo "Opening waveform screenshot..."
    open_image "$IMG_WAVE" || errors=$((errors + 1))

    sleep 1

    echo
    echo "Opening FIFO A layout..."
    open_image "$IMG_A" || errors=$((errors + 1))

    sleep 1

    echo
    echo "Opening FIFO B layout..."
    open_image "$IMG_B" || errors=$((errors + 1))

    echo
    line

    if [[ "$errors" -eq 0 ]]; then
        success "All three image launch requests submitted."
        echo "Please check the graphical windows."
    else
        failure "Failed image requests: $errors"
        return 1
    fi
}

execute_backup_option() {
    case "$1" in

        1)
            show_verification
            ;;

        2)
            show_waveform
            ;;

        3)
            show_layout_a
            ;;

        4)
            show_layout_b
            ;;

        5)
            show_ppa
            ;;

        6)
            show_physical
            ;;

        7)
            open_all_images
            ;;

        *)
            failure "Invalid option. Please select 0-7."
            return 1
            ;;
    esac
}

# ============================================================
# BACKUP MENU LOOP
# ============================================================

while true
do
    show_menu

    read -rp "Select backup option [0-7]: " choice || exit 0

    if [[ "$choice" == "0" ]]; then
        echo
        line
        echo "Returning to main menu..."
        line
        exit 0
    fi

    start=$SECONDS

    echo
    echo "Selected backup option: $choice"
    echo "Started: $(date '+%Y-%m-%d %H:%M:%S')"

    execute_backup_option "$choice"

    status=$?

    elapsed=$((SECONDS - start))

    echo
    line

    if [[ "$status" -eq 0 ]]; then
        success "Backup command completed."
    else
        warning "Please review the message above."
    fi

    echo "Elapsed time: $elapsed seconds"

    line
    echo

    read -rp "Press ENTER to return to BACKUP MENU..." || exit 0

done
