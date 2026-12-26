module fifo_formal (
    input wire clk,
    input wire rst_n,
    input wire wr_en,
    input wire rd_en,
    input wire [7:0] wr_data,

    output wire a_full,
    output wire a_empty,

    output wire [4:0] occupancy,
    output wire [4:0] pointer_distance,

    output wire state_ok,
    output wire memory_ok,
    output wire outputs_equal,
    output wire invariant_ok
);

    wire [7:0] a_data, b_data;

    wire a_overflow, a_underflow;
    wire b_full, b_empty;
    wire b_overflow, b_underflow;

    wire [3:0] a_wr, a_rd;
    wire [4:0] b_wr, b_rd;
    wire [4:0] a_count;

    wire [127:0] a_mem, b_mem;

    sync_fifo_count #(
        .DATA_WIDTH(8),
        .DEPTH(16)
    ) dut_a (
        .clk(clk),
        .rst_n(rst_n),
        .wr_en(wr_en),
        .rd_en(rd_en),
        .wr_data(wr_data),
        .rd_data(a_data),
        .full(a_full),
        .empty(a_empty),
        .overflow(a_overflow),
        .underflow(a_underflow),
        .f_wr(a_wr),
        .f_rd(a_rd),
        .f_count(a_count),
        .f_mem(a_mem)
    );

    sync_fifo_pointer #(
        .DATA_WIDTH(8),
        .DEPTH(16)
    ) dut_b (
        .clk(clk),
        .rst_n(rst_n),
        .wr_en(wr_en),
        .rd_en(rd_en),
        .wr_data(wr_data),
        .rd_data(b_data),
        .full(b_full),
        .empty(b_empty),
        .overflow(b_overflow),
        .underflow(b_underflow),
        .f_wr(b_wr),
        .f_rd(b_rd),
        .f_mem(b_mem)
    );

    assign occupancy = a_count;

    assign pointer_distance = b_wr - b_rd;

    assign state_ok =
        (a_count <= 5'd16) &&
        (a_count == pointer_distance) &&
        (a_wr == b_wr[3:0]) &&
        (a_rd == b_rd[3:0]);

    wire [15:0] valid_memory_equal;

    genvar i;

    generate
        for (i = 0; i < 16; i = i + 1)
        begin : check_memory

            localparam [3:0] ADDRESS = i;

            wire [3:0] offset;

            assign offset = ADDRESS - a_rd;

            assign valid_memory_equal[i] =
                ({1'b0, offset} >= a_count) ||
                (a_mem[i*8 +: 8] ==
                 b_mem[i*8 +: 8]);

        end
    endgenerate

    assign memory_ok = &valid_memory_equal;

    assign outputs_equal =
        (a_full == b_full) &&
        (a_empty == b_empty) &&
        (a_overflow == b_overflow) &&
        (a_underflow == b_underflow) &&
        (a_data == b_data);

    assign invariant_ok =
        state_ok &&
        memory_ok &&
        outputs_equal;

endmodule
