# arxiv-2504.16205

**Left to Solve ID** `arxiv-2504.16205` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2504.16205)

## Summary

Find a Hamiltonian cycle in the regular connected two-orbit graph outside the excluded generalized Petersen family. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/statements/arxiv-2504.16205.lean#L24-L29) [#1070884]

## Reduction tree

For prime orbit size the accepted result uses two distinct cross offsets. The remaining work includes the unique offset and the composite orbit obstruction. [arxiv-2504.16205.R1](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/arxiv-2504.16205.R1.lean#L334-L350) [#990101] derives its target conditionally from `H1 → H2`. [arxiv-2504.16205.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/arxiv-2504.16205.R1.H2.R1.lean#L1711-L1808) [#2573276] derives its target conditionally from `H1 → H2 → OMA.R_arxiv_2504_16205_R1.H2`. [arxiv-2504.16205.R2](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/arxiv-2504.16205.R2.lean#L169-L187) [#2287672] derives its target conditionally from `H1 → H2 → H3`. [Accepted proof of arxiv-2504.16205.R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/proofs/arxiv-2504.16205.R2.H1.lean#L147-L171) [#2287663]

## Open hypotheses

- [`arxiv-2504.16205.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/arxiv-2504.16205.R2.lean#L51-L59) [#2287664]

  `∀ (m : ℕ) [NeZero m] (G : SimpleGraph (ZMod m × Fin 2)) (d : ℕ), 1 < m → (∀ u v, G.Adj u v → G.Adj (u.1 + 1, u.2) (v.1 + 1, v.2)) → (∀ v, (G.neighborSet v).ncard = d) → 3 ≤ d → G.Connected → ¬ (∃ m' : ℕ, ∃ _ : NeZero m', m' % 6 = 5 ∧ Nonempty (G ≃g OMA.S_arxiv_2504_16205.GP2 m')) → (∃ c : ZMod m, ∀ y : ZMod m, G.Adj (0, 0) (y, 1) ↔ y = c) → ∃ (a : ZMod m × Fin 2) (p : G.Walk a a), p.IsHamiltonianCycle`
- [`arxiv-2504.16205.R2.H3`](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/arxiv-2504.16205.R2.lean#L63-L71) [#2287665]

  `∀ (m : ℕ) [NeZero m] (G : SimpleGraph (ZMod m × Fin 2)) (d : ℕ), 1 < m → ¬ Nat.Prime m → (∀ u v, G.Adj u v → G.Adj (u.1 + 1, u.2) (v.1 + 1, v.2)) → (∀ v, (G.neighborSet v).ncard = d) → 3 ≤ d → G.Connected → ¬ (∃ m' : ℕ, ∃ _ : NeZero m', m' % 6 = 5 ∧ Nonempty (G ≃g OMA.S_arxiv_2504_16205.GP2 m')) → (∃ c₁ c₂ : ZMod m, c₁ ≠ c₂ ∧ G.Adj (0, 0) (c₁, 1) ∧ G.Adj (0, 0) (c₂, 1)) → ∃ (a : ZMod m × Fin 2) (p : G.Walk a a), p.IsHamiltonianCycle`

## Useful lemmas

The selected route uses `arxiv-2504.16205.R2`. Other indexed declarations include [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/arxiv-2504.16205.R1.lean#L40-L46) [#990091], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/arxiv-2504.16205.R1.lean#L50-L57) [#990092], [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/arxiv-2504.16205.R1.H2.R1.lean#L65-L71) [#2573244], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/arxiv-2504.16205.R1.H2.R1.lean#L76-L86) [#2573245], [H1 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/arxiv-2504.16205.R2.lean#L41-L47) [#2287663]. [#1070884] [#990101] [#2573276] [#2287672]

## Attempts and obstacles

Proposed approach, unverified. Alternate two cross matchings. Every two steps translate the first layer by the difference of offsets, giving one cycle precisely when that difference generates the cyclic group. For composite size compute the resulting cosets and seek two-edge switches using additional edges. With a single cross matching one needs within-layer paths instead. [#2287664] [#2287665]

Reviewed 2026-12-15 UTC at wiki index `b685455f3de84776c1fc04cdcbd19151351a4030`. The source inventory and Git blobs agree with upstream main `1025069b9fd8922c0fd0dcbdf26ab656bee4cfbd`. Checked `proofs/arxiv-2504.16205.lean`, `proofs/arxiv-2504.16205.R2.H2.lean`, `proofs/arxiv-2504.16205.R2.H3.lean`. No pending match for these paths at 2026-12-15T05:24:44.418Z. Source review only, without local Lean execution.
