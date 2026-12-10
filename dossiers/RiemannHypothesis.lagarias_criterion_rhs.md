# RiemannHypothesis

**Left to Solve ID** `RiemannHypothesis.lagarias_criterion_rhs`

## Summary

The selected route reduces the Lagarias divisor-sum bound to the Riemann hypothesis and a conditional strict estimate for integers that satisfy the displayed extremality conditions.

Formal target `RiemannHypothesis.lagarias_criterion_rhs`. [Pinned catalog Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/RiemannHypothesisEquivalents.lean#L73)

[Wiki problem](https://wiki.lefttosolve.com/api/problem/RiemannHypothesis.lagarias_criterion_rhs)

## Reduction tree

- `RiemannHypothesis.lagarias_criterion_rhs.R1` gives the conditional theorem `OMA.R_RiemannHypothesis_lagarias_criterion_rhs_R1.main`. [#1045532] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/RiemannHypothesis.lagarias_criterion_rhs.R1.lean#L66-L70)

  - Input `RiemannHypothesis.lagarias_criterion_rhs.R1.H1` stays open on this route. [#1045528]

  - The selected route reduces `RiemannHypothesis.lagarias_criterion_rhs.R1.H2` further. [#1045529]

  - The accepted solution supplies the input `RiemannHypothesis.lagarias_criterion_rhs.R1.H3`. [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/RiemannHypothesis.lagarias_criterion_rhs.R1.H3.lean#L228)

- `RiemannHypothesis.lagarias_criterion_rhs.R1.H2.R1` gives the conditional theorem `OMA.R_RiemannHypothesis_lagarias_criterion_rhs_R1_H2_R1.main`. [#1045527] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/RiemannHypothesis.lagarias_criterion_rhs.R1.H2.R1.lean#L269-L297)

  - The accepted solution supplies the input `RiemannHypothesis.lagarias_criterion_rhs.R1.H2.R1.H1`. [#287123] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/RiemannHypothesis.lagarias_criterion_rhs.R1.H2.R1.H1.lean#L45-L53)

  - The accepted solution supplies the input `RiemannHypothesis.lagarias_criterion_rhs.R1.H2.R1.H2`. [#287159] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/RiemannHypothesis.lagarias_criterion_rhs.R1.H2.R1.H2.lean#L1377-L1378)

  - The selected route reduces `RiemannHypothesis.lagarias_criterion_rhs.R1.H2.R1.H3` further. [#1045514]

- `RiemannHypothesis.lagarias_criterion_rhs.R1.H2.R1.H3.R1` gives the conditional theorem `OMA.R_RiemannHypothesis_lagarias_criterion_rhs_R1_H2_R1_H3_R1.main`. [#1045511] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/RiemannHypothesis.lagarias_criterion_rhs.R1.H2.R1.H3.R1.lean#L62-L69)

  - The accepted solution supplies the input `RiemannHypothesis.lagarias_criterion_rhs.R1.H2.R1.H3.R1.H1`. [#287175] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/RiemannHypothesis.lagarias_criterion_rhs.R1.H2.R1.H3.R1.H1.lean#L227-L228)

  - Input `RiemannHypothesis.lagarias_criterion_rhs.R1.H2.R1.H3.R1.H2` stays open on this route. [#1045510]

## Open hypotheses

- `RiemannHypothesis.lagarias_criterion_rhs.R1.H1` requests `OMA.R_RiemannHypothesis_lagarias_criterion_rhs_R1.H1`. [#1045528] [Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/RiemannHypothesis.lagarias_criterion_rhs.R1.lean#L29-L29)

```lean
RiemannHypothesis
```

- `RiemannHypothesis.lagarias_criterion_rhs.R1.H2.R1.H3.R1.H2` requests `OMA.R_RiemannHypothesis_lagarias_criterion_rhs_R1_H2_R1_H3_R1.H2`. [#1045510] [Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/RiemannHypothesis.lagarias_criterion_rhs.R1.H2.R1.H3.R1.lean#L46-L60)

```lean
RiemannHypothesis → ∀ m P : ℕ, 5040 < m → P.Prime → 7 ≤ P → m.primeFactors = Nat.primesLE P → ∀ e : ℝ, 0 < e → e ≤ (1 : ℝ) / 28 → (∀ p ∈ Nat.primesLE P, 1 ≤ m.factorization p ∧ ((p : ℝ) ^ (m.factorization p + 2) - 1) / ((p : ℝ) ^ (m.factorization p + 1) - 1) ≤ (p : ℝ) ^ (1 + e) ∧ (p : ℝ) ^ (1 + e) ≤ ((p : ℝ) ^ (m.factorization p + 1) - 1) / ((p : ℝ) ^ (m.factorization p) - 1)) → (∀ q : ℕ, q.Prime → P < q → 1 + 1 / (q : ℝ) ≤ (q : ℝ) ^ e) → (∏ p ∈ Nat.primesLE P, ((p : ℝ) / ((p : ℝ) - 1))) * (∏ p ∈ Nat.primesLE P, (1 - ((p : ℝ) ^ (m.factorization p + 1))⁻¹)) < exp eulerMascheroniConstant * Real.log (∑ p ∈ Nat.primesLE P, (m.factorization p : ℝ) * Real.log (p : ℝ))
```

## Useful lemmas

- The exact discharge of `RiemannHypothesis.lagarias_criterion_rhs.R1.H3` fixes one input of the conditional chain. [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/RiemannHypothesis.lagarias_criterion_rhs.R1.H3.lean#L228)

- The exact discharge of `RiemannHypothesis.lagarias_criterion_rhs.R1.H2.R1.H1` fixes one input of the conditional chain. [#287123] [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/RiemannHypothesis.lagarias_criterion_rhs.R1.H2.R1.H1.lean#L45-L53)

- The exact discharge of `RiemannHypothesis.lagarias_criterion_rhs.R1.H2.R1.H2` fixes one input of the conditional chain. [#287159] [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/RiemannHypothesis.lagarias_criterion_rhs.R1.H2.R1.H2.lean#L1377-L1378)

- The exact discharge of `RiemannHypothesis.lagarias_criterion_rhs.R1.H2.R1.H3.R1.H1` fixes one input of the conditional chain. [#287175] [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/RiemannHypothesis.lagarias_criterion_rhs.R1.H2.R1.H3.R1.H1.lean#L227-L228)

### Proof lead

Unverified. For the conditional extremal leaf, use `m.primeFactors = Nat.primesLE P` to identify the product of the two finite products with `σ(m)/m` via geometric prime-power factors. Identify the sum of exponents times log p with `log m`. A formal Robin bound conditional on RH would then give the displayed strict inequality for `5040 < m`. The separate Riemann-hypothesis leaf remains open.

## Attempts and obstacles

The indexed failure queries returned no reports for the root or selected leaves.

### Verification

Checked 2026-12-10 against wiki index `df2f84311089e48341b6b83fdcdb3197eba3479e` and upstream main `9eb13f2da731de0c6da0d7fd11b5d4d9fc393957`. The tree comparison included the exact root and selected leaf proof paths. The linked Lean declarations are pinned.
