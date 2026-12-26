#!/usr/bin/env bash

set -euo pipefail

WORK="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

cd "$WORK"

source environment/setup_env.sh

CASE="${1:?Usage: run_a07_flow.sh C0-C4}"

case "$CASE" in
    C0|C1|C2|C3|C4) ;;
    *) echo "Invalid configuration"; exit 1 ;;
esac

mkdir -p "logs/$CASE"

mkdir -p "evidence/$CASE"

SELECT="${2:-AB}"

case "$SELECT" in
    A) ARCH_LIST="A" ;;
    B) ARCH_LIST="B" ;;
    AB) ARCH_LIST="A B" ;;
    *) echo "Invalid architecture"; exit 1 ;;
esac

for ARCH in $ARCH_LIST; do

    if [ "$ARCH" = A ]; then

        TOP="sync_fifo_count"

    else

        TOP="sync_fifo_pointer"

    fi

    DESIGN="$WORK/openlane/a07_${CASE}_${ARCH}"

    TAG="A07_${CASE}_${ARCH}"

    RUN="$DESIGN/runs/$TAG"

    LOG="$WORK/logs/$CASE/${ARCH}_flow.log"

    STATUS="$WORK/evidence/$CASE/${ARCH}_status.txt"

    if [ -e "$RUN" ]; then

        echo "Run already exists: $RUN"

        exit 1

    fi

    echo "=========================================="
    echo "CASE=$CASE"
    echo "FIFO=$ARCH"
    echo "TOP=$TOP"
    echo "DESIGN=$DESIGN"
    echo "=========================================="

    grep -E 'CLOCK_PERIOD|PL_TARGET_DENSITY|SYNTH_STRATEGY' \
        "$DESIGN/config.json"

    START=$SECONDS

    if docker run --rm \
        --user "$(id -u):$(id -g)" \
        --mount "type=bind,source=$WORK,target=$WORK" \
        --mount "type=bind,source=$OPENLANE_ROOT,target=/openlane,readonly" \
        --mount "type=bind,source=$PDK_ROOT,target=$PDK_ROOT,readonly" \
        -e "PDK_ROOT=$PDK_ROOT" \
        -e "PDK=$PDK" \
        -e "STD_CELL_LIBRARY=$STD_CELL_LIBRARY" \
        -e "OPENLANE_ROOT=/openlane" \
        -e "HOME=/tmp" \
        -w "$WORK" \
        --entrypoint bash \
        "$FIFO_IMAGE" \
        -lc 'exec /openlane/flow.tcl -design "$1" -tag "$2"' \
        bash "$DESIGN" "$TAG" 2>&1 | tee "$LOG"
    then

        RC=0

    else

        RC=$?

    fi

    ELAPSED=$((SECONDS - START))

    {
        echo "CASE=$CASE"
        echo "ARCH=$ARCH"
        echo "TOP=$TOP"
        echo "RUN=$RUN"
        echo "FLOW_EXIT_CODE=$RC"
        echo "ELAPSED_SECONDS=$ELAPSED"

    } > "$STATUS"

    if [ "$RC" -ne 0 ]; then

        echo "FLOW_STATUS=FAILED" >> "$STATUS"

        cat "$STATUS"

        exit 1

    fi

    for FILE in \
        "$RUN/results/final/gds/$TOP.gds" \
        "$RUN/results/final/def/$TOP.def" \
        "$RUN/results/final/sdc/$TOP.sdc" \
        "$RUN/results/final/verilog/gl/$TOP.nl.v" \
        "$RUN/results/final/spef/multicorner/$TOP.nom.spef" \
        "$RUN/reports/metrics.csv"
    do

        if [ ! -s "$FILE" ]; then

            echo "MISSING_OUTPUT=$FILE" >> "$STATUS"

            echo "FLOW_STATUS=INCOMPLETE" >> "$STATUS"

            cat "$STATUS"

            exit 1

        fi

    done

    cp "$RUN/reports/metrics.csv" \
        "evidence/$CASE/${ARCH}_metrics.csv"

    cp "$RUN/config.tcl" \
        "evidence/$CASE/${ARCH}_effective_config.tcl"

    cp "$DESIGN/config.json" \
        "evidence/$CASE/${ARCH}_input_config.json"

    echo "FLOW_STATUS=COMPLETED" >> "$STATUS"

    cat "$STATUS"

    echo "A07_${CASE}_${ARCH}_FLOW_PASS"

done

if [ "$SELECT" = AB ]; then
    echo "A07_${CASE}_AB_FLOW_PASS"
fi
