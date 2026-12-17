# Public Replication Package — New Exact Values and Formally Verified Lower Bounds for Van der Waerden Numbers (v2.0.0)

> **New Exact Off-Diagonal Values and Formally Verified Lower Bounds for Van der Waerden Numbers**
> *Author: Rodrigue ROLAND — ORCID: [0009-0007-1319-7083](https://orcid.org/0009-0007-1319-7083)*

This self-contained package contains all **15 explicit witness colorings**, Lean 4 kernel proofs (`decide +kernel`), and zero-dependency Python 3 verification scripts accompanying the manuscript `PAPER_NEW_EXACT_VALUES_AND_LOWER_BOUNDS_VDW.pdf` (**Version 2.0**, extending v1.0.1 with three additional exact values on OEIS `A217008`: `a(9) = 60`, `a(10) = 62`, and `a(11) = 64`).

## Summary of the 15 Verified Results

1. **Six exact off-diagonal evaluations (maximal SAT witnesses + exhaustive GPU UNSAT refutations, 0 omitted leaves):**
   - OEIS `A217008` ($w(j + 3; 2^j, 3, 3, 3)$, extending `j = 0..6` from Dec 2012 through `j = 11`):
     - `a(7) = w(10; 2^7, 3, 3, 3) = 56` *(independently confirmed; first proposed in OEIS draft by O. J. Khamaisi, Dec 2, 2026)*
     - `a(8) = w(11; 2^8, 3, 3, 3) = 58` *(new)*
     - `a(9) = w(12; 2^9, 3, 3, 3) = 60` *(new in v2.0)*
     - `a(10) = w(13; 2^10, 3, 3, 3) = 62` *(new in v2.0)*
     - `a(11) = w(14; 2^11, 3, 3, 3) = 64` *(new in v2.0; 174.98 trillion nodes / 47.31 effective bits)*
   - Ahmed (2009) family: `w(6; 2, 2, 2, 3, 3, 4) = 67` *(new; open for 17 years)*
2. **Two new diagonal $k = 4$ lower-bound records (Leaps in Bounds PR #510):**
   - `W(7, 4) >= 10,890` (`+24` over `10,866`)
   - `W(9, 4) >= 32,239` (`+106` over `32,133`)
3. **Seven consecutive new off-diagonal lower bounds on `w(2; 3, t)` (`31 <= t <= 37`, `+29` cumulative gain, Lean 4 `decide +kernel`):**
   - `w(2; 3, 31) > 954`, `w(2; 3, 32) > 1014`, `w(2; 3, 33) > 1088` (`+5` over Palomar `1083`), `w(2; 3, 34) > 1150`, `w(2; 3, 35) > 1212`, `w(2; 3, 36) > 1267`, `w(2; 3, 37) > 1341`.

## Quick Verification

Verify all 15 witnesses from first principles (zero dependencies):

```bash
python verify_all_records.py
```

*(The original v1.0 script `verify_all_12_records.py` is also retained for backwards compatibility.)*

To independently verify all 7 Lean 4 kernel certificates (`decide +kernel`, zero `sorry`, zero `native_decide`):

```bash
lean certificates/StandaloneKernelCerts.lean
```
