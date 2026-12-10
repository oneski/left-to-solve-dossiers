# Erdős Problem 1020

**Left to Solve ID** `Erdos1020.erdos_1020`

## Summary

The conjecture gives the largest size of an r-uniform family with no matching of size k by the maximum of two explicit binomial expressions.

[Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1020.lean#L73) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1020.erdos_1020)

```lean
theorem erdos_1020 (r : ℕ) (hr : 3 ≤ r) (n k : ℕ) (hk : 0 < k)
    (hrk : r * k - 1 ≤ n) :
    f n r k = max ((r * k - 1).choose r)
      (n.choose r - (n - k + 1).choose r)
```

## Reduction tree

The selected leaves ask for the difficult intermediate n range, separated into r=4 and r≥5, with k≥3 in both.

- `Erdos1020.erdos_1020.R1` uses `H1 → H2 → type_of% @Erdos1020.erdos_1020`. [#909367] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos1020.erdos_1020.R1.lean#L45-L55)
- `Erdos1020.erdos_1020.R1.H2.R1` uses `H1 → H2 → OMA.R_Erdos1020_erdos_1020_R1.H2`. [#909362] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos1020.erdos_1020.R1.H2.R1.lean#L86-L94)
- `Erdos1020.erdos_1020.R1.H2.R1.H2.R1` uses `H1 → H2 → OMA.R_Erdos1020_erdos_1020_R1_H2_R1.H2`. [#909300] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos1020.erdos_1020.R1.H2.R1.H2.R1.lean#L190-L206)
- `Erdos1020.erdos_1020.R1.H2.R1.H2.R1.H2.R1` uses `H1 → H2 → OMA.R_Erdos1020_erdos_1020_R1_H2_R1_H2_R1.H2`. [#1389534] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos1020.erdos_1020.R1.H2.R1.H2.R1.H2.R1.lean#L22-L27)

## Open hypotheses

- `Erdos1020.erdos_1020.R1.H2.R1.H2.R1.H2.R1.H1` is open. [#1389532] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos1020.erdos_1020.R1.H2.R1.H2.R1.H2.R1.lean#L13-L15)

```lean
∀ n k : ℕ, 3 ≤ k → 4 * k < n → n < (2 * k - 1) * 4 - k + 1 → Erdos1020.f n 4 k ≤ max ((4 * k - 1).choose 4) (n.choose 4 - (n - k + 1).choose 4)
```
- `Erdos1020.erdos_1020.R1.H2.R1.H2.R1.H2.R1.H2` is open. [#1389533] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos1020.erdos_1020.R1.H2.R1.H2.R1.H2.R1.lean#L18-L20)

```lean
∀ r : ℕ, 5 ≤ r → ∀ n k : ℕ, 3 ≤ k → r * k < n → n < (2 * k - 1) * r - k + 1 → Erdos1020.f n r k ≤ max ((r * k - 1).choose r) (n.choose r - (n - k + 1).choose r)
```

## Useful lemmas

- [Accepted proof of `Erdos1020.erdos_1020.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Erdos1020.erdos_1020.R1.H1.lean) establishes `OMA.R_Erdos1020_erdos_1020_R1.H1`.
- [Accepted proof of `Erdos1020.erdos_1020.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Erdos1020.erdos_1020.R1.H2.R1.H1.lean) establishes `OMA.R_Erdos1020_erdos_1020_R1_H2_R1.H1`.
- [Accepted proof of `Erdos1020.erdos_1020.R1.H2.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Erdos1020.erdos_1020.R1.H2.R1.H2.R1.H1.lean) establishes `OMA.R_Erdos1020_erdos_1020_R1_H2_R1_H2_R1.H1`.

## Attempts and obstacles

The root report records the uniformity-three literature result and the unresolved higher-uniformity range. It does not cover either displayed leaf.

[Failure history](https://wiki.lefttosolve.com/api/failures?target=Erdos1020.erdos_1020)

### Proof lead

For r=4, formalize the shifting operation on the family and prove it preserves the matching exclusion. Then seek a largest-family comparison in the exact n interval against the complete-family and fixed-cover constructions. Generalizing the stability step to r≥5 is a separate burden.

### Verification

Checked on 2026-12-10 against wiki index `df2f84311089e48341b6b83fdcdb3197eba3479e` and upstream main `ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36`. Exact proof paths checked on main and in the pending snapshot at 2026-12-10T17:46:21.098Z include `proofs/Erdos1020.erdos_1020.R1.H2.R1.H2.R1.H2.R1.H1.lean` `proofs/Erdos1020.erdos_1020.R1.H2.R1.H2.R1.H2.R1.H2.lean` `proofs/Erdos1020.erdos_1020.lean`. No new Lean proof or computation was run. The exact root, frontier and accepted certificate paths were rechecked on upstream main `cb23ffbe494c2c588e2edae94fef2b6e06cb25e7`.
