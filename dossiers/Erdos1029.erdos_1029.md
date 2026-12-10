# Erdős Problem 1029

**Left to Solve ID** `Erdos1029.erdos_1029`

## Summary

The conjecture asks whether the diagonal Ramsey number divided by k·2^(k/2) tends to infinity.

[Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1029.lean#L48) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1029.erdos_1029)

```lean
theorem erdos_1029 :
    Tendsto (fun k : ℕ ↦ (SimpleGraph.diagonalRamsey k : ℝ) /
      ((k : ℝ) * (2 : ℝ) ^ ((k : ℝ) / 2))) atTop atTop
```

## Reduction tree

The two leaves split even clique size modulo four. Each needs a finite distribution on graphs and a dependency-controlled family of exceptional events whose avoidance bounds the number of homogeneous k-sets.

- `Erdos1029.erdos_1029.R1` uses `H1 → H2 → type_of% @Erdos1029.erdos_1029`. [#909491] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos1029.erdos_1029.R1.lean#L160-L169)
- `Erdos1029.erdos_1029.R1.H1.R1` uses `H1 → H2 → OMA.R_Erdos1029_erdos_1029_R1.H1`. [#909442] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos1029.erdos_1029.R1.H1.R1.lean#L129-L138)
- `Erdos1029.erdos_1029.R1.H1.R1.H2.R1` uses `H1 → H2 → OMA.R_Erdos1029_erdos_1029_R1_H1_R1.H2`. [#909420] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos1029.erdos_1029.R1.H1.R1.H2.R1.lean#L55-L76)
- `Erdos1029.erdos_1029.R1.H2.R1` uses `H1 → H2 → OMA.R_Erdos1029_erdos_1029_R1.H2`. [#909469] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos1029.erdos_1029.R1.H2.R1.lean#L129-L138)
- `Erdos1029.erdos_1029.R1.H2.R1.H2.R1` uses `H1 → H2 → OMA.R_Erdos1029_erdos_1029_R1_H2_R1.H2`. [#909456] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos1029.erdos_1029.R1.H2.R1.H2.R1.lean#L54-L75)

## Open hypotheses

- `Erdos1029.erdos_1029.R1.H1.R1.H2.R1.H2` is open. [#909418] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos1029.erdos_1029.R1.H1.R1.H2.R1.lean#L34-L47)
- `Erdos1029.erdos_1029.R1.H2.R1.H2.R1.H2` is open. [#909454] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos1029.erdos_1029.R1.H2.R1.H2.R1.lean#L33-L46)

## Useful lemmas

- [Accepted proof of `Erdos1029.erdos_1029.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Erdos1029.erdos_1029.R1.H1.R1.H1.lean) establishes `OMA.R_Erdos1029_erdos_1029_R1_H1_R1.H1`.
- [Accepted proof of `Erdos1029.erdos_1029.R1.H1.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Erdos1029.erdos_1029.R1.H1.R1.H2.R1.H1.lean) establishes `OMA.R_Erdos1029_erdos_1029_R1_H1_R1_H2_R1.H1`.
- [Accepted proof of `Erdos1029.erdos_1029.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Erdos1029.erdos_1029.R1.H2.R1.H1.lean) establishes `OMA.R_Erdos1029_erdos_1029_R1_H2_R1.H1`.
- [Accepted proof of `Erdos1029.erdos_1029.R1.H2.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Erdos1029.erdos_1029.R1.H2.R1.H2.R1.H1.lean) establishes `OMA.R_Erdos1029_erdos_1029_R1_H2_R1_H2_R1.H1`.

## Attempts and obstacles

The reports note that a candidate comparison between off-diagonal and diagonal values fails for exact small values, and that one previous parity split preserved the essential target bound.

[Failure history](https://wiki.lefttosolve.com/api/failures?target=Erdos1029.erdos_1029)

### Proof lead

For each exact branch, build the trial graph distribution and count which k-sets can share dependence. Prove the numerical event bound in the required scale a*k*2^(k/2), keeping the same fixed a while s grows. A standard deletion bound with a fixed coefficient cannot give every a.

### Verification

Checked on 2026-12-10 against wiki index `df2f84311089e48341b6b83fdcdb3197eba3479e` and upstream main `ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36`. Exact proof paths checked on main and in the pending snapshot at 2026-12-10T17:46:21.098Z include `proofs/Erdos1029.erdos_1029.R1.H1.R1.H2.R1.H2.lean` `proofs/Erdos1029.erdos_1029.R1.H2.R1.H2.R1.H2.lean` `proofs/Erdos1029.erdos_1029.lean`. No new Lean proof or computation was run. The exact root, frontier and accepted certificate paths were rechecked on upstream main `cb23ffbe494c2c588e2edae94fef2b6e06cb25e7`.
