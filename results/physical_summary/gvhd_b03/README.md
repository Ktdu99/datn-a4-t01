# GVHD B03 - Clock Tree Synthesis Investigation

## Objective

Investigate clock fanout violations in synchronous FIFO A and B
while retaining the maximum fanout constraint of 10.

## Experiment

- Data width: 8 bits.
- FIFO depth: 16.
- Clock period: 20 ns.
- Technology: SKY130A.
- Standard cell library: sky130_fd_sc_hd.
- Synthesis strategy: AREA 0.
- Placement density: 0.45.
- CTS sink clustering sizes: 25, 10 and 5.
- Total physical implementation runs: 6.

## Results

All six physical implementation runs completed.

The root clock buffer drives 16 downstream clock buffers
and no registers directly.

Each design contains 17 CTS buffers and 6 fanout violations.

Reducing CTS_SINK_CLUSTERING_SIZE from 25 to 10 and 5
did not change the mapped clock tree, final netlist,
DEF, cell area, clock skew or estimated power.

Nominal clock skew: 0.06 ns.

For FIFO A and FIFO B respectively:

- Worst setup slack: 10.88 and 11.28 ns.
- Worst hold slack: 0.13 and 0.09 ns.
- Nonphysical cell area: 8873.5104 and 8744.6368 um2.
- CTS buffer area: 245.2352 um2 for each design.
- CTS buffer power: 176.257347 and 174.716555 uW.
- Total streaming power: 0.7157553 and 0.7122506 mW.

All six layouts have zero Magic DRC, LVS and routing violations.

All 18 multicorner RC timing summaries satisfy setup and hold.

The power experiments use gate-level zero-delay activity,
10000 accepted writes, 10000 accepted reads, a 200 us
activity window, 50 MHz, TT, 25 C and 1.80 V.

## Evidence

- evidence/b03_clock_tree_summary.csv
- evidence/b03_clock_tree_detail.csv
- evidence/b03_area_summary.csv
- evidence/b03_signoff_summary.csv
- evidence/b03_power_summary.csv
- evidence/b03_final_validation.log
- openlane/: Configuration and final implementation files.
- scripts/: Experiment and validation scripts.
- analysis/: Exact modified power analysis Tcl files.

## Validation

Run:

    python3 scripts/validate_b03_final.py

Expected:

    B03_FINAL_VALIDATION_PASS

## Limitation

The six fanout violations remain in each design.

The investigation does not establish a violation-free
clock network or complete electrical signoff.

The unchanged fanout constraint is 10.
