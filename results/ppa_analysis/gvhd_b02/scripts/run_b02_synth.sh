#!/usr/bin/env bash

set -eo pipefail

B02_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

cd "$B02_ROOT"

FULL_ROOT="$(cat "$HOME/fifo_latest_full_reproduction.txt")"

source "$FULL_ROOT/environment/setup_env.sh"

source "$B02_ROOT/reproducibility/versions.sh"

set -u

export FIFO_PDK="$(readlink -f "$FIFO_PDK")"

export PDK_ROOT="$(dirname "$FIFO_PDK")"

DEPTH="${1:?Usage: run_b02_synth.sh 8|16|32}"

case "$DEPTH" in
    8|16|32) ;;
    *) echo "Unsupported depth"; exit 1 ;;
esac

test "$(git -C "$OPENLANE_ROOT" rev-parse HEAD)" \
    = "$FIFO_OPENLANE_COMMIT"

test "$(docker image inspect \
    --format '{{.Id}}' "$FIFO_IMAGE")" \
    = "$FIFO_IMAGE_ID"

for ARCH in A B; do

    case "$ARCH" in
        A) TOP="sync_fifo_count" ;;
        B) TOP="sync_fifo_pointer" ;;
    esac

    DESIGN="$B02_ROOT/openlane/b02_${ARCH}_D${DEPTH}"

    TAG="B02_${ARCH}_D${DEPTH}"

    RUN="$DESIGN/runs/$TAG"

    OUT="$B02_ROOT/results/gvhd_b02/${ARCH}_D${DEPTH}"

    echo
    echo "===== FIFO $ARCH | DEPTH $DEPTH ====="

    test ! -e "$RUN"

    mkdir -p "$OUT"

    if ! docker run --rm \
        --user "$(id -u):$(id -g)" \
        --mount "type=bind,source=$B02_ROOT,target=$B02_ROOT" \
        --mount "type=bind,source=$OPENLANE_ROOT,target=/openlane,readonly" \
        --mount "type=bind,source=$PDK_ROOT,target=$PDK_ROOT,readonly" \
        -e "PDK_ROOT=$PDK_ROOT" \
        -e "PDK=sky130A" \
        -e "STD_CELL_LIBRARY=sky130_fd_sc_hd" \
        -e "OPENLANE_ROOT=/openlane" \
        -e "HOME=/tmp" \
        -e "FIFO_B02_DESIGN_DIR=$DESIGN" \
        -e "FIFO_B02_TAG=$TAG" \
        -w "$B02_ROOT" \
        --entrypoint bash \
        "$FIFO_IMAGE" \
        -lc 'exec /openlane/flow.tcl -interactive -file "$1"' \
        bash "$B02_ROOT/scripts/run_b02_synth.tcl" \
        > "$OUT/console.log" 2>&1
    then

        tail -n 80 "$OUT/console.log"

        exit 1

    fi

    grep -q '^B02_SYNTHESIS_COMPLETED$' \
        "$OUT/console.log"

    STAT="$RUN/reports/synthesis/1-synthesis.AREA_0.stat.rpt"

    NETLIST="$RUN/results/synthesis/$TOP.v"

    test -s "$STAT"

    test -s "$NETLIST"

    cp "$DESIGN/config.json" "$OUT/config.json"

    cp "$RUN/config.tcl" "$OUT/resolved_config.tcl"

    cp -a "$RUN/reports/synthesis" "$OUT/reports"

    cp -a "$RUN/logs/synthesis" "$OUT/logs"

    cp "$NETLIST" "$OUT/mapped.v"

    for NAME in OPENLANE_COMMIT PDK_SOURCES; do

        if [ -f "$RUN/$NAME" ]; then

            cp "$RUN/$NAME" "$OUT/"

        fi

    done

    grep -E \
        'Number of cells|Chip area|dfxtp' \
        "$STAT"

    echo "B02_${ARCH}_D${DEPTH}_SYNTHESIS_PASS"

done
