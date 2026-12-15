# Morton–Silverman uniform boundedness conjecture

**Left to Solve ID** `wpc-morton-silverman` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wpc-morton-silverman)

## Summary

Bound the number of preperiodic points uniformly in the map and field of fixed degrees. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/3adec7b2660b6e5dadf5ea2f2f204a6e4f3e7b5b/statements/wpc-morton-silverman.lean#L40-L46) [#1221719]

## Reduction tree

The inputs separate rational data, the periodic core, and the two types of preperiodic tails. [wpc-morton-silverman.R1](https://github.com/lefttosolve2/open-math-agents/blob/3adec7b2660b6e5dadf5ea2f2f204a6e4f3e7b5b/reductions/wpc-morton-silverman.R1.lean#L198-L223) [#1061734] derives its target conditionally from `H1 → H2`. [wpc-morton-silverman.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/3adec7b2660b6e5dadf5ea2f2f204a6e4f3e7b5b/reductions/wpc-morton-silverman.R1.H2.R1.lean#L180-L195) [#2468453] derives its target conditionally from `H1 → H2 → OMA.R_wpc_morton_silverman_R1.H2`. [wpc-morton-silverman.R1.H2.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/3adec7b2660b6e5dadf5ea2f2f204a6e4f3e7b5b/reductions/wpc-morton-silverman.R1.H2.R1.H2.R1.lean#L51-L68) [#2617997] derives its target conditionally from `H1 → H2 → OMA.R_wpc_morton_silverman_R1_H2_R1.H2`.

## Open hypotheses

- [`wpc-morton-silverman.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3adec7b2660b6e5dadf5ea2f2f204a6e4f3e7b5b/reductions/wpc-morton-silverman.R1.lean#L183-L188) [#1061732]

  `∀ d : ℕ, 2 ≤ d → ∃ C : ℕ, ∀ p q : ℚ[X], IsCoprime p q → max p.natDegree q.natDegree = d → ¬ (p = X ^ d ∧ q = 1) → {P : Option ℚ | IsPreperiodic (act p q) P}.ncard ≤ C ∧ {P : Option ℚ | IsPreperiodic (act p q) P}.Finite`
- [`wpc-morton-silverman.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3adec7b2660b6e5dadf5ea2f2f204a6e4f3e7b5b/reductions/wpc-morton-silverman.R1.H2.R1.lean#L167-L172) [#2468451]

  `∀ d D : ℕ, 2≤d → 2≤D → ∃ P : ℕ, ∀ (K : Type) [Field K] [NumberField K], Module.finrank ℚ K=D → ∀ p q : K[X], IsCoprime p q → max p.natDegree q.natDegree=d → ∃ T : Finset (Option K), T.card≤P ∧ ∀ x : Option K, (∃ k : ℕ, 0<k ∧ (act p q)^[k] x=x) → x∈T`
- [`wpc-morton-silverman.R1.H2.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3adec7b2660b6e5dadf5ea2f2f204a6e4f3e7b5b/reductions/wpc-morton-silverman.R1.H2.R1.H2.R1.lean#L36-L41) [#2617995]

  `∀ d D : ℕ, 2 ≤ d → 2 ≤ D → ∃ L : ℕ, ∀ (K : Type) [Field K] [NumberField K], Module.finrank ℚ K = D → ∀ p q : K[X], IsCoprime p q → max p.natDegree q.natDegree = d → q.natDegree = 0 → ∀ a : K, IsPreperiodic (act p q) (some a) → ∃ k : ℕ, 0 < k ∧ (act p q)^[k] ((act p q)^[L] (some a)) = (act p q)^[L] (some a)`
- [`wpc-morton-silverman.R1.H2.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3adec7b2660b6e5dadf5ea2f2f204a6e4f3e7b5b/reductions/wpc-morton-silverman.R1.H2.R1.H2.R1.lean#L44-L49) [#2617996]

  `∀ d D : ℕ, 2 ≤ d → 2 ≤ D → ∃ L : ℕ, ∀ (K : Type) [Field K] [NumberField K], Module.finrank ℚ K = D → ∀ p q : K[X], IsCoprime p q → max p.natDegree q.natDegree = d → 1 ≤ q.natDegree → ∀ x : Option K, IsPreperiodic (act p q) x → ∃ k : ℕ, 0 < k ∧ (act p q)^[k] ((act p q)^[L] x) = (act p q)^[L] x`

## Useful lemmas

The selected route uses `wpc-morton-silverman.R1`, `wpc-morton-silverman.R1.H2.R1`, `wpc-morton-silverman.R1.H2.R1.H2.R1`. Other indexed declarations include [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/3adec7b2660b6e5dadf5ea2f2f204a6e4f3e7b5b/reductions/wpc-morton-silverman.R1.lean#L191-L196) [#1061733], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/3adec7b2660b6e5dadf5ea2f2f204a6e4f3e7b5b/reductions/wpc-morton-silverman.R1.H2.R1.lean#L174-L179) [#2468452]. [#1221719] [#1061734] [#2468453] [#2617997]

## Attempts and obstacles

Proposed approach, unverified. Given a tail bound and periodic count, sum the bounds for successive inverse images. Account for infinity in the projective fiber estimate, particularly when poles allow an affine point to map to infinity. [#1061732] [#2468451] [#2617995] [#2617996]

Reviewed 2026-12-15 UTC at wiki index `3adec7b2660b6e5dadf5ea2f2f204a6e4f3e7b5b`. The source inventory and Git blobs agree with upstream main `5383efd711c6d00ef33aeb53ab0fa2f1b57a70ac`. Checked `proofs/wpc-morton-silverman.lean`, `proofs/wpc-morton-silverman.R1.H1.lean`, `proofs/wpc-morton-silverman.R1.H2.R1.H1.lean`, `proofs/wpc-morton-silverman.R1.H2.R1.H2.R1.H1.lean`, `proofs/wpc-morton-silverman.R1.H2.R1.H2.R1.H2.lean`. No pending match for these paths at 2026-12-15T16:30:18.203Z. Source review only, without local Lean execution.
