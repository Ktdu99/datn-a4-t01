# GVHD A07 - PPA Sensitivity Analysis

## Experimental scope

Five implementation configurations were evaluated for
each FIFO architecture using the same RTL specification,
SKY130A PDK, standard-cell library and AREA 0 strategy.

| Case | Clock period (ns) | Placement density |
|------|-------------------|-------------------|
| C0   | 20                | 0.45              |
| C1   | 20                | 0.40              |
| C2   | 20                | 0.50              |
| C3   | 5                 | 0.45              |
| C4   | 4                 | 0.45              |

All ten implementations completed the RTL-to-GDSII flow.

## Analysis conditions

- SKY130A, sky130_fd_sc_hd
- TT, 25 degrees Celsius, 1.80 V
- Nominal SPEF
- Common evaluation frequency: 50 MHz
- Fixed I/O delay: 4 ns
- Clock uncertainty: 0.25 ns
- Streaming activity duration: 200 us
- 10000 accepted writes and 10000 accepted reads

The proportional I/O timing analysis uses 20 percent
of the corresponding clock period.

## Evidence

- source_commit.txt: source revision
- environment/: environment and source checksums
- openlane/: implementation configurations and artifacts
- logs/: physical implementation logs
- analysis/: post-route analysis inputs
- scripts/: experimental scripts
- evidence/a07_matrix.csv: experimental matrix
- evidence/a07_physical_summary.csv: physical results
- evidence/a07_ppa_all.csv: all PPA results
- evidence/a07_ppa_ranges.csv: minimum and maximum values
- evidence/a07_ppa_summary.log: validation summary

The environment setup file records the paths used on
the experimental machine. These paths must be adapted
when reproducing the experiment on another machine.

## Findings

FIFO B maintains a 3.18 percent reduction in mapped
cell area across all five configurations.

The observed timing and streaming power ranges overlap.
The results do not establish a clear overall timing
or power advantage for either architecture.

The analysis is limited to the investigated configurations.
