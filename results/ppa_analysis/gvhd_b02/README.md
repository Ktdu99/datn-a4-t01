# GVHD B02 — FIFO Area Scaling with Depth

## Experimental conditions

- Data width: 8 bits
- FIFO depths: 8, 16 and 32 entries
- Technology: SKY130A
- Standard-cell library: sky130_fd_sc_hd
- Synthesis strategy: AREA 0
- Clock period: 20 ns
- Target frequency: 50 MHz
- Pinned OpenLane and PDK versions

Six synthesis runs were performed.

## State-bit formulas

For D = 2^n:

- Count-based FIFO A: 3n + 1 management bits.
- Extended-pointer FIFO B: 2n + 2 management bits.
- Management-bit reduction: n - 1.

## Synthesis results

| Depth | FF A | FF B | Cells A | Cells B | Area A (um2) | Area B (um2) | Area reduction |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8 | 84 | 82 | 336 | 329 | 3972.5600 | 3907.4976 | 1.64% |
| 16 | 151 | 148 | 600 | 573 | 7130.5888 | 6904.1216 | 3.18% |
| 32 | 282 | 278 | 1170 | 1098 | 13467.9168 | 13065.0304 | 2.99% |

## Validation

- Synthesis runs: 6/6 completed.
- Netlist/stat consistency: 6/6 MATCH.
- Predicted/measured flip-flop counts: 6/6 MATCH.
- D16 baseline cell and area results: MATCH.
- Original source inputs: unchanged.

## Interpretation

Architecture B reduces mapped cell area at all three tested depths.

The absolute area reduction increases with depth.

The relative area reduction is not monotonically decreasing:
1.64%, 3.18% and 2.99%.

The experiment concerns synthesis results only.
No additional physical implementation or power results
are claimed for depths 8 and 32.

## Evidence

Raw synthesis logs, mapped netlists, configurations,
CSV files and reports are stored under results/gvhd_b02.

## Replay

Copy this entire evidence package into a separate writable
workspace.

Verify manifest.sha256 and results/gvhd_b02/source_inputs.sha256.

The synthesis script uses the existing pinned EDA environment
through $HOME/fifo_latest_full_reproduction.txt.

Run:

    python3 scripts/prepare_b02.py
    bash scripts/run_b02_synth.sh 16
    bash scripts/run_b02_synth.sh 8
    bash scripts/run_b02_synth.sh 32
    python3 scripts/collect_b02.py
    python3 scripts/analyze_b02_cells.py

