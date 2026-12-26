#!/usr/bin/env bash

set -euo pipefail
: "${FIFO_WORKLOAD:?Set FIFO_WORKLOAD}"

case "$FIFO_WORKLOAD" in
    streaming) FIFO_MODE=0 ;;
    fill_drain) FIFO_MODE=1 ;;
    idle) FIFO_MODE=2 ;;
    *) exit 1 ;;
esac

# Xác định thư mục dự án từ vị trí của script.
FIFO_PROJECT="$(
    cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd
)"

cd "$FIFO_PROJECT"

# Có thể đặt FIFO_PDK từ bên ngoài khi cần đổi đường dẫn PDK.
FIFO_PDK="${FIFO_PDK:-$HOME/.ciel/sky130A}"
FIFO_MODELS="$FIFO_PDK/libs.ref/sky130_fd_sc_hd/verilog"

# Kiểm tra công cụ.
for TOOL in iverilog vvp; do
    if ! command -v "$TOOL" >/dev/null 2>&1; then
        echo "ERROR: Thieu cong cu $TOOL"
        exit 1
    fi
done

# Kiểm tra testbench và model standard cell.
for REQUIRED_FILE in \
    "tb/tb_fifo_power_a09.sv" \
    "$FIFO_MODELS/primitives.v" \
    "$FIFO_MODELS/sky130_fd_sc_hd.v"
do
    if [ ! -s "$REQUIRED_FILE" ]; then
        echo "ERROR: File khong ton tai hoac rong: $REQUIRED_FILE"
        exit 1
    fi
done

# Mỗi lần chạy lưu vào một thư mục mới.
mkdir -p results/a09_simulation/$FIFO_WORKLOAD

FIFO_OUTPUT="$(
    mktemp -d "$PWD/results/a09_simulation/$FIFO_WORKLOAD/run_XXXXXXXX"
)"

echo "Thu muc ket qua: $FIFO_OUTPUT"

for ARCH in A B; do
    if [ "$ARCH" = "A" ]; then
        TOP="sync_fifo_count"
        PHYSICAL_DIR="physical_a"
    else
        TOP="sync_fifo_pointer"
        PHYSICAL_DIR="physical_b"
    fi

    NETLIST="results/$PHYSICAL_DIR/PHYS_${ARCH}_50MHZ/final/verilog/gl/${TOP}.nl.v"

    if [ ! -s "$NETLIST" ]; then
        echo "ERROR: Khong tim thay netlist: $NETLIST"
        exit 1
    fi

    echo
    echo "=== COMPILE $ARCH ==="

    iverilog \
        -g2012 \
        -DFUNCTIONAL \
        '-DUNIT_DELAY=' \
        "-DDUT_MODULE=$TOP" \
        "-DDUT_MODULE=$TOP" \
        -s tb_fifo_power \
        -o "$FIFO_OUTPUT/${ARCH}.vvp" \
        "$FIFO_MODELS/primitives.v" \
        "$FIFO_MODELS/sky130_fd_sc_hd.v" \
        "$NETLIST" \
        tb/tb_fifo_power_a09.sv \
        2>&1 | tee "$FIFO_OUTPUT/${ARCH}_compile.txt"

    echo
    echo "=== SIMULATE $ARCH ==="

    vvp "$FIFO_OUTPUT/${ARCH}.vvp" \
        "+MODE=$FIFO_MODE" \
        "+VCD=$FIFO_OUTPUT/${ARCH}_activity.vcd" \
        2>&1 | tee "$FIFO_OUTPUT/${ARCH}_activity.txt"

    if ! grep -q '^POWER_WORKLOAD_PASS$' \
        "$FIFO_OUTPUT/${ARCH}_activity.txt"; then
        echo "ERROR: Workload $ARCH chua PASS. Hay kiem tra log."
        exit 1
    fi

    if [ ! -s "$FIFO_OUTPUT/${ARCH}_activity.vcd" ]; then
        echo "ERROR: Khong tao duoc waveform cho $ARCH"
        exit 1
    fi
done

echo
echo "A/B $FIFO_WORKLOAD SIMULATION PASSED"
echo "OUTPUT: $FIFO_OUTPUT"
