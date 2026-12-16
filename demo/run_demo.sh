#!/usr/bin/env bash

set -u

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT" || exit 1

while true
do
    echo

    echo "=================================================="
    echo "          GRADUATION PROJECT - A4-T01"
    echo "            SYNCHRONOUS FIFO IP"
    echo "        RTL TO GDSII - OPEN SOURCE EDA"
    echo "=================================================="
    echo "Student    : Khong Thi Dung"
    echo "Student ID : 21012374"
    echo "Technology : SKY130A"
    echo "Library    : sky130_fd_sc_hd"
    echo "FIFO       : 16 x 8 bits"
    echo "Clock      : 50 MHz"
    echo "=================================================="
    echo
    echo " 1. Check environment"
    echo " 2. Functional verification A/B"
    echo " 3. Waveform demonstration - GTKWave"
    echo " 4. Layout FIFO A - Count based"
    echo " 5. Layout FIFO B - Extended pointer"
    echo " 6. Open both layouts A/B"
    echo " 7. PPA comparison"
    echo " 8. Backup demonstration"
    echo " 9. Run automatic checks"
    echo " 0. Exit"
    echo
    echo "=================================================="

    read -rp "Select option [0-9]: " choice || exit 0

    echo

    case "$choice" in

        1)
            bash demo/check_environment.sh
            ;;

        2)
            SEED=1 RANDOM_CYCLES=300 \
                bash demo/run_demo_verification.sh
            ;;

        3)
            bash demo/run_demo_waveform.sh &
            ;;

        4)
            bash demo/run_demo_layout.sh A &
            ;;

        5)
            bash demo/run_demo_layout.sh B &
            ;;

        6)
            bash demo/run_demo_layout.sh AB
            ;;

        7)
            python3 demo/run_demo_ppa.py
            ;;

        8)
            bash demo/run_demo_backup.sh
            ;;

        9)
            echo "Running automatic checks..."

            if bash demo/check_environment.sh &&
               SEED=1 RANDOM_CYCLES=300 \
                   bash demo/run_demo_verification.sh &&
               python3 demo/run_demo_ppa.py
            then
                echo
                echo "=================================="
                echo " AUTOMATIC_CHECKS_PASS"
                echo "=================================="
            else
                echo
                echo "AUTOMATIC_CHECKS_FAIL"
                echo "Please review the error messages."
            fi
            ;;

        0)
            echo "Demo finished."
            exit 0
            ;;

        *)
            echo "Invalid selection."
            ;;
    esac

    echo
    read -rp "Press ENTER to return to menu..." || exit 0

done
