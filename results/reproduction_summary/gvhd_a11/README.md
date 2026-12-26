# GVHD A11 - Reproduction Evidence

## Scope

This evidence documents four RTL-to-GDSII reproduction
runs performed on the same development computer
on 25 December 2026.

| Run | Source commit | Elapsed (s) | Metrics matched |
|-----|---------------|-------------|-----------------|
| 1 | da04036 | 463 | 22/22 |
| 2 | da04036 | 351 | 22/22 |
| 3 | da04036 | 292 | 22/22 |
| 4 | 7c6c9fd | 327 | 22/22 |

All four runs used the same pinned OpenLane version,
Docker image, SKY130A PDK and standard-cell library.

## Evidence

- runs/run_1: original first reproduction run
- runs/run_2: original second reproduction run
- runs/run_3: reproduction using separately downloaded
  OpenLane and PDK
- runs/run_4: reproduction from a clean GitHub clone
- a11_runs.csv: run summary
- a11_metric_checks.csv: all metric comparisons
- validate_a11.py: evidence revalidation script
- a11_summary.log: revalidation results
- manifest.sha256: evidence package checksums

Original logs and reports are preserved without modification.

Each run contains the original validation script and
SHA-256 checksums of the archived source evidence.

The repeated validation covers 22 metrics per run,
giving 88 comparisons across four runs.

This evidence confirms repeatability within the tested
development environment. Independent reproduction on
another physical computer was not performed because
another test computer was unavailable.

The matched Fmax metric refers to register-to-register
timing. Matching reference values does not establish
manufacturing readiness.

