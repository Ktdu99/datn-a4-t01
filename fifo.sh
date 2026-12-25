#!/usr/bin/env bash

set -Eeuo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

cd "$ROOT"

source "$ROOT/reproducibility/versions.sh"

LOG_DIR="$HOME/fifo-reproduction-logs"

mkdir -p "$LOG_DIR"

STAMP="$(date +%Y%m%d_%H%M%S)"

LOG_FILE="$(mktemp "$LOG_DIR/fifo_${STAMP}_XXXXXX.log")"

exec > >(tee -a "$LOG_FILE") 2>&1

START=$SECONDS

echo "=================================================="
echo "      GRADUATION PROJECT A4-T01"
echo "          SYNCHRONOUS FIFO IP"
echo "       RTL TO GDSII REPRODUCTION"
echo "=================================================="
echo "Student      : Khong Thi Dung"
echo "Student ID   : 21012374"
echo "Supervisor   : ThS. Dinh Van Nam"
echo "Technology   : SKY130A"
echo "Library      : sky130_fd_sc_hd"
echo "Architecture : Count / Extended pointer"
echo "FIFO         : 16 x 8 bits"
echo "Clock        : 50 MHz / 20 ns"
echo "Log          : $LOG_FILE"
echo "=================================================="

show_help() {
    echo
    echo "AVAILABLE COMMANDS"
    echo
    echo "bash fifo.sh install  - Install basic tools"
    echo "bash fifo.sh gui      - Install GUI tools"
    echo "bash fifo.sh check    - Check environment"
    echo "bash fifo.sh quick    - Run quick verification"
    echo "bash fifo.sh rtl      - Run RTL verification"
    echo "bash fifo.sh setup    - Prepare OpenLane and PDK"
    echo "bash fifo.sh full     - Run RTL to GDSII"
    echo "bash fifo.sh view     - Open generated layouts"
    echo "bash fifo.sh info     - Show configuration"
    echo "bash fifo.sh help     - Show commands"
    echo
}

case "${1:-help}" in

    install)
        bash reproducibility/install_tools.sh
        ;;

    gui)
        bash reproducibility/install_gui.sh
        ;;

    check)
        bash reproducibility/check_environment.sh
        ;;

    quick)
        SEED=1 RANDOM_CYCLES=300 \
            bash demo/run_demo_verification.sh
        ;;

    rtl)
        echo "Running basic FIFO verification..."

        SEED=1 RANDOM_CYCLES=300 \
            bash demo/run_demo_verification.sh

        echo "Running T16 parameter verification..."

        python3 scripts/run_t16_parameter_matrix.py

        echo "Running T17 equivalence verification..."

        python3 scripts/run_t17_equivalence_matrix.py

        echo "RTL_MATRIX_COMPLETE"
        ;;

    setup)
        if [[ ! -s reproducibility/setup_eda.sh ]]; then
            echo "[ERROR] setup_eda.sh has not been installed."
            exit 1
        fi

        bash reproducibility/setup_eda.sh
        ;;

    full)
        bash reproducibility/check_environment.sh

        bash scripts/run_rtl2gds_ab.sh

        echo "FIFO_AB_COMPLETE"
        ;;

    view)
        if [[ ! -s reproducibility/view_results.sh ]]; then
            echo "[ERROR] view_results.sh has not been installed."
            exit 1
        fi

        bash reproducibility/view_results.sh
        ;;

    info)
        echo
        echo "OPENLANE COMMIT"
        echo "$FIFO_OPENLANE_COMMIT"

        echo
        echo "PDK COMMIT"
        echo "$FIFO_PDK_COMMIT"

        echo
        echo "DOCKER IMAGE"
        echo "$FIFO_IMAGE"

        echo
        echo "DOCKER IMAGE ID"
        echo "$FIFO_IMAGE_ID"

        echo
        echo "OPENLANE ROOT"
        echo "$OPENLANE_ROOT"

        echo
        echo "PDK ROOT"
        echo "$PDK_ROOT"

        echo
        echo "PROJECT COMMIT"

        git log -1 --oneline
        ;;

    help)
        show_help
        ;;

    *)
        echo "[ERROR] Unknown command."
        show_help
        exit 1
        ;;

esac

echo
echo "=================================================="
echo "Command completed successfully."
echo "Elapsed time: $((SECONDS - START)) seconds"
echo "Log file: $LOG_FILE"
echo "=================================================="
