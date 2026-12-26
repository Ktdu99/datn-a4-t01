#!/usr/bin/env bash

set -uo pipefail

WORK="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

cd "$WORK"

SUMMARY="evidence/a07_flow_matrix_status.tsv"

printf "CASE\tFIFO\tSTATUS\n" > "$SUMMARY"

for CASE in C0 C1 C2 C3 C4; do

    for ARCH in A B; do

        echo "========================================"

        echo "RUNNING $CASE FIFO $ARCH"

        echo "========================================"

        STATUS="evidence/$CASE/${ARCH}_status.txt"

        RUN="openlane/a07_${CASE}_${ARCH}/runs/A07_${CASE}_${ARCH}"

        if [ -f "$STATUS" ] && \
           grep -q '^FLOW_STATUS=COMPLETED$' "$STATUS"
        then

            echo "Already completed: $CASE $ARCH"

            RESULT="COMPLETED"

        elif [ -e "$RUN" ]; then

            echo "Existing run requires review"

            RESULT="REVIEW_REQUIRED"

        elif bash scripts/run_a07_flow.sh "$CASE" "$ARCH"
        then

            RESULT="COMPLETED"

        else

            RESULT="FAILED"

        fi

        printf '%s\t%s\t%s\n' \
        "$CASE" "$ARCH" "$RESULT" \
        | tee -a "$SUMMARY"

    done

done

echo "========== MATRIX SUMMARY =========="

cat "$SUMMARY"

echo "A07_MATRIX_EXECUTION_FINISHED"
