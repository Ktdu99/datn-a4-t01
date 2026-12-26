# GVHD B01 — FIFO Functional and Formal Verification

## Configuration

- Data width: 8 bits
- FIFO depth: 16 entries
- Simulator: Icarus Verilog 12.0
- Formal verification: Yosys 0.52

## Mutation testing

- Original RTL baseline: 2/2 passed.
- Introduced mutations: 12.
- Seeds: 1 and 20260924.
- Detected mutations: 12/12.
- Detected simulation runs: 24/24.
- Mutation score: 100% for the selected mutation set.

## Formal verification

- Reset base proof: PASS.
- Inductive step proof: PASS.
- Empty and full state consistency checks: PASS.
- Negative control M07: failure detected as expected.

The proof establishes equivalence of full, empty,
overflow, underflow and rd_data after reset,
for the synchronous RTL model at depth 16 and width 8.

## Seed correction

- Seeds: 1, 2, 3, 4, 5 and 20260924.
- Random cycles per run: 10000.
- Compared regression pairs: 12/12 MATCH.
- Compared waveform pairs: 12/12 MATCH.
- Functional errors: 0.
- The original random generator invocation is unchanged.

## Evidence

The rtl and tb directories preserve the original inputs
from the source commit recorded in source_commit.txt.

The seed_src directory contains the corrected testbenches.

The formal_src directory contains instrumented RTL
copies and the formal proof scripts.

Raw logs, CSV summaries and compressed waveforms are
stored under results/gvhd_b01.

The original baseline RTL is unchanged.

## Replay

Copy this entire directory to a separate writable
workspace before executing the following commands.

    sha256sum -c manifest.sha256
    sha256sum -c results/gvhd_b01/source_inputs.sha256
    python3 scripts/run_b01_mutation.py
    python3 scripts/prepare_b01_formal.py
    yosys -s formal_src/base.ys
    yosys -s formal_src/induction.ys
    yosys -s formal_src/witness.ys
    yosys -s formal_src/negative_control.ys
    python3 scripts/fix_b01_seed.py
    python3 scripts/check_b01_seed.py
    python3 scripts/check_b01_seed_vcd.py

The negative-control formal proof is expected to fail
with a counterexample and return a nonzero exit code.

Replay results are generated in the copied workspace,
not in the archived evidence directory.
