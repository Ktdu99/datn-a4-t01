from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

OUT = ROOT / "formal_src"
OUT.mkdir(exist_ok=True)

for arch, name in [
    ("A", "sync_fifo_count"),
    ("B", "sync_fifo_pointer")
]:

    source = ROOT / f"rtl/{name}.v"
    text = source.read_text()

    old = "    output reg                   underflow\n);"

    assert text.count(old) == 1

    ptr = "PTR_WIDTH-1:0" if arch == "A" else "PTR_WIDTH:0"

    ports = [
        "    output reg underflow,",
        f"    output wire [{ptr}] f_wr,",
        f"    output wire [{ptr}] f_rd,",
        "    output wire [DEPTH*DATA_WIDTH-1:0] f_mem"
    ]

    if arch == "A":
        ports[-1] += ","
        ports.append(
            "    output wire [CNT_WIDTH-1:0] f_count"
        )

    text = text.replace(
        old,
        "\n".join(ports) + "\n);",
        1
    )

    monitor = """
    assign f_wr = write_pointer;
    assign f_rd = read_pointer;

    genvar f_i;
    generate
        for (f_i = 0; f_i < DEPTH;
             f_i = f_i + 1) begin : formal_observe
            assign f_mem[
                f_i*DATA_WIDTH +: DATA_WIDTH
            ] = memory[f_i];
        end
    endgenerate
"""

    if arch == "A":
        monitor += """
    assign f_count = data_count;
"""

    assert text.count("endmodule") == 1

    text = text.replace(
        "endmodule",
        monitor + "\nendmodule",
        1
    )

    (OUT / f"{name}.v").write_text(text)

    print(f"FIFO {arch}: observation ports added")

negative = (OUT / "sync_fifo_pointer.v").read_text()

old = "assign full = same_address && different_phase;"

assert negative.count(old) == 1

negative = negative.replace(
    old,
    "assign full = same_address;",
    1
)

(OUT / "m07_sync_fifo_pointer.v").write_text(negative)

print("B01_FORMAL_PREPARATION_PASS")
