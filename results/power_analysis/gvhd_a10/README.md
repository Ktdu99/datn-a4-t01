# GVHD A10 - Instance-level power analysis

## Experiment conditions

- Technology: SKY130A
- Standard cell library: sky130_fd_sc_hd
- PVT: TT, 25 C, 1.80 V
- Clock frequency: 50 MHz
- Workload: streaming
- Observation time: 200 us
- Parasitics: nominal SPEF
- Activity source: validated A09 VCD files
- Source commit: see source_commit.txt

## Classification method

Cell instances were classified using DEF connectivity
and OpenSTA instance-level power reports.

Groups:
1. Clock distribution network
2. Registers
3. Remaining logic
4. Physical-only cells

Clock buffers were selected using clock-net connectivity,
not merely the standard-cell name.

## Main results

| Metric | FIFO A | FIFO B |
|---|---:|---:|
| Clock buffers | 17 | 17 |
| Registers | 151 | 148 |
| Clock switching power (uW) | 96.174 | 94.700 |
| Clock switching share (%) | 47.39 | 44.77 |
| Register internal power (uW) | 315.745 | 309.002 |
| Register total power (uW) | 334.575 | 321.164 |
| Remaining logic total power (uW) | 204.922 | 216.369 |

The read_pointer[0] path was traced in both DEF files.

In FIFO B, buffer _426_ contributes 5.785 uW
of switching power.

The estimated register-count contribution is 6.264 uW,
based on the average internal power per register in FIFO B.

This is an estimate, not an isolated measurement.

## Evidence

- streaming/: raw OpenSTA instance power reports
- a10_instance_classification.csv: instance classification
- a10_power_groups.csv: group power totals
- a10_power_comparison.csv: A/B comparison
- a10_power_validation.csv: reconciliation checks
- a10_read_pointer_path.csv: pointer path evidence
- a10_summary.log: execution and validation summary
- environment/: environment evidence
- scripts/: analysis and extraction scripts

## Validation

All 24 power reconciliation checks passed.
The original A09 total power reports were matched.

Final status: A10_ALL_VALIDATION_PASS

## Reproduction

Use the source commit recorded in source_commit.txt.

Verify source_inputs.sha256 from the repository root.
Prepare an isolated workspace containing the required inputs.

Extract the A09 streaming VCD files into activity/streaming/
using their original uncompressed filenames.

Verify activity.sha256.

Copy the supplied scripts into the workspace scripts directory.

Configure FIFO_IMAGE and FIFO_PDK using the pinned environment.

Run scripts/run_a10_power.sh and scripts/summarize_a10.py.

Compare the generated CSV files and validation status.
