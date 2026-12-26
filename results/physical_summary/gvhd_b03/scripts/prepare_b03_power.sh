#!/usr/bin/env bash

set -euo pipefail

WORK="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

cd "$WORK"

for CASE in C25 C10 C5; do

    DEST="$WORK/analysis/$CASE"

    mkdir -p "$DEST/scripts"

    mkdir -p "$DEST/tb"

    cp scripts/run_power_streaming.sh \
        scripts/run_power_analysis.sh \
        scripts/analyze_power_streaming.tcl \
        "$DEST/scripts/"

    cp tb/tb_fifo_power.sv "$DEST/tb/"

    for ARCH in A B; do

        if [ "$ARCH" = A ]; then

            TOP="sync_fifo_count"

            GROUP="physical_a"

        else

            TOP="sync_fifo_pointer"

            GROUP="physical_b"

        fi

        SRC="$WORK/openlane/b03_${CASE}_${ARCH}/runs/B03_${CASE}_${ARCH}/results/final"

        FINAL="$DEST/results/$GROUP/PHYS_${ARCH}_50MHZ/final"

        mkdir -p "$FINAL"

        for FILE in \
            "def/$TOP.def" \
            "sdc/$TOP.sdc" \
            "spef/multicorner/$TOP.nom.spef" \
            "verilog/gl/$TOP.nl.v"

        do

            mkdir -p "$FINAL/$(dirname "$FILE")"

            cp -L "$SRC/$FILE" "$FINAL/$FILE"

            cmp "$SRC/$FILE" "$FINAL/$FILE"

        done

        echo "B03_${CASE}_${ARCH}_POWER_INPUT_PASS"

    done

done

echo "B03_POWER_PREPARATION_PASS"
