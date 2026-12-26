#!/usr/bin/env bash

set -euo pipefail

WORK="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

cd "$WORK"

for CASE in C0 C1 C2 C3 C4; do

    DEST="$WORK/analysis/$CASE"

    mkdir -p "$DEST/scripts"

    mkdir -p "$DEST/tb"

    mkdir -p "$WORK/evidence/$CASE/reference"

    cp reference/a05/run_postroute_sta.sh \
        "$DEST/scripts/"

    cp reference/a05/run_postroute_sta.tcl \
        "$DEST/scripts/"

    cp reference/a05/run_postroute_sta_original.tcl \
        "$DEST/scripts/"

    cp reference/a05/sweep_a05_ratio.py \
        "$DEST/"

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

        RUN="$WORK/openlane/a07_${CASE}_${ARCH}/runs/A07_${CASE}_${ARCH}"

        SRC="$RUN/results/final"

        FINAL="$DEST/results/$GROUP/PHYS_${ARCH}_50MHZ/final"

        mkdir -p \
            "$FINAL/def" \
            "$FINAL/sdc" \
            "$FINAL/spef/multicorner" \
            "$FINAL/verilog/gl"

        cp -L "$SRC/def/$TOP.def" \
            "$FINAL/def/"

        cp -L "$SRC/verilog/gl/$TOP.nl.v" \
            "$FINAL/verilog/gl/"

        cp -L "$SRC/spef/multicorner/$TOP.nom.spef" \
            "$FINAL/spef/multicorner/"

        cp -L "$SRC/spef/multicorner/$TOP.nom.spef" \
            "$FINAL/spef/$TOP.spef"

        cp "$WORK/reference/${ARCH}_50MHz.sdc" \
            "$FINAL/sdc/$TOP.sdc"

        cp -L "$SRC/sdc/$TOP.sdc" \
            "$WORK/evidence/$CASE/reference/${ARCH}_implementation.sdc"

        cmp "$SRC/def/$TOP.def" \
            "$FINAL/def/$TOP.def"

        cmp "$SRC/verilog/gl/$TOP.nl.v" \
            "$FINAL/verilog/gl/$TOP.nl.v"

        cmp "$SRC/spef/multicorner/$TOP.nom.spef" \
            "$FINAL/spef/$TOP.spef"

        cmp "$WORK/reference/${ARCH}_50MHz.sdc" \
            "$FINAL/sdc/$TOP.sdc"

        echo "A07_${CASE}_${ARCH}_ANALYSIS_INPUT_PASS"

    done

    (
        cd "$DEST"

        find results/physical_a results/physical_b \
            -type f -print0 \
            | sort -z \
            | xargs -0 sha256sum \
            > "$WORK/evidence/$CASE/analysis_inputs.sha256"
    )

done

echo "A07_ALL_ANALYSIS_INPUTS_PASS"
