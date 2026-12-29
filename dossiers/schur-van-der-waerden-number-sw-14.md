# The Schur-van der Waerden number SW(14): is it 379?

**Left to Solve ID** `schur-van-der-waerden-number-sw-14`

Prove 379 is the first positive length forcing a red Schur triple or a blue progression of length fourteen. [Wiki](https://wiki.lefttosolve.com/problem/schur-van-der-waerden-number-sw-14) · [Lean root record](https://github.com/lefttosolve2/open-math-agents/blob/8ad46a3beab31dd65a6bb4f24442e97f2b657bf8/statements/schur-van-der-waerden-number-sw-14.lean#L54-L55) [#4080685]

## Reduction and accepted work

The frontier points directly to [`OMA.S_schur_van_der_waerden_number_sw_14.main`](https://github.com/lefttosolve2/open-math-agents/blob/8ad46a3beab31dd65a6bb4f24442e97f2b657bf8/statements/schur-van-der-waerden-number-sw-14.lean#L54-L55) [#4080685]. No child reductions or accepted root proof appear in the brief.

## Remaining Lean goal

Open leaf `schur-van-der-waerden-number-sw-14` is the root above. Indexed statement or extract [#4080685] 

```lean
IsLeast {N : ℕ | 0 < N ∧ Forces 14 N} 379
```

## Proof lead

Proposed approach (unverified) — Check the period-29 candidate through 378, including doubled summands. For 379 encode each Schur triple as a clause forbidding all-red and every progression of positive step at most 29 as a clause forbidding all-blue. Require a checked contradiction certificate and transfer the lower witness by restriction.

## Verification

2026-12-28 · Wiki index `8ad46a3beab31dd65a6bb4f24442e97f2b657bf8`. Checked the brief and frontier against pinned declaration records only. No source replay or Lean compilation.
