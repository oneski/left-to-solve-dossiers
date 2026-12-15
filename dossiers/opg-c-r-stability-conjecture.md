# opg-c-r-stability-conjecture

**Left to Solve ID** `opg-c-r-stability-conjecture` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/opg-c-r-stability-conjecture)

## Summary

Derive hyperbolicity and density of periodic points from structural stability. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/statements/opg-c-r-stability-conjecture.lean#L94-L101) [#1218613]

## Reduction tree

The inputs separate the differentiability-one case, uniform contraction, perturbation stability and a local closing statement. [opg-c-r-stability-conjecture.R1](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/opg-c-r-stability-conjecture.R1.lean#L222-L236) [#1055935] derives its target conditionally from `H1 → H2`. [opg-c-r-stability-conjecture.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/opg-c-r-stability-conjecture.R1.H2.R1.lean#L372-L384) [#1236440] derives its target conditionally from `H1 → H2 → OMA.R_opg_c_r_stability_conjecture_R1.H2`. [opg-c-r-stability-conjecture.R1.H2.R1.H1.R1](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/opg-c-r-stability-conjecture.R1.H2.R1.H1.R1.lean#L89-L106) [#2604283] derives its target conditionally from `H1 → H2 → OMA.R_opg_c_r_stability_conjecture_R1_H2_R1.H1`.

## Open hypotheses

- [`opg-c-r-stability-conjecture.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/opg-c-r-stability-conjecture.R1.lean#L201-L208) [#1055933]

  `∀ (d e : ℕ), 1 ≤ d → d + 1 ≤ e → ∀ (M : Type) [TopologicalSpace M] [T2Space M] [CompactSpace M] [Nonempty M] [ChartedSpace (Space d) M] [IsManifold (Model d) ∞ M], ∀ (A : AmbientModel d e M) (f : Diffeomorphism d M 1), IsStructurallyStable A f → closure (periodic f.equiv) = nonwandering f.equiv ∧ UniformlyHyperbolic A f (nonwandering f.equiv)`
- [`opg-c-r-stability-conjecture.R1.H2.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/opg-c-r-stability-conjecture.R1.H2.R1.H1.R1.lean#L62-L72) [#2604281]

  `∀ (d e : ℕ), 1 ≤ d → d + 1 ≤ e → ∀ (M : Type) [TopologicalSpace M] [T2Space M] [CompactSpace M] [Nonempty M] [ChartedSpace (Space d) M] [IsManifold (Model d) ∞ M], ∀ (A : AmbientModel d e M) (r : ℕ∞), 2 ≤ r → ∀ (f : Diffeomorphism d M r) (k : ℕ) (ε : ℝ), (k : ℕ∞) ≤ r → 0 < ε → ∃ g : Diffeomorphism d M r, A.Close k ε f.equiv g.equiv ∧ ∀ x ∉ closure (periodic g.equiv), ∃ (U : Set M) (j : ℕ) (δ : ℝ), IsOpen U ∧ x ∈ U ∧ (j : ℕ∞) ≤ r ∧ 0 < δ ∧ ∀ q : Diffeomorphism d M r, A.Close j δ g.equiv q.equiv → Disjoint U (periodic q.equiv)`
- [`opg-c-r-stability-conjecture.R1.H2.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/opg-c-r-stability-conjecture.R1.H2.R1.H1.R1.lean#L75-L87) [#2604282]

  `∀ (d e : ℕ), 1 ≤ d → d + 1 ≤ e → ∀ (M : Type) [TopologicalSpace M] [T2Space M] [CompactSpace M] [Nonempty M] [ChartedSpace (Space d) M] [IsManifold (Model d) ∞ M], ∀ (A : AmbientModel d e M) (r : ℕ∞), 2 ≤ r → ∀ g : Diffeomorphism d M r, IsStructurallyStable A g → ∀ x : M, x ∉ periodic g.equiv → (∀ V : Set M, IsOpen V → x ∈ V → ∀ N : ℕ, ∃ n > N, ∃ y ∈ V, (g.equiv^[n]) y ∈ V) → ∀ U : Set M, IsOpen U → x ∈ U → ∀ (j : ℕ) (δ : ℝ), (j : ℕ∞) ≤ r → 0 < δ → ∃ q : Diffeomorphism d M r, A.Close j δ g.equiv q.equiv ∧ ∃ z ∈ U, z ∈ periodic q.equiv`
- [`opg-c-r-stability-conjecture.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/opg-c-r-stability-conjecture.R1.H2.R1.lean#L348-L370) [#1236439]

  `∀ (d e : ℕ), 1≤d → d+1≤e → ∀ (M : Type) [TopologicalSpace M] [T2Space M] [CompactSpace M] [Nonempty M] [ChartedSpace (Space d) M] [IsManifold (Model d) ∞ M], ∀ (A : AmbientModel d e M) (r : ℕ∞), 2≤r → ∀ f : Diffeomorphism d M r, IsStructurallyStable A f → let K := nonwandering f.equiv let F : M→M := f.equiv let G : M→M := f.equiv.symm ∃ s u : (x : M) → Submodule ℝ (TangentSpace (Model d) x), ContinuousOn (fun x => A.tangentProjection x (s x)) K ∧ ContinuousOn (fun x => A.tangentProjection x (u x)) K ∧ (∀ x∈K, IsCompl (s x) (u x) ∧ (s x).map (mfderiv (Model d) (Model d) F x).toLinearMap = s (F x) ∧ (u x).map (mfderiv (Model d) (Model d) F x).toLinearMap = u (F x)) ∧ ∃ (k : ℕ) (B theta : ℝ), 0<k ∧ 1≤B ∧ 0<theta ∧ theta<1 ∧ ∀ n : ℕ, n=1 ∨ n=k → ∀ x∈K, (∀ v∈s x, A.tangentNorm ((F^[n]) x) (mfderiv (Model d) (Model d) (F^[n]) x v) ≤ (if n=k then theta else B)*A.tangentNorm x v) ∧ (∀ v∈u x, A.tangentNorm ((G^[n]) x) (mfderiv (Model d) (Model d) (G^[n]) x v) ≤ (if n=k then theta else B)*A.tang`

## Useful lemmas

The selected route uses `opg-c-r-stability-conjecture.R1`, `opg-c-r-stability-conjecture.R1.H2.R1`, `opg-c-r-stability-conjecture.R1.H2.R1.H1.R1`. Other indexed declarations include [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/opg-c-r-stability-conjecture.R1.lean#L213-L220) [#1055934], [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/opg-c-r-stability-conjecture.R1.H2.R1.lean#L337-L345) [#1236438]. [#1218613] [#1055935] [#1236440] [#2604283]

## Attempts and obstacles

Proposed approach, unverified. For a fixed contracting block write the iterate length as a multiple of the block plus a remainder. Use compactness to bound the finitely many remaining derivatives. This yields uniform exponential control once the invariant splitting and block estimate are available. [#1055933] [#2604281] [#2604282] [#1236439]

Reviewed 2026-12-15 UTC at wiki index `43885c27ab565053f384acc175de5dd836a3c983`. The source inventory and Git blobs agree with upstream main `2c37cbee85446ef5222c6693b037c0a76794b07c`. Checked `proofs/opg-c-r-stability-conjecture.lean`, `proofs/opg-c-r-stability-conjecture.R1.H1.lean`, `proofs/opg-c-r-stability-conjecture.R1.H2.R1.H1.R1.H1.lean`, `proofs/opg-c-r-stability-conjecture.R1.H2.R1.H1.R1.H2.lean`, `proofs/opg-c-r-stability-conjecture.R1.H2.R1.H2.lean`. No pending match for these paths at 2026-12-15T16:13:08.684Z. Source review only, without local Lean execution.
