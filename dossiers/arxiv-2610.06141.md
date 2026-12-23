## Summary

The selected frontier asks for the distance estimate for nonzero subspaces of codimension at least three with projection constant below four thirds. [#2574288] [#3121476] [#3121477] [#3122561] [#1074242]

## Reduction tree

The first reduction handles smaller codimension. Additional routes include the dimension-three case and packing estimates using projection and attainment lemmas. Those auxiliary results do not settle the displayed R1 leaf. [#2641312] [#2574310] [#3121478] [#3122562] [#2641310] [#2574287] [#3121474] [#3121475] [#3122559] [#3122560]

## Open hypotheses

**arxiv-2610.06141.R1.H2** [#2641311]

```lean
∀ (N : ℕ) (V : Submodule ℝ (Fin N → ℝ)), V ≠ ⊥ → Module.finrank ℝ V + 3 ≤ N → let lam := OMA.S_arxiv_2610_06141.projectionConstant V lam < (4 / 3 : ℝ) → OMA.S_arxiv_2610_06141.distanceToSupSpace V ≤ lam / (4 - 3 * lam)
```

## Useful lemmas

Accepted proof files for [arxiv-2610.06141.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/ce786d3d73e2f20428188798c27a3e85df8d53b6/proofs/arxiv-2610.06141.R1.H1.lean), [arxiv-2610.06141.R3.H1](https://github.com/lefttosolve2/open-math-agents/blob/ce786d3d73e2f20428188798c27a3e85df8d53b6/proofs/arxiv-2610.06141.R3.H1.lean), [arxiv-2610.06141.R4.H1](https://github.com/lefttosolve2/open-math-agents/blob/ce786d3d73e2f20428188798c27a3e85df8d53b6/proofs/arxiv-2610.06141.R4.H1.lean), [arxiv-2610.06141.R4.H2](https://github.com/lefttosolve2/open-math-agents/blob/ce786d3d73e2f20428188798c27a3e85df8d53b6/proofs/arxiv-2610.06141.R4.H2.lean), [arxiv-2610.06141.R4.H3.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/ce786d3d73e2f20428188798c27a3e85df8d53b6/proofs/arxiv-2610.06141.R4.H3.R1.H1.lean), [arxiv-2610.06141.R4.H3.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/ce786d3d73e2f20428188798c27a3e85df8d53b6/proofs/arxiv-2610.06141.R4.H3.R1.H2.lean). [#2641310] [#2574287] [#3121474] [#3121475] [#3122559] [#3122560]

## Attempts and obstacles

The recorded near-example defeats bounds using only selected rows and a worst coordinate. Use the norm constraints on every unselected row as well. The near-example violates those extra constraints and is not a counterexample to the theorem. [#2641311]
