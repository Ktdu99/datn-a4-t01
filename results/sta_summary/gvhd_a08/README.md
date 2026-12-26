# GVHD A08 - Multi-corner post-route timing validation

## Source

Original committed OpenLane signoff reports.

Source commit:
772a9d6a9d40e6ede00dc02c1c281ce354acaa03

## Evaluation conditions

- PDK: SKY130A
- Standard cell library: sky130_fd_sc_hd
- Clock period: 20 ns
- Clock frequency: 50 MHz
- PVT corners: SS, TT, FF
- Parasitic corners: min, nom, max
- Total evaluated combinations: 18

## Results

| PVT | Setup A (ns) | Setup B (ns) | Hold A (ns) | Hold B (ns) |
|---|---:|---:|---:|---:|
| SS | 10.88 | 11.28 | 0.88 | 0.81 |
| TT | 13.33 | 13.37 | 0.34 | 0.30 |
| FF | 14.22 | 14.20 | 0.13 | 0.09 |

Both architectures meet setup and hold requirements
at 50 MHz in all nine PVT-RC combinations.

FIFO A has three slew violations at SS with max RC.
FIFO B has no slew violations in the evaluated combinations.

Both architectures have six fanout violations per combination.
No maximum capacitance violations were reported.

## Evidence files

- a08_pvt_rc.csv: All 18 evaluation combinations
- a08_pvt_worst.csv: Worst slack per PVT corner
- a08_slew_violations.csv: Detailed slew violations
- extract_a08.py: Report extraction script
- a08_extraction.log: Extraction and validation log
- a08_sources.sha256: Checksums of the 26 source files
- source_commit.txt: Original source commit

## Validation status

A08_SETUP_HOLD_50MHZ_PASS
A08_EXTRACTION_PASS

This validation extracts existing OpenLane reports.
It does not constitute a new physical implementation run
or a complete signoff certification.
