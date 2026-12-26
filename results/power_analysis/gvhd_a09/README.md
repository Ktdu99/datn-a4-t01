# GVHD A09 - Multi-workload power analysis

## Source

Source commit:
f0b460e632d644a7bdca23ef5805e3297c22d0df

## Experimental conditions

- SKY130A, sky130_fd_sc_hd
- FIFO configuration: 16 x 8 bits
- TT, 25 C, 1.80 V
- Nominal SPEF
- Clock frequency: 50 MHz
- Measurement window: 10000 cycles, 200 us
- Gate-level zero-delay VCD

## Estimated power results

| Workload | FIFO A (mW) | FIFO B (mW) | B reduction (%) |
|---|---:|---:|---:|
| Streaming | 0.7157553 | 0.7122506 | 0.4897 |
| Fill-drain | 0.6133444 | 0.5959647 | 2.8336 |
| Idle | 0.5729963 | 0.5613795 | 2.0274 |

The percentages are calculated using unrounded values
from the original power reports.

## Evidence

- CSV summaries containing the six power estimates.
- Original simulation and power analysis logs.
- Compressed normalized VCD files.
- Activity metadata and Docker image IDs.
- Additional workload testbench and scripts.
- Source input checksums.
- OpenLane nominal-RC power reports without VCD.

## Reproduction

Use the original source commit and pinned EDA environment.
The streaming workload uses the original project scripts.

For the added workloads, use prepare_a09.py followed by
fix_a09_mode.py in a separate workspace containing the
original inputs, or use the included prepared testbench
and A09 scripts directly.

## Validation

A09_STREAMING_REFERENCE_MATCH
A09_ACTIVITY_HASH_VALIDATION_PASS
A09_ALL_WORKLOADS_PASS

## Scope

The reported values are model-based power estimates for
the evaluated workloads and physical implementations.
They do not establish universal power superiority.
