#!/usr/bin/env bash

# ============================================================
# A4-T01 - FIFO IP
# RTL TO GDSII REPRODUCTION
# OpenLane / Docker / SKY130A
# ============================================================

set -euo pipefail

BASE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

source "$BASE/environment/setup_env.sh"

cd "$FIFO_PROJECT"

ARCH="${1:-}"

case "$ARCH" in
    A|a)
        ARCH="A"
        TOP="sync_fifo_count"
        DESIGN="openlane/sync_fifo_count_phys"
        COLLECTOR="scripts/collect_physical_a.py"
        GROUP="physical_a"
        ;;
    B|b)
        ARCH="B"
        TOP="sync_fifo_pointer"
        DESIGN="openlane/sync_fifo_pointer_phys"
        COLLECTOR="scripts/collect_physical_b.py"
        GROUP="physical_b"
        ;;
    *)
        echo "Usage: bash run_fifo_openlane.sh A"
        echo "Usage: bash run_fifo_openlane.sh B"
        exit 1
        ;;
esac

STAMP="$(date +%Y%m%d_%H%M%S)"

TAG="REPRO_${ARCH}_50MHZ_${STAMP}"

RUN_DIR="$FIFO_PROJECT/$DESIGN/runs/$TAG"

LOG="$REPRO_ROOT/logs/${TAG}.log"

OUT_DIR="$FIFO_PROJECT/results/$GROUP/$TAG"

mkdir -p "$REPRO_ROOT/logs"
mkdir -p "$REPRO_ROOT/comparison"

exec > >(tee -a "$LOG") 2>&1

trap 'echo "[ERROR] Failed at line $LINENO. Review $LOG"' ERR

echo "============================================================"
echo " FIFO IP - RTL TO GDSII REPRODUCTION"
echo "============================================================"
echo "Architecture : $ARCH"
echo "Top module   : $TOP"
echo "Design       : $DESIGN"
echo "PDK          : $PDK"
echo "Library      : $STD_CELL_LIBRARY"
echo "Clock        : 50 MHz"
echo "Period       : 20 ns"
echo "DATA_WIDTH   : 8"
echo "DEPTH        : 16"
echo "Run tag      : $TAG"
echo "Run directory: $RUN_DIR"
echo "Log          : $LOG"
echo "============================================================"

echo
echo "===== STEP 1: INPUT VALIDATION ====="

test -s "$DESIGN/config.json"
test -s "rtl/$TOP.v"
test -s "$COLLECTOR"
test -x "$OPENLANE_ROOT/flow.tcl"
test -d "$PDK_ROOT/sky130A"

docker image inspect "$FIFO_IMAGE" >/dev/null

if [[ -e "$RUN_DIR" || -e "$OUT_DIR" ]]; then
    echo "[ERROR] Run directory already exists."
    exit 1
fi

python3 - "$DESIGN/config.json" "$TOP" <<'PY'
import json
import sys

with open(sys.argv[1], encoding="utf-8") as f:
    config = json.load(f)

top = sys.argv[2]

expected = {
    "DESIGN_NAME": top,
    "VERILOG_FILES": f"dir::../../rtl/{top}.v",
    "CLOCK_PORT": "clk",
    "CLOCK_PERIOD": 20.0,
    "PDK": "sky130A",
    "STD_CELL_LIBRARY": "sky130_fd_sc_hd",
    "SYNTH_PARAMETERS": "DATA_WIDTH=8 DEPTH=16",
    "SYNTH_STRATEGY": "AREA 0",
    "FP_CORE_UTIL": 35,
    "PL_TARGET_DENSITY": 0.45,
}

for key, value in expected.items():
    actual = config.get(key)

    if actual != value:
        raise SystemExit(
            f"[ERROR] {key}: expected {value}, got {actual}"
        )

    print(f"[OK] {key} = {actual}")

print("CONFIGURATION_PASS")
PY

echo
echo "===== STEP 2: SOURCE INFORMATION ====="

git rev-parse HEAD

sha256sum "rtl/$TOP.v" "$DESIGN/config.json" \
    | tee "$REPRO_ROOT/environment/${TAG}_sources.sha256"

git -C "$OPENLANE_ROOT" rev-parse HEAD

docker image inspect \
    --format '{{.Id}}' "$FIFO_IMAGE"

readlink -f "$PDK_ROOT/sky130A"

echo
echo "===== STEP 3: OPENLANE FLOW ====="

START=$SECONDS

docker run --rm \
    --user "$(id -u):$(id -g)" \
    --mount "type=bind,source=$FIFO_PROJECT,target=$FIFO_PROJECT" \
    --mount "type=bind,source=$OPENLANE_ROOT,target=/openlane,readonly" \
    --mount "type=bind,source=$PDK_ROOT,target=$PDK_ROOT,readonly" \
    -e "PDK_ROOT=$PDK_ROOT" \
    -e "PDK=$PDK" \
    -e "STD_CELL_LIBRARY=$STD_CELL_LIBRARY" \
    -e "OPENLANE_ROOT=/openlane" \
    -e "HOME=/tmp" \
    -w "$FIFO_PROJECT" \
    --entrypoint bash \
    "$FIFO_IMAGE" \
    -lc 'exec /openlane/flow.tcl -design "$1" -tag "$2"' \
    bash "$FIFO_PROJECT/$DESIGN" "$TAG"

ELAPSED=$((SECONDS - START))

echo
echo "===== STEP 4: OUTPUT VALIDATION ====="

GDS="$RUN_DIR/results/final/gds/$TOP.gds"

DEF="$RUN_DIR/results/final/def/$TOP.def"

LEF="$RUN_DIR/results/final/lef/$TOP.lef"

METRICS="$RUN_DIR/reports/metrics.csv"

for file in "$GDS" "$DEF" "$LEF" "$METRICS"
do
    if [[ -s "$file" ]]; then
        echo "[OK] $file"
    else
        echo "[ERROR] Missing output: $file"
        exit 1
    fi
done

echo
echo "===== STEP 5: SOURCE INTEGRITY ====="

sha256sum -c \
    "$REPRO_ROOT/environment/${TAG}_sources.sha256"

echo
echo "===== STEP 6: PHYSICAL RESULT COLLECTION ====="

python3 "$COLLECTOR" "$TAG"

test -s "$OUT_DIR/key_metrics.txt"

test -s "$OUT_DIR/final/gds/$TOP.gds"

echo
echo "===== STEP 7: GDSII INTEGRITY ====="

cmp "$GDS" "$OUT_DIR/final/gds/$TOP.gds"

sha256sum "$GDS" \
    | tee "$REPRO_ROOT/comparison/${TAG}_gds.sha256"

echo
echo "===== STEP 8: KEY METRICS ====="

cat "$OUT_DIR/key_metrics.txt"

cp "$OUT_DIR/key_metrics.txt" \
   "$REPRO_ROOT/comparison/${TAG}_key_metrics.txt"

printf '%s\n' "$TAG" \
    > "$REPRO_ROOT/environment/latest_tag_${ARCH}.txt"

printf '%s\n' "$RUN_DIR" \
    > "$REPRO_ROOT/environment/latest_run_${ARCH}.txt"

printf '%s\n' "$OUT_DIR" \
    > "$REPRO_ROOT/environment/latest_output_${ARCH}.txt"

echo
echo "============================================================"
echo " ARCHITECTURE $ARCH - RTL TO GDSII COMPLETED"
echo "============================================================"

echo "Top module   : $TOP"
echo "Run tag      : $TAG"
echo "Elapsed time : $ELAPSED seconds"
echo "GDSII        : $GDS"
echo "Results      : $OUT_DIR"
echo "Log          : $LOG"

echo
echo "Review timing, fanout and physical reports separately."

echo
echo "RTL_TO_GDSII_${ARCH}_PASS"

echo "============================================================"
