from pathlib import Path

def change(s, old, new):
    assert s.count(old) == 1, repr(old)
    return s.replace(old, new)

p = Path("tb/tb_fifo_power.sv")
s = p.read_text()

s = change(
    s,
    '    integer measure_enable = 0;',
    '''    integer measure_enable = 0;
    integer measured_cycles = 0;
    integer min_occupancy = 16;
    integer max_occupancy = 0;
    integer expected_transactions;
    string workload = "streaming";'''
)

s = change(
    s,
    '            if (measure_enable) begin\n',
    '''            if (measure_enable) begin
                measured_cycles = measured_cycles + 1;
                if (occupancy < min_occupancy)
                    min_occupancy = occupancy;
                if (occupancy > max_occupancy)
                    max_occupancy = occupancy;
'''
)

s = change(
    s,
    '    initial begin\n',
    '''    initial begin
        if ($value$plusargs("WORKLOAD=%s", workload))
            begin end

        if (workload != "streaming" &&
            workload != "fill_drain" &&
            workload != "idle")
            $fatal(1, "INVALID_WORKLOAD");
'''
)

s = change(
    s,
    '        if (errors != 0)\n'
    '            $fatal(1, "WARMUP_FAILED");',
    '''        if (workload == "idle")
            apply_cycle(0, 0, wr_data);

        if (errors != 0 || occupancy != 8)
            $fatal(1, "WARMUP_FAILED");

        min_occupancy = occupancy;
        max_occupancy = occupancy;'''
)

start = s.index(
    "        // Streaming: đồng thời"
)

end = s.index(
    '        $display("WORKLOAD=streaming");',
    start
)

s = s[:start] + '''        case (workload)

            "streaming": begin
                expected_transactions = 10000;

                repeat (10000) begin
                    rng = rng ^ (rng << 13);
                    rng = rng ^ (rng >> 17);
                    rng = rng ^ (rng << 5);

                    apply_cycle(1, 1, rng[7:0]);
                end
            end

            "fill_drain": begin
                expected_transactions = 5000;

                repeat (8)
                    apply_cycle(0, 1, wr_data);

                repeat (312) begin

                    repeat (16) begin
                        rng = rng ^ (rng << 13);
                        rng = rng ^ (rng >> 17);
                        rng = rng ^ (rng << 5);

                        apply_cycle(1, 0, rng[7:0]);
                    end

                    repeat (16)
                        apply_cycle(0, 1, wr_data);
                end

                repeat (8) begin
                    rng = rng ^ (rng << 13);
                    rng = rng ^ (rng >> 17);
                    rng = rng ^ (rng << 5);

                    apply_cycle(1, 0, rng[7:0]);
                end
            end

            "idle": begin
                expected_transactions = 0;

                repeat (10000)
                    apply_cycle(0, 0, wr_data);
            end

        endcase

        if (measured_cycles != 10000 ||
            measured_writes != expected_transactions ||
            measured_reads != expected_transactions ||
            occupancy != 8)
            $fatal(1, "TRANSACTION_COUNT_FAILED");

        if (workload == "fill_drain") begin

            if (min_occupancy != 0 ||
                max_occupancy != 16)
                $fatal(1, "OCCUPANCY_RANGE_FAILED");

        end else begin

            if (min_occupancy != 8 ||
                max_occupancy != 8)
                $fatal(1, "OCCUPANCY_RANGE_FAILED");

        end

''' + s[end:]

s = change(
    s,
    '        $display("WORKLOAD=streaming");\n'
    '        $display("MEASURED_CYCLES=10000");',
    '''        $display("WORKLOAD=%s", workload);
        $display("MEASURED_CYCLES=%0d", measured_cycles);
        $display("MIN_OCCUPANCY=%0d", min_occupancy);
        $display("MAX_OCCUPANCY=%0d", max_occupancy);
        $display("FINAL_OCCUPANCY=%0d", occupancy);'''
)

Path("tb/tb_fifo_power_a09.sv").write_text(s)

# Create simulation script.

s = Path("scripts/run_power_streaming.sh").read_text()

s = change(
    s,
    "set -euo pipefail",
    '''set -euo pipefail
: "${FIFO_WORKLOAD:?Set FIFO_WORKLOAD}"

case "$FIFO_WORKLOAD" in
    streaming|fill_drain|idle) ;;
    *) exit 1 ;;
esac'''
)

s = s.replace(
    "tb/tb_fifo_power.sv",
    "tb/tb_fifo_power_a09.sv"
)

s = s.replace(
    "results/power_streaming",
    "results/a09_simulation/$FIFO_WORKLOAD"
)

s = s.replace(
    "_streaming.",
    "_activity."
)

s = change(
    s,
    '"+VCD=$FIFO_OUTPUT/${ARCH}_activity.vcd"',
    '"+WORKLOAD=$FIFO_WORKLOAD" \\\n'
    '        "+VCD=$FIFO_OUTPUT/${ARCH}_activity.vcd"'
)

s = change(
    s,
    "A/B STREAMING SIMULATION PASSED",
    "A/B $FIFO_WORKLOAD SIMULATION PASSED"
)

Path("scripts/run_a09_simulation.sh").write_text(s)

# Create OpenROAD Tcl script.

s = Path(
    "scripts/analyze_power_streaming.tcl"
).read_text()

s = change(
    s,
    "FIFO_ARCH FIFO_ACTIVITY_DIR",
    "FIFO_ARCH FIFO_ACTIVITY_DIR FIFO_WORKLOAD"
)

s = change(
    s,
    "${arch}_streaming_zero.vcd",
    "${arch}_activity_zero.vcd"
)

s = change(
    s,
    "Activity: streaming, gate-level zero-delay",
    "Activity: $::env(FIFO_WORKLOAD), gate-level zero-delay"
)

Path("scripts/analyze_power_a09.tcl").write_text(s)

# Create power analysis script.

s = Path("scripts/run_power_analysis.sh").read_text()

s = change(
    s,
    "set -euo pipefail",
    '''set -euo pipefail
: "${FIFO_WORKLOAD:?Set FIFO_WORKLOAD}"

case "$FIFO_WORKLOAD" in
    streaming|fill_drain|idle) ;;
    *) exit 1 ;;
esac'''
)

s = s.replace("_streaming.vcd", "_activity.vcd")
s = s.replace("_streaming.txt", "_activity.txt")
s = s.replace("_streaming_zero.vcd", "_activity_zero.vcd")

s = s.replace(
    "analyze_power_streaming.tcl",
    "analyze_power_a09.tcl"
)

s = s.replace(
    "results/power_analysis",
    "results/a09_power_analysis/$FIFO_WORKLOAD"
)

s = change(
    s,
    'python3 - "$FIFO_INPUT" "$FIFO_OUTPUT" <<\'PY\'',
    'python3 - "$FIFO_INPUT" "$FIFO_OUTPUT" '
    '"$FIFO_WORKLOAD" <<\'PY\''
)

s = change(
    s,
    '"workload": "streaming",',
    '"workload": sys.argv[3],'
)

s = change(
    s,
    '    if first is None or last <= first:',
    '''    if not re.search(
        r"\\$timescale\\s+1\\s*ps\\s+\\$end",
        source.read_text()
    ):
        raise RuntimeError(f"Unexpected VCD timescale: {source}")

    if first is not None and last is not None:
        if last - first != 200000000:
            raise RuntimeError(f"Unexpected VCD duration: {source}")

    if first is None or last <= first:'''
)

s = change(
    s,
    '        "normalized_file": destination.name,',
    '''        "normalized_file": destination.name,
        "normalized_sha256": hashlib.sha256(
            destination.read_bytes()
        ).hexdigest(),'''
)

s = change(
    s,
    '        -e "FIFO_ARCH=$ARCH" \\',
    '        -e "FIFO_ARCH=$ARCH" \\\n'
    '        -e "FIFO_WORKLOAD=$FIFO_WORKLOAD" \\'
)

Path("scripts/run_a09_power.sh").write_text(s)

print("A09_WORKLOAD_SCRIPTS_PREPARED")
