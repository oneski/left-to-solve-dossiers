# *abc* conjecture — lt constant mul

**Left to Solve ID** `ABC.abc.variants.lt_constant_mul` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/ABC.abc.variants.lt_constant_mul)

## Summary

Obtain the constant-multiple form of ABC by bounding exceptional triples. [Imported statement](https://wiki.lefttosolve.com/api/brief/ABC.abc.variants.lt_constant_mul)

## Reduction tree

The current route uses ABC.abc.variants.lt_constant_mul.R1, ABC.abc.variants.lt_constant_mul.R1.H2.R1. Its remaining leaves are listed below.

[`ABC.abc.variants.lt_constant_mul.R1`](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/reductions/ABC.abc.variants.lt_constant_mul.R1.lean#L28-L89) [#828812] is conditional on `H1 → H2 → type_of% @ABC.abc.variants.lt_constant_mul`.
[`ABC.abc.variants.lt_constant_mul.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/reductions/ABC.abc.variants.lt_constant_mul.R1.H2.R1.lean#L113-L171) [#828809] is conditional on `H1 → H2 → H3 → OMA.R_ABC_abc_variants_lt_constant_mul_R1.H2`.
[`ABC.abc.variants.lt_constant_mul.R1.H2.R2`](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/reductions/ABC.abc.variants.lt_constant_mul.R1.H2.R2.lean#L73-L111) [#2613544] is conditional on `H1 → H2 → OMA.R_ABC_abc_variants_lt_constant_mul_R1.H2`.
[Proof of ABC.abc.variants.lt_constant_mul.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/proofs/ABC.abc.variants.lt_constant_mul.R1.H1.lean#L1739-L1739) [#828810]
[Proof of ABC.abc.variants.lt_constant_mul.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/proofs/ABC.abc.variants.lt_constant_mul.R1.H2.R1.H1.lean#L67-L85) [#828804]
[Proof of ABC.abc.variants.lt_constant_mul.R1.H2.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/proofs/ABC.abc.variants.lt_constant_mul.R1.H2.R1.H2.lean#L37-L90) [#828805]
[Proof of ABC.abc.variants.lt_constant_mul.R1.H2.R2.H2](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/proofs/ABC.abc.variants.lt_constant_mul.R1.H2.R2.H2.lean#L6-L32) [#2613543]

## Open hypotheses

- [`ABC.abc.variants.lt_constant_mul.R1.H2.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/reductions/ABC.abc.variants.lt_constant_mul.R1.H2.R1.lean#L48-L52) [#828806]

  `∀ δ : ℝ, 0 < δ → ∃ M : ℕ, ∀ A B C : ℕ, 0 < A → 0 < B → 0 < C → ({A, B, C} : Set ℕ).Pairwise Nat.Coprime → A + B = C → (∃ u : ℕ, A = u ^ 4) → (∃ v : ℕ, C = v ^ 4) → 16 ∣ A * B * C → (ABC.radical (A * B * C) : ℝ) ^ (1 + δ) < C → C ≤ M`

## Useful lemmas

The S-unit branch and the accepted transformation and radical bound leave a restricted family. Both A and C are fourth powers, with 16 dividing the product.

- [`ABC.abc.variants.lt_constant_mul.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/reductions/ABC.abc.variants.lt_constant_mul.R1.lean#L21-L26) [#828811] (open) `∀ ε : ℝ, 0 < ε → ∃ B : ℕ, ∀ (X z : ℕ) (Y : ℤ), 0 < z → X.Coprime z → B < ABC.radical z → Y^2 + 27 * (z : ℤ)^2 = 4 * (X : ℤ)^3 → (∃ r s t : ℤ, r + s + t = 0 ∧ r*s + s*t + t*r = -3*(X : ℤ) ∧ r*s*t = Y) → 2 * (X : ℝ) ≤ ((ABC.radical z : ℝ)^(1 + ε))^2`
- [`ABC.abc.variants.lt_constant_mul.R1.H2.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/reductions/ABC.abc.variants.lt_constant_mul.R1.H2.R2.lean#L58-L63) [#2613542] (open) `∀ ε : ℝ, 0 < ε → ε ≤ 1 → ∃ B : ℕ, ∀ (X z : ℕ) (Y : ℤ), 2 ≤ X → 0 < z → Even z → 0 < Y → X.Coprime z → B < ABC.radical z → Y ^ 2 + 27 * (z : ℤ) ^ 2 = 4 * (X : ℤ) ^ 3 → (∃ r s t : ℤ, r + s + t = 0 ∧ r * s + s * t + t * r = -3 * (X : ℤ) ∧ r * s * t = Y) → 2 * (X : ℝ) ≤ ((ABC.radical z : ℝ) ^ (1 + ε)) ^ 2`
- [`ABC.abc.variants.lt_constant_mul.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/reductions/ABC.abc.variants.lt_constant_mul.R1.lean#L17-L19) [#828810] (solved) `∀ S : Finset ℕ, {p : ℕ × ℕ | 0 < p.1 ∧ 0 < p.2 ∧ p.1.Coprime p.2 ∧ (p.1 * p.2 * (p.1 + p.2)).primeFactors ⊆ S}.Finite`
- [`ABC.abc.variants.lt_constant_mul.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/reductions/ABC.abc.variants.lt_constant_mul.R1.H2.R1.lean#L31-L36) [#828804] (solved) `∀ (X z : ℕ) (Y : ℤ), 0 < z → X.Coprime z → Y ^ 2 + 27 * (z : ℤ) ^ 2 = 4 * (X : ℤ) ^ 3 → (∃ r s t : ℤ, r + s + t = 0 ∧ r * s + s * t + t * r = -3 * (X : ℤ) ∧ r * s * t = Y) → ∃ a b : ℕ, 0 < a ∧ 0 < b ∧ a.Coprime b ∧ X = a ^ 2 + a * b + b ^ 2 ∧ z = a * b * (a + b)`
- [`ABC.abc.variants.lt_constant_mul.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/reductions/ABC.abc.variants.lt_constant_mul.R1.H2.R1.lean#L39-L45) [#828805] (solved) `∀ a b c : ℕ, 0 < a → 0 < b → 0 < c → ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c → ∃ A B C : ℕ, 0 < A ∧ 0 < B ∧ 0 < C ∧ ({A, B, C} : Set ℕ).Pairwise Nat.Coprime ∧ A + B = C ∧ A = a ^ 4 ∧ C = c ^ 4 ∧ 16 ∣ A * B * C ∧ ABC.radical (A * B * C) ≤ 4 * c ^ 3 * ABC.radical (a * b * c)`
- [`ABC.abc.variants.lt_constant_mul.R1.H2.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3b6bddde516296723eaa7eadc7ea8ad0b90a3b23/reductions/ABC.abc.variants.lt_constant_mul.R1.H2.R2.lean#L66-L71) [#2613543] (solved) `∀ ε : ℝ, 0 < ε → ε ≤ 1 → ∃ B : ℕ, ∀ (X z : ℕ) (Y : ℤ), 2 ≤ X → 0 < z → Odd z → 0 < Y → X.Coprime z → B < ABC.radical z → Y ^ 2 + 27 * (z : ℤ) ^ 2 = 4 * (X : ℤ) ^ 3 → (∃ r s t : ℤ, r + s + t = 0 ∧ r * s + s * t + t * r = -3 * (X : ℤ) ∧ r * s * t = Y) → 2 * (X : ℝ) ≤ ((ABC.radical z : ℝ) ^ (1 + ε)) ^ 2`

## Attempts and obstacles

Write C − A = (v − u)(v + u)(v² + u²) for C = v⁴ and A = u⁴. First bound pairwise gcds of these factors using coprimality and separate the prime two. The missing estimate must control their combined radical uniformly for each positive δ.

Reviewed 2026-12-16 at wiki index `3b6bddde516296723eaa7eadc7ea8ad0b90a3b23` against upstream main `8c86f48f7ec949d6d7f1be1a4c7667fa2fe55e37`. Checked paths `proofs/ABC.abc.variants.lt_constant_mul.R1.H1.lean` `proofs/ABC.abc.variants.lt_constant_mul.R1.H2.R1.H1.lean` `proofs/ABC.abc.variants.lt_constant_mul.R1.H2.R1.H2.lean` `proofs/ABC.abc.variants.lt_constant_mul.R1.H2.R1.H3.lean` `proofs/ABC.abc.variants.lt_constant_mul.R1.H2.R2.H2.lean` `proofs/ABC.abc.variants.lt_constant_mul.lean` `reductions/ABC.abc.variants.lt_constant_mul.R1.H2.R1.lean` `reductions/ABC.abc.variants.lt_constant_mul.R1.H2.R2.lean` `reductions/ABC.abc.variants.lt_constant_mul.R1.lean`. Root and frontier proof paths are absent at both revisions. Listed sources match. Source review only, without a local Lean run.
