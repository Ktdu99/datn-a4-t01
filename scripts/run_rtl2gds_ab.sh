#!/usr/bin/env bash

# ============================================================
# GRADUATION PROJECT A4-T01
# SYNCHRONOUS FIFO IP
# AUTOMATIC RTL TO GDSII AND PPA REPRODUCTION
# ============================================================

set -euo pipefail

SOURCE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

cd "$SOURCE"

export OPENLANE_ROOT="${OPENLANE_ROOT:-$HOME/OpenLane}"
export PDK_ROOT="${PDK_ROOT:-$HOME/.ciel}"

export PDK="sky130A"
export STD_CELL_LIBRARY="sky130_fd_sc_hd"

export FIFO_IMAGE="ghcr.io/the-openroad-project/openlane:ff5509f65b17bfa4068d5336495ab1718987ff69-amd64"

export FIFO_PDK="$PDK_ROOT/sky130A"

export REPRO_ROOT

REPRO_ROOT="$(mktemp -d "$HOME/fifo-full-reproduction-XXXXXXXX")"

mkdir -p "$REPRO_ROOT/logs"
mkdir -p "$REPRO_ROOT/environment"
mkdir -p "$REPRO_ROOT/comparison"

export EVIDENCE="$REPRO_ROOT/reproduction_summary"

mkdir -p "$EVIDENCE"/{environment,verification,physical,sta,power,synthesis,integrity}

LOG="$REPRO_ROOT/logs/full_reproduction.log"

exec > >(tee -a "$LOG") 2>&1

trap 'echo "[FAIL] Line $LINENO. Review $LOG"' ERR

START=$SECONDS

line() {
    echo "============================================================"
}

section() {
    echo
    line
    echo "$1"
    line
}

section "FIFO IP - AUTOMATIC RTL TO GDSII REPRODUCTION"

echo "Source repository : $SOURCE"
echo "Working directory : $REPRO_ROOT"
echo "OpenLane          : $OPENLANE_ROOT"
echo "PDK root          : $PDK_ROOT"
echo "Docker image      : $FIFO_IMAGE"
echo "Started           : $(date)"

printf '%s\n' "$REPRO_ROOT" \
    > "$HOME/fifo_latest_full_reproduction.txt"

# ============================================================
# STEP 1: ENVIRONMENT CHECK
# ============================================================

section "STEP 1 - ENVIRONMENT CHECK"

for TOOL in \
    git docker python3 iverilog vvp \
    sha256sum diff
do
    if command -v "$TOOL" >/dev/null 2>&1; then
        echo "[OK] $TOOL"
    else
        echo "[ERROR] Missing tool: $TOOL"
        exit 1
    fi
done

test -x "$OPENLANE_ROOT/flow.tcl"

test -s \
"$FIFO_PDK/libs.tech/openlane/config.tcl"

test -s \
"$FIFO_PDK/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib"

docker info >/dev/null

docker image inspect "$FIFO_IMAGE" >/dev/null

echo "ENVIRONMENT_VALIDATION_PASS"

# ============================================================
# STEP 2: ISOLATED WORKSPACE
# ============================================================

section "STEP 2 - CREATE ISOLATED WORKSPACE"

export FIFO_PROJECT="$REPRO_ROOT/project"

SOURCE_COMMIT="$(git -C "$SOURCE" rev-parse HEAD)"

git clone --quiet --no-hardlinks \
    "$SOURCE" "$FIFO_PROJECT"

git -C "$FIFO_PROJECT" checkout --quiet \
    --detach "$SOURCE_COMMIT"

test "$(git -C "$FIFO_PROJECT" rev-parse HEAD)" \
    = "$SOURCE_COMMIT"

echo "Source commit: $SOURCE_COMMIT"

# Allow the automation scripts to be tested before commit.

cp "$SOURCE/scripts/run_fifo_openlane.sh" \
    "$REPRO_ROOT/run_fifo_openlane.sh"

cp "$SOURCE/scripts/check_reproduced_results.py" \
    "$REPRO_ROOT/check_reproduced_results.py"

sha256sum \
    "$SOURCE/scripts/run_rtl2gds_ab.sh" \
    "$REPRO_ROOT/run_fifo_openlane.sh" \
    "$REPRO_ROOT/check_reproduced_results.py" \
    > "$EVIDENCE/integrity/automation_scripts.sha256"

cd "$FIFO_PROJECT"

{
    printf 'export REPRO_ROOT=%q\n' "$REPRO_ROOT"
    printf 'export FIFO_PROJECT=%q\n' "$FIFO_PROJECT"
    printf 'export FIFO_IMAGE=%q\n' "$FIFO_IMAGE"
    printf 'export OPENLANE_ROOT=%q\n' "$OPENLANE_ROOT"
    printf 'export PDK_ROOT=%q\n' "$PDK_ROOT"
    printf 'export PDK=%q\n' "$PDK"
    printf 'export STD_CELL_LIBRARY=%q\n' "$STD_CELL_LIBRARY"

} > "$REPRO_ROOT/environment/setup_env.sh"

{
    echo "REPOSITORY_COMMIT=$SOURCE_COMMIT"
    echo "OPENLANE_COMMIT=$(git -C "$OPENLANE_ROOT" rev-parse HEAD)"
    echo "DOCKER_IMAGE=$FIFO_IMAGE"

    echo "DOCKER_IMAGE_ID=$(docker image inspect \
        --format '{{.Id}}' "$FIFO_IMAGE")"

    echo "PDK=sky130A"

    echo "PDK_REVISION=$(basename \
        "$(dirname "$(readlink -f "$FIFO_PDK")")")"

    echo "LIBRARY=sky130_fd_sc_hd"
    echo "CLOCK_PERIOD_NS=20"
    echo "CLOCK_FREQUENCY_MHZ=50"
    echo "DATA_WIDTH=8"
    echo "DEPTH=16"

} | tee "$EVIDENCE/environment/reproduction_environment.txt"

sha256sum rtl/sync_fifo_count.v \
    rtl/sync_fifo_pointer.v \
    > "$EVIDENCE/integrity/rtl.sha256"

cp openlane/sync_fifo_count_phys/config.json \
    "$EVIDENCE/environment/config_A.json"

cp openlane/sync_fifo_pointer_phys/config.json \
    "$EVIDENCE/environment/config_B.json"

echo "ISOLATED_WORKSPACE_PASS"

# ============================================================
# STEP 3: FUNCTIONAL VERIFICATION
# ============================================================

section "STEP 3 - FUNCTIONAL VERIFICATION"

SEED=1 RANDOM_CYCLES=300 \
    bash demo/run_demo_verification.sh \
    2>&1 | tee \
    "$EVIDENCE/verification/functional_verification.log"

grep -q 'FIFO_AB_DEMO_PASS' \
    "$EVIDENCE/verification/functional_verification.log"

echo "FUNCTIONAL_VERIFICATION_PASS"

# ============================================================
# STEP 4: T16
# ============================================================

section "STEP 4 - T16 PARAMETER VERIFICATION"

python3 scripts/run_t16_parameter_matrix.py \
    2>&1 | tee "$EVIDENCE/verification/t16.log"

grep -q 'T16_PARAMETER_MATRIX_PASS' \
    "$EVIDENCE/verification/t16.log"

echo "T16_REPRODUCTION_PASS"

# ============================================================
# STEP 5: T17
# ============================================================

section "STEP 5 - T17 EQUIVALENCE VERIFICATION"

python3 scripts/run_t17_equivalence_matrix.py \
    2>&1 | tee "$EVIDENCE/verification/t17.log"

grep -q 'T17_EQUIVALENCE_MATRIX_PASS' \
    "$EVIDENCE/verification/t17.log"

echo "T17_REPRODUCTION_PASS"

# ============================================================
# STEP 6: ARCHITECTURE A
# ============================================================

section "STEP 6 - RTL TO GDSII A"

bash "$REPRO_ROOT/run_fifo_openlane.sh" A

RUN_A="$(cat "$REPRO_ROOT/environment/latest_run_A.txt")"

OUT_A="$(cat "$REPRO_ROOT/environment/latest_output_A.txt")"

test -s "$OUT_A/final/gds/sync_fifo_count.gds"

echo "GDSII_A_GENERATED"

# ============================================================
# STEP 7: ARCHITECTURE B
# ============================================================

section "STEP 7 - RTL TO GDSII B"

bash "$REPRO_ROOT/run_fifo_openlane.sh" B

RUN_B="$(cat "$REPRO_ROOT/environment/latest_run_B.txt")"

OUT_B="$(cat "$REPRO_ROOT/environment/latest_output_B.txt")"

test -s "$OUT_B/final/gds/sync_fifo_pointer.gds"

echo "GDSII_B_GENERATED"

# ============================================================
# STEP 8: COLLECT PHYSICAL EVIDENCE
# ============================================================

section "STEP 8 - COLLECT PHYSICAL EVIDENCE"

cp "$OUT_A/key_metrics.txt" \
    "$EVIDENCE/physical/A_key_metrics.txt"

cp "$OUT_B/key_metrics.txt" \
    "$EVIDENCE/physical/B_key_metrics.txt"

cp "$RUN_A/reports/metrics.csv" \
    "$EVIDENCE/physical/A_metrics.csv"

cp "$RUN_B/reports/metrics.csv" \
    "$EVIDENCE/physical/B_metrics.csv"

cp "$RUN_A/reports/manufacturability.rpt" \
    "$EVIDENCE/physical/A_manufacturability.rpt"

cp "$RUN_B/reports/manufacturability.rpt" \
    "$EVIDENCE/physical/B_manufacturability.rpt"

cp "$RUN_A"/reports/synthesis/*AREA_0.stat.rpt \
    "$EVIDENCE/synthesis/A_synthesis_stat.rpt"

cp "$RUN_B"/reports/synthesis/*AREA_0.stat.rpt \
    "$EVIDENCE/synthesis/B_synthesis_stat.rpt"

(
    cd "$OUT_A/final/gds"
    sha256sum sync_fifo_count.gds
) > "$EVIDENCE/integrity/A_gds.sha256"

(
    cd "$OUT_B/final/gds"
    sha256sum sync_fifo_pointer.gds
) > "$EVIDENCE/integrity/B_gds.sha256"

echo "PHYSICAL_EVIDENCE_PASS"

# ============================================================
# STEP 9: PREPARE NEW ANALYSIS INPUTS
# ============================================================

section "STEP 9 - PREPARE REPRODUCED PHYSICAL INPUTS"

ANALYSIS="$REPRO_ROOT/analysis"

mkdir -p "$ANALYSIS/scripts"
mkdir -p "$ANALYSIS/tb"

A_DIR="$ANALYSIS/results/physical_a/PHYS_A_50MHZ"

B_DIR="$ANALYSIS/results/physical_b/PHYS_B_50MHZ"

mkdir -p "$A_DIR" "$B_DIR"

cp scripts/run_postroute_sta.sh \
    scripts/run_postroute_sta.tcl \
    scripts/run_power_streaming.sh \
    scripts/run_power_analysis.sh \
    scripts/analyze_power_streaming.tcl \
    "$ANALYSIS/scripts/"

cp tb/tb_fifo_power.sv "$ANALYSIS/tb/"

cp -aL "$OUT_A/final" "$A_DIR/"

cp -aL "$OUT_B/final" "$B_DIR/"

diff -qr "$OUT_A/final" "$A_DIR/final"

diff -qr "$OUT_B/final" "$B_DIR/final"

echo "PHYSICAL_INPUT_MATCH_PASS"

cd "$ANALYSIS"

find results/physical_a results/physical_b \
    -type f -print0 \
    | sort -z \
    | xargs -0 sha256sum \
    > "$EVIDENCE/integrity/physical_inputs.sha256"

# ============================================================
# STEP 10: POST-ROUTE STA
# ============================================================

section "STEP 10 - POST-ROUTE STATIC TIMING ANALYSIS"

bash scripts/run_postroute_sta.sh \
    2>&1 | tee "$REPRO_ROOT/logs/postroute_sta.log"

STA_DIR="$(sed -n 's/^OUTPUT=//p' \
    "$REPRO_ROOT/logs/postroute_sta.log" | tail -n 1)"

test -n "$STA_DIR"

test -s "$STA_DIR/A_sta.log"

test -s "$STA_DIR/B_sta.log"

cp "$STA_DIR/A_sta.log" "$EVIDENCE/sta/"

cp "$STA_DIR/B_sta.log" "$EVIDENCE/sta/"

echo "STA_REPRODUCTION_PASS"

# ============================================================
# STEP 11: STREAMING WORKLOAD
# ============================================================

section "STEP 11 - GATE-LEVEL STREAMING SIMULATION"

bash scripts/run_power_streaming.sh \
    2>&1 | tee "$REPRO_ROOT/logs/power_streaming.log"

STREAM_DIR="$(sed -n 's/^OUTPUT: //p' \
    "$REPRO_ROOT/logs/power_streaming.log" | tail -n 1)"

test -n "$STREAM_DIR"

test -s "$STREAM_DIR/A_streaming.vcd"

test -s "$STREAM_DIR/B_streaming.vcd"

cp "$STREAM_DIR/A_streaming.txt" \
    "$EVIDENCE/power/"

cp "$STREAM_DIR/B_streaming.txt" \
    "$EVIDENCE/power/"

echo "STREAMING_REPRODUCTION_PASS"

# ============================================================
# STEP 12: POWER ANALYSIS
# ============================================================

section "STEP 12 - POWER ANALYSIS"

bash scripts/run_power_analysis.sh "$STREAM_DIR" \
    2>&1 | tee "$REPRO_ROOT/logs/power_analysis.log"

POWER_DIR="$(sed -n 's/^OUTPUT: //p' \
    "$REPRO_ROOT/logs/power_analysis.log" | tail -n 1)"

test -n "$POWER_DIR"

test -s "$POWER_DIR/A_power.txt"

test -s "$POWER_DIR/B_power.txt"

cp "$POWER_DIR/A_power.txt" "$EVIDENCE/power/"

cp "$POWER_DIR/B_power.txt" "$EVIDENCE/power/"

echo "POWER_REPRODUCTION_PASS"

# ============================================================
# STEP 13: INTEGRITY
# ============================================================

section "STEP 13 - INPUT INTEGRITY CHECK"

sha256sum -c \
    "$EVIDENCE/integrity/physical_inputs.sha256" \
    > "$REPRO_ROOT/logs/physical_integrity.log"

cd "$FIFO_PROJECT"

sha256sum -c "$EVIDENCE/integrity/rtl.sha256"

echo "PHYSICAL_INPUT_INTEGRITY_PASS"

# ============================================================
# STEP 14: FINAL VALIDATION
# ============================================================

section "STEP 14 - REPRODUCTION VALIDATION"

python3 "$REPRO_ROOT/check_reproduced_results.py" \
    "$EVIDENCE" \
    2>&1 | tee "$EVIDENCE/reproduction_validation.log"

grep -q '^REPRODUCTION_VALIDATION_PASS$' \
    "$EVIDENCE/reproduction_validation.log"

grep -q '^FUNCTIONAL_EVIDENCE_PASS$' \
    "$EVIDENCE/reproduction_validation.log"

ELAPSED=$((SECONDS - START))

section "AUTOMATIC REPRODUCTION COMPLETED"

echo "Repository commit: $SOURCE_COMMIT"
echo "Elapsed seconds  : $ELAPSED"
echo "Working directory: $REPRO_ROOT"

echo
echo "Architecture A GDSII:"
echo "$OUT_A/final/gds/sync_fifo_count.gds"

echo
echo "Architecture B GDSII:"
echo "$OUT_B/final/gds/sync_fifo_pointer.gds"

echo
echo "Final report:"
echo "$EVIDENCE/REPRODUCTION_RESULTS.md"

echo
echo "Complete log:"
echo "$LOG"

echo
echo "Review clock fanout violations separately."

echo
echo "FULL_RTL_TO_GDSII_REPRODUCTION_PASS"

line
