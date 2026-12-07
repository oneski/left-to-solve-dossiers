# Boyd's Strict Hierarchy Conjecture

**Left to Solve ID** `MultivariableMahlerMeasure.boyd_mahler_measure_strict_hierarchy_conjecture`

Boyd's strict hierarchy concerns separation between multivariable Mahler-measure levels. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/MultivariableMahlerMeasure.lean#L142) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/MultivariableMahlerMeasure.boyd_mahler_measure_strict_hierarchy_conjecture)

## Reduction and accepted work

The indexed reduction [MultivariableMahlerMeasure.boyd_mahler_measure_strict_hierarchy_conjecture.R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/MultivariableMahlerMeasure.boyd_mahler_measure_strict_hierarchy_conjecture.R1.lean#L77-L89) derives its target from its named input hypotheses. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/MultivariableMahlerMeasure.boyd_mahler_measure_strict_hierarchy_conjecture.R1.lean)

The selected route lists its open inputs below.

## Remaining Lean goal

- `MultivariableMahlerMeasure.boyd_mahler_measure_strict_hierarchy_conjecture.R1.H1` · [Lean declaration 934025](https://wiki.lefttosolve.com/api/decl/934025).

```lean
let approx (d : ℕ) (P : MvPolynomial (Fin d) ℤ) (B K : ℕ) : ℚ := ∑ j ∈ Finset.range K, (1 / (j + 1 : ℚ)) * ∑ h ∈ Finset.range (j + 2), ((j + 1).choose h : ℚ) * (-1 : ℚ) ^ h / (B : ℚ) ^ (2 * h) * ∑ a ∈ (P ^ h).support, (((P ^ h).coeff a : ℤ) : ℚ) ^ 2 ∀ (d : ℕ) (P : MvPolynomial (Fin d) ℤ) (B D t : ℕ), P ≠ 0 → (∑ a ∈ P.support, (P.coeff a).natAbs) ≤ B → 0 < B → P.totalDegree ≤ D → 0 < D → 0 < t → |(approx d P B (t ^ (4 * D)) : ℝ) - 2 * (Real.log B - logMahlerMeasure (MvPolynomial.map (Int.castRingHom ℂ) P))| ≤ ((4 * D * 2 ^ d * B : ℚ) / t : ℚ)
```
- `MultivariableMahlerMeasure.boyd_mahler_measure_strict_hierarchy_conjecture.R1.H2` · [Lean declaration 934026](https://wiki.lefttosolve.com/api/decl/934026).

```lean
let approx (d : ℕ) (P : MvPolynomial (Fin d) ℤ) (B K : ℕ) : ℚ := ∑ j ∈ Finset.range K, (1 / (j + 1 : ℚ)) * ∑ h ∈ Finset.range (j + 2), ((j + 1).choose h : ℚ) * (-1 : ℚ) ^ h / (B : ℚ) ^ (2 * h) * ∑ a ∈ (P ^ h).support, (((P ^ h).coeff a : ℤ) : ℚ) ^ 2 ∀ n : ℕ, 1 ≤ n → ∃ P : MvPolynomial (Fin (n + 1)) ℤ, P ≠ 0 ∧ ∀ Q : MvPolynomial (Fin n) ℤ, Q ≠ 0 → ∃ B D t : ℕ, (∑ a ∈ P.support, (P.coeff a).natAbs) ≤ B ∧ (∑ a ∈ Q.support, (Q.coeff a).natAbs) ≤ B ∧ 0 < B ∧ P.totalDegree ≤ D ∧ Q.totalDegree ≤ D ∧ 0 < D ∧ 0 < t ∧ (4 * D * 2 ^ (n + 1) * B : ℚ) / t + (4 * D * 2 ^ n * B : ℚ) / t < |approx (n + 1) P B (t ^ (4 * D)) - approx n Q B (t ^ (4 * D))|
```

## Proof lead

First prove that the finite rational expression approx converges to the intended Mahler-measure quantity, with an explicit truncation error depending on B,K. The nested sums suggest expansion of log(1-z), so justify integration and coefficient extraction term by term. Strict hierarchy additionally needs a separation argument; approximation alone supplies no strict inequality. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/MultivariableMahlerMeasure.boyd_mahler_measure_strict_hierarchy_conjecture.lean`, `proofs/MultivariableMahlerMeasure.boyd_mahler_measure_strict_hierarchy_conjecture.R1.H1.lean`, `proofs/MultivariableMahlerMeasure.boyd_mahler_measure_strict_hierarchy_conjecture.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths in the supplied upstream tree snapshot. Full Lean sources were not compiled; pending submissions and desk availability were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/MultivariableMahlerMeasure.boyd_mahler_measure_strict_hierarchy_conjecture)
