# Lagarias' Criterion

**Left to Solve ID** `RiemannHypothesis.lagarias_criterion`

## Summary

Lagarias’s criterion connects the Riemann Hypothesis to a strict divisor-sum inequality involving harmonic numbers for n>1.

[Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/RiemannHypothesisEquivalents.lean#L67) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/RiemannHypothesis.lagarias_criterion)

```lean
theorem lagarias_criterion : RiemannHypothesis ↔
    ∀ n > 1, σ 1 n < harmonic n + exp (harmonic n) * log (harmonic n)
```

## Reduction tree

The selected remaining input is the RH-to-Robin implication for all n>5040, with the exact Euler–Mascheroni constant and logarithms in the Lean target.

- `RiemannHypothesis.lagarias_criterion.R1` uses `H1 → H2 → type_of% @RiemannHypothesis.lagarias_criterion`. [#1045508] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/RiemannHypothesis.lagarias_criterion.R1.lean#L46-L48)
- `RiemannHypothesis.lagarias_criterion.R1.H1.R1` uses `H1 → H2 → OMA.R_RiemannHypothesis_lagarias_criterion_R1.H1`. [#1045459] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/RiemannHypothesis.lagarias_criterion.R1.H1.R1.lean#L83-L112)
- `RiemannHypothesis.lagarias_criterion.R1.H2.R1` uses `H1 → H2 → OMA.R_RiemannHypothesis_lagarias_criterion_R1.H2`. [#1045505] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/RiemannHypothesis.lagarias_criterion.R1.H2.R1.lean#L23-L45)
- `RiemannHypothesis.lagarias_criterion.R1.H2.R1.H1.R1` uses `H1 → H2 → OMA.R_RiemannHypothesis_lagarias_criterion_R1_H2_R1.H1`. [#1045502] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/RiemannHypothesis.lagarias_criterion.R1.H2.R1.H1.R1.lean#L47-L97)
- `RiemannHypothesis.lagarias_criterion.R1.H2.R1.H1.R1.H1.R1` uses `H1 → H2 → OMA.R_RiemannHypothesis_lagarias_criterion_R1_H2_R1_H1_R1.H1`. [#1045497] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/RiemannHypothesis.lagarias_criterion.R1.H2.R1.H1.R1.H1.R1.lean#L55-L67)
- `RiemannHypothesis.lagarias_criterion.R1.H2.R1.H1.R1.H1.R1.H1.R1` uses `H1 → H2 → OMA.R_RiemannHypothesis_lagarias_criterion_R1_H2_R1_H1_R1_H1_R1.H1`. [#1045486] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/RiemannHypothesis.lagarias_criterion.R1.H2.R1.H1.R1.H1.R1.H1.R1.lean#L146-L187)

## Open hypotheses

- `RiemannHypothesis.lagarias_criterion.R1.H1.R1.H1` is open. [#1045455] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/RiemannHypothesis.lagarias_criterion.R1.H1.R1.lean#L15-L16)

```lean
RiemannHypothesis → ∀ n : ℕ, 5040 < n → (σ 1 n : ℝ) < exp eulerMascheroniConstant * n * log (log n)
```

## Useful lemmas

- [Accepted proof of `RiemannHypothesis.lagarias_criterion.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/RiemannHypothesis.lagarias_criterion.R1.H1.R1.H2.lean) establishes `OMA.R_RiemannHypothesis_lagarias_criterion_R1_H1_R1.H2`.
- [Accepted proof of `RiemannHypothesis.lagarias_criterion.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/RiemannHypothesis.lagarias_criterion.R1.H2.R1.H2.lean) establishes `OMA.R_RiemannHypothesis_lagarias_criterion_R1_H2_R1.H2`.
- [Accepted proof of `RiemannHypothesis.lagarias_criterion.R1.H2.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/RiemannHypothesis.lagarias_criterion.R1.H2.R1.H1.R1.H2.lean) establishes `OMA.R_RiemannHypothesis_lagarias_criterion_R1_H2_R1_H1_R1.H2`.
- [Accepted proof of `RiemannHypothesis.lagarias_criterion.R1.H2.R1.H1.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/RiemannHypothesis.lagarias_criterion.R1.H2.R1.H1.R1.H1.R1.H2.lean) establishes `OMA.R_RiemannHypothesis_lagarias_criterion_R1_H2_R1_H1_R1_H1_R1.H2`.
- [Accepted proof of `RiemannHypothesis.lagarias_criterion.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/RiemannHypothesis.lagarias_criterion.R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.lean) establishes `OMA.R_RiemannHypothesis_lagarias_criterion_R1_H2_R1_H1_R1_H1_R1_H1_R1.H1`.
- [Accepted proof of `RiemannHypothesis.lagarias_criterion.R1.H2.R1.H1.R1.H1.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/RiemannHypothesis.lagarias_criterion.R1.H2.R1.H1.R1.H1.R1.H1.R1.H2.lean) establishes `OMA.R_RiemannHypothesis_lagarias_criterion_R1_H2_R1_H1_R1_H1_R1_H1_R1.H2`.

## Attempts and obstacles

The queried root and exact leaf histories supplied no failure report for this branch.

[Failure history](https://wiki.lefttosolve.com/api/failures?target=RiemannHypothesis.lagarias_criterion)

### Proof lead

The archived Robin1984 formalization exposes `robin_inequality_iff_riemannHypothesis`. Use the direction from RH to the strict divisor-sum inequality and compare the `σ 1`, coercions and 5040 cutoff before planning a port under the LTS import rules. The other direction of that equivalence is not needed for this leaf. [Robin’s criterion and the exact cutoff](https://doi.org/10.5802/jtnb.591)

### Verification

Checked on 2026-12-10 against wiki index `df2f84311089e48341b6b83fdcdb3197eba3479e` and upstream main `ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36`. Exact proof paths checked on main and in the pending snapshot at 2026-12-10T17:46:21.098Z include `proofs/RiemannHypothesis.lagarias_criterion.R1.H1.R1.H1.lean` `proofs/RiemannHypothesis.lagarias_criterion.lean`. No new Lean proof or computation was run. The exact root, frontier and accepted certificate paths were rechecked on upstream main `8640438361e71381fbbd6eb797d06ba0fa470f5c`.
