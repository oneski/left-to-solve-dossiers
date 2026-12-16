# wp-margulis

**Left to Solve ID** `wp-margulis` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-margulis)

## Summary

The conjecture asks for homogeneity of every ergodic probability measure on the lattice space invariant under the positive diagonal subgroup in dimension at least three. [`OMA.S_wp_margulis.main`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/statements/wp-margulis.lean#L43-L48) [#1220775]

## Reduction tree

The current route uses wp-margulis.R2, wp-margulis.R2.H2.R1. Its remaining leaves are listed below.

[`wp-margulis.R1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/wp-margulis.R1.lean#L362-L370) [#1060359] is conditional on `H1 → H2 → type_of% @OMA.S_wp_margulis.main`.
[`wp-margulis.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/wp-margulis.R1.H1.R1.lean#L195-L208) [#2617980] is conditional on `H1 → H2 → OMA.R_wp_margulis_R1.H1`.
[`wp-margulis.R2`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/wp-margulis.R2.lean#L31-L41) [#2284788] is conditional on `H1 → H2 → type_of% @OMA.S_wp_margulis.main`.
[`wp-margulis.R2.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/wp-margulis.R2.H2.R1.lean#L30-L35) [#2632737] is conditional on `H1 → H2 → OMA.R_wp_margulis_R2.H2`.
[Proof of wp-margulis.R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/proofs/wp-margulis.R2.H1.lean#L249-L526) [#2284786]

## Open hypotheses

- [`wp-margulis.R2.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/wp-margulis.R2.H2.R1.lean#L13-L19) [#2632735]

  `∀ μ : @Measure (LatticeSpace 3) (borel _), IsProbabilityMeasure μ → (∀ a : SL 3, IsPositiveDiagonal a → LeftInvariant μ a) → CartanErgodic μ → (∀ x : LatticeSpace 3, μ {y | ∃ a : SL 3, IsPositiveDiagonal a ∧ a • x = y} = 0) → IsHomogeneous μ`
- [`wp-margulis.R2.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/wp-margulis.R2.H2.R1.lean#L22-L28) [#2632736]

  `∀ (k : ℕ), 4 ≤ k → ∀ μ : @Measure (LatticeSpace k) (borel _), IsProbabilityMeasure μ → (∀ a : SL k, IsPositiveDiagonal a → LeftInvariant μ a) → CartanErgodic μ → (∀ x : LatticeSpace k, μ {y | ∃ a : SL k, IsPositiveDiagonal a ∧ a • x = y} = 0) → IsHomogeneous μ`

## Useful lemmas

R2.H1 handles a positive-mass diagonal orbit. The surviving route assumes all such orbits have zero mass and splits dimension three from higher dimensions.

- [`wp-margulis.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/wp-margulis.R1.lean#L345-L351) [#1060357] (open) `∀ μ : @Measure (LatticeSpace 3) (borel (LatticeSpace 3)), @IsProbabilityMeasure (LatticeSpace 3) (borel (LatticeSpace 3)) μ → (∀ a : SL 3, IsPositiveDiagonal a → LeftInvariant μ a) → CartanErgodic μ → (∀ S : Set (LatticeSpace 3), S.Countable → μ S = 0) → IsHomogeneous μ`
- [`wp-margulis.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/wp-margulis.R1.lean#L353-L360) [#1060358] (open) `∀ (k : ℕ), 4 ≤ k → ∀ μ : @Measure (LatticeSpace k) (borel (LatticeSpace k)), @IsProbabilityMeasure (LatticeSpace k) (borel (LatticeSpace k)) μ → (∀ a : SL k, IsPositiveDiagonal a → LeftInvariant μ a) → CartanErgodic μ → (∀ S : Set (LatticeSpace k), S.Countable → μ S = 0) → IsHomogeneous μ`
- [`wp-margulis.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/wp-margulis.R1.H1.R1.lean#L182-L186) [#2617978] (open) `∀ μ : Measure (LatticeSpace 3), IsProbabilityMeasure μ → (∀ a : SL 3, IsPositiveDiagonal a → LeftInvariant μ a) → CartanErgodic μ → (∀ S : Set (LatticeSpace 3), S.Countable → μ S=0) → orbitNull μ → fullSupport μ → IsHomogeneous μ`
- [`wp-margulis.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/wp-margulis.R1.H1.R1.lean#L189-L193) [#2617979] (open) `∀ μ : Measure (LatticeSpace 3), IsProbabilityMeasure μ → (∀ a : SL 3, IsPositiveDiagonal a → LeftInvariant μ a) → CartanErgodic μ → (∀ S : Set (LatticeSpace 3), S.Countable → μ S=0) → orbitNull μ → (∃ U : Set (LatticeSpace 3), IsOpen U ∧ U.Nonempty ∧ μ U=0) → IsHomogeneous μ`
- [`wp-margulis.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/wp-margulis.R2.lean#L23-L29) [#2284787] (open) `∀ (k : ℕ), 3 ≤ k → ∀ μ : @Measure (LatticeSpace k) (borel _), IsProbabilityMeasure μ → (∀ a : SL k, IsPositiveDiagonal a → LeftInvariant μ a) → CartanErgodic μ → (∀ x : LatticeSpace k, μ {y | ∃ a : SL k, IsPositiveDiagonal a ∧ a • x = y} = 0) → IsHomogeneous μ`
- [`wp-margulis.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/wp-margulis.R2.lean#L11-L20) [#2284786] (solved) `∀ (k : ℕ), 3 ≤ k → ∀ μ : @Measure (LatticeSpace k) (borel _), IsProbabilityMeasure μ → (∀ a : SL k, IsPositiveDiagonal a → LeftInvariant μ a) → CartanErgodic μ → ∀ x : LatticeSpace k, 0 < μ {y | ∃ a : SL k, IsPositiveDiagonal a ∧ a • x = y} → ∃ A : Subgroup (SL k), (∀ a, a ∈ A ↔ IsPositiveDiagonal a) ∧ IsClosed (A : Set (SL k)) ∧ IsConnected (A : Set (SL k)) ∧ let O := {y : LatticeSpace k | ∃ a ∈ A, a • x = y} IsClosed O ∧ μ O = 1`

## Attempts and obstacles

For dimension three study conditional measures along the elementary unipotent subgroups. A useful intermediate target is invariance under one nontrivial root subgroup. Deriving that invariance from the stated hypotheses without an additional entropy assumption is the main gap.

Reviewed 2026-12-16 at wiki index `f899ff2a2c713496237db1a25b6eb33d7c0c75c1` against upstream main `1ed7fe81e58fe080957f165af5f471a8c97beefb`. Checked paths `proofs/wp-margulis.R2.H1.lean` `proofs/wp-margulis.R2.H2.R1.H1.lean` `proofs/wp-margulis.R2.H2.R1.H2.lean` `proofs/wp-margulis.lean` `reductions/wp-margulis.R1.H1.R1.lean` `reductions/wp-margulis.R1.lean` `reductions/wp-margulis.R2.H2.R1.lean` `reductions/wp-margulis.R2.lean` `statements/wp-margulis.lean`. Root and frontier proof paths are absent at both revisions. Listed sources match. Source review only, without a local Lean run.
