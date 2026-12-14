# Public Replication Package — New Exact Values and Formally Verified Lower Bounds for Van der Waerden Numbers

> **New Exact Off-Diagonal Values and Formally Verified Lower Bounds for Van der Waerden Numbers**
> *Author: Rodrigue ROLAND — ORCID: [0009-0007-1319-7083](https://orcid.org/0009-0007-1319-7083)*

This self-contained package contains all 12 explicit witness colorings, Lean 4 kernel proofs (`decide +kernel`), and a zero-dependency Python 3 verification suite accompanying the manuscript `PAPER_NEW_EXACT_VALUES_AND_LOWER_BOUNDS_VDW.pdf`.

## Summary of the 12 Verified Results

1. **Three new exact off-diagonal values (SAT witnesses + exhaustive GPU UNSAT):**
   - OEIS `A217008`: `w(10; 2^7, 3, 3, 3) = 56` and `w(11; 2^8, 3, 3, 3) = 58` (previously untouched since Dec 2012)
   - Ahmed (2009) family: `w(6; 2, 2, 2, 3, 3, 4) = 67` (open for 17 years)
2. **Two new diagonal $k = 4$ lower-bound records (Leaps in Bounds PR #510):**
   - `W(7, 4) >= 10,890` (`+24` over `10,866`)
   - `W(9, 4) >= 32,239` (`+106` over `32,133`)
3. **Seven consecutive new off-diagonal lower bounds on `w(2; 3, t)` (`31 <= t <= 37`, `+29` cumulative gain, Lean 4 `decide +kernel`):**
   - `w(2; 3, 31) > 954`, `w(2; 3, 32) > 1014`, `w(2; 3, 33) > 1088` (`+5` over Palomar `1083`), `w(2; 3, 34) > 1150`, `w(2; 3, 35) > 1212`, `w(2; 3, 36) > 1267`, `w(2; 3, 37) > 1341`.

## Quick Verification

```bash
python verify_all_12_records.py
```

To independently verify all 7 Lean 4 kernel certificates (`decide +kernel`, zero `sorry`, zero `native_decide`):

```bash
lean certificates/StandaloneKernelCerts.lean
```
