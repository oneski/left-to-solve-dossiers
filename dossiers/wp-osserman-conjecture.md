# wp-osserman-conjecture

**Left to Solve ID** `wp-osserman-conjecture` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-osserman-conjecture)

## Summary

An Osserman metric should be flat or locally rank-one symmetric. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/statements/wp-osserman-conjecture.lean#L88-L92) [#1220899]

## Reduction tree

The reduction distinguishes the exceptional dimension sixteen and formulates coordinate conditions on the Jacobi polynomial and covariant curvature. [wp-osserman-conjecture.R1](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-osserman-conjecture.R1.lean#L353-L365) [#1060489] derives its target conditionally from `H1 → H2`. [wp-osserman-conjecture.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-osserman-conjecture.R1.H2.R1.lean#L47-L50) [#2632931] derives its target conditionally from `H1 → H2 → OMA.R_wp_osserman_conjecture_R1.H2`. [wp-osserman-conjecture.R2](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-osserman-conjecture.R2.lean#L57-L67) [#2310251] derives its target conditionally from `H1 → H2 → H3`.

## Open hypotheses

- [`wp-osserman-conjecture.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-osserman-conjecture.R1.lean#L317-L333) [#1060487]

  `∀ (n : ℕ) (M : Type) [TopologicalSpace M] [T2Space M] [SecondCountableTopology M] [ConnectedSpace M] [ChartedSpace (Model n) M] [IsManifold (𝓡 n) ∞ M], 2 ≤ n → n ≠ 16 → ∀ g : SmoothMetric n M, ¬ IsFlat g → (¬ ∀ p : M, ∀ x ∈ (chartAt (Model n) p).target, ∀ i j b : Fin n, coordinateDerivative i (fun y => chartMetric g p y j b) x = 0) → (∃ P : Polynomial ℝ, P.Monic ∧ P.natDegree = n ∧ P.eval 0 = 0 ∧ ∀ p : M, ∀ x ∈ (chartAt (Model n) p).target, ∀ u : Model n, (∑ i, ∑ j, u i * u j * chartMetric g p x i j) = 1 → (jacobi (chartMetric g p) x u).charpoly = P) → LocallyRankOneSymmetric g`
- [`wp-osserman-conjecture.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-osserman-conjecture.R1.H2.R1.lean#L10-L25) [#2632929]

  `∀ (M : Type) [TopologicalSpace M] [T2Space M] [SecondCountableTopology M] [ConnectedSpace M] [ChartedSpace (Model 16) M] [IsManifold (𝓡 16) ∞ M], ∀ g : SmoothMetric 16 M, ¬ IsFlat g → (¬ ∀ p : M, ∀ x ∈ (chartAt (Model 16) p).target, ∀ i j b : Fin 16, coordinateDerivative i (fun y => chartMetric g p y j b) x = 0) → (∃ P : Polynomial ℝ, P.Monic ∧ P.natDegree = 16 ∧ P.eval 0 = 0 ∧ ∀ p : M, ∀ x ∈ (chartAt (Model 16) p).target, ∀ u : Model 16, (∑ i, ∑ j, u i * u j * chartMetric g p x i j) = 1 → (jacobi (chartMetric g p) x u).charpoly = P) → ∀ p : M, ∀ x ∈ (chartAt (Model 16) p).target, ∀ a l i j k : Fin 16, covariantCurvature (chartMetric g p) x a l i j k = 0`
- [`wp-osserman-conjecture.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-osserman-conjecture.R1.H2.R1.lean#L29-L45) [#2632930]

  `∀ (M : Type) [TopologicalSpace M] [T2Space M] [SecondCountableTopology M] [ConnectedSpace M] [ChartedSpace (Model 16) M] [IsManifold (𝓡 16) ∞ M], ∀ g : SmoothMetric 16 M, ¬ IsFlat g → (¬ ∀ p : M, ∀ x ∈ (chartAt (Model 16) p).target, ∀ i j b : Fin 16, coordinateDerivative i (fun y => chartMetric g p y j b) x = 0) → (∃ P : Polynomial ℝ, P.Monic ∧ P.natDegree = 16 ∧ P.eval 0 = 0 ∧ ∀ p : M, ∀ x ∈ (chartAt (Model 16) p).target, ∀ u : Model 16, (∑ i, ∑ j, u i * u j * chartMetric g p x i j) = 1 → (jacobi (chartMetric g p) x u).charpoly = P) → (∀ p : M, ∀ x ∈ (chartAt (Model 16) p).target, ∀ a l i j k : Fin 16, covariantCurvature (chartMetric g p) x a l i j k = 0) → SectionalSign g (fun s => 0 < s) ∨ SectionalSign g (fun s => s < 0)`

## Useful lemmas

The selected route uses `wp-osserman-conjecture.R1`, `wp-osserman-conjecture.R1.H2.R1`. Other indexed declarations include [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-osserman-conjecture.R1.lean#L337-L351) [#1060488], [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-osserman-conjecture.R2.lean#L18-L25) [#2310247], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-osserman-conjecture.R2.lean#L29-L37) [#2310248], [H3 (open)](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-osserman-conjecture.R2.lean#L41-L48) [#2310249]. [#1220899] [#1060489] [#2632931] [#2310251]

## Attempts and obstacles

Proposed approach, unverified. First extract chart-independent trace identities from the common characteristic polynomial. To obtain local symmetry one must control the covariant derivative of curvature, which does not follow from a pointwise eigenvalue calculation alone. [#1060487] [#2632929] [#2632930]

Reviewed 2026-12-15 UTC at wiki index `30773b93d728e710f61444eab157900a0a71f290`. The cited source files agree with upstream main `4e5a88a6ade07eacef18b4c9e86d7463e1461e76`. Checked `proofs/wp-osserman-conjecture.lean`, `proofs/wp-osserman-conjecture.R1.H1.lean`, `proofs/wp-osserman-conjecture.R1.H2.R1.H1.lean`, `proofs/wp-osserman-conjecture.R1.H2.R1.H2.lean`. Source review only, without local Lean execution.
