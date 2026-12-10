# Total Colouring Conjecture (Behzad)

**Left to Solve ID** `opg-behzads-conjecture`

## Summary

The total coloring conjecture predicts that the total chromatic number is either the maximum degree plus one or plus two.

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/statements/opg-behzads-conjecture.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/opg-behzads-conjecture)

```lean
∀ (V : Type) [Fintype V] [Nonempty V] (G : SimpleGraph V) [DecidableRel G.Adj], totalChromaticNumber G = G.maxDegree + 1 ∨ totalChromaticNumber G = G.maxDegree + 2
```

## Reduction tree

The selected leaf asks for explicit vertex and edge color assignments for a connected graph in the residual degree and order range.

- `opg-behzads-conjecture.R2` uses `H1 → H2 → type_of% @OMA.S_opg_behzads_conjecture.main`. [#1130539] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/opg-behzads-conjecture.R2.lean#L449-L467)
- `opg-behzads-conjecture.R2.H1.R2` uses `H1 → H2 → H3 → OMA.R_opg_behzads_conjecture_R2.H1`. [#1130518] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/opg-behzads-conjecture.R2.H1.R2.lean#L439-L453)
- `opg-behzads-conjecture.R2.H2.R1` uses `H1 → H2 → OMA.R_opg_behzads_conjecture_R2.H2`. [#1130524] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/opg-behzads-conjecture.R2.H2.R1.lean#L32-L36)
- `opg-behzads-conjecture.R2.H2.R1.H2.R1` uses `H1 → H2 → OMA.R_opg_behzads_conjecture_R2_H2_R1.H2`. [#1130521] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/opg-behzads-conjecture.R2.H2.R1.H2.R1.lean#L51-L53)

## Open hypotheses

- `opg-behzads-conjecture.R2.H2.R1.H2.R1.H2` is open. [#1130520] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/opg-behzads-conjecture.R2.H2.R1.H2.R1.lean#L45-L49)

```lean
∀ (n D : ℕ) (G : SimpleGraph (Fin n)) [DecidableRel G.Adj], G.Connected → 6 ≤ D → G.maxDegree ≤ D → D + 2 ≤ n → ∃ (cv : Fin n → Fin (D + 2)) (ce : G.edgeSet → Fin (D + 2)), OMA.S_opg_behzads_conjecture.IsTotalColoring G cv ce
```

## Useful lemmas

- [Accepted proof of `opg-behzads-conjecture.R2.H1.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/opg-behzads-conjecture.R2.H1.R2.H1.lean) establishes `OMA.R_opg_behzads_conjecture_R2_H1_R2.H1`.
- [Accepted proof of `opg-behzads-conjecture.R2.H1.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/opg-behzads-conjecture.R2.H1.R2.H2.lean) establishes `OMA.R_opg_behzads_conjecture_R2_H1_R2.H2`.
- [Accepted proof of `opg-behzads-conjecture.R2.H1.R2.H3`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/opg-behzads-conjecture.R2.H1.R2.H3.lean) establishes `OMA.R_opg_behzads_conjecture_R2_H1_R2.H3`.
- [Accepted proof of `opg-behzads-conjecture.R2.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/opg-behzads-conjecture.R2.H2.R1.H1.lean) establishes `OMA.R_opg_behzads_conjecture_R2_H2_R1.H1`.
- [Accepted proof of `opg-behzads-conjecture.R2.H2.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/opg-behzads-conjecture.R2.H2.R1.H2.R1.H1.lean) establishes `OMA.R_opg_behzads_conjecture_R2_H2_R1_H2_R1.H1`.

## Attempts and obstacles

Root reports isolate degree at least six as open and point to reduced branches. No reported witness establishes the uniform D+2 assignment in the selected leaf.

[Failure history](https://wiki.lefttosolve.com/api/failures?target=opg-behzads-conjecture)

### Proof lead

For this residual case, formulate an extension or recoloring lemma on the total graph. Verify simultaneously the vertex adjacency, edge adjacency, and incidence restrictions before using regular graph or list-coloring results on one part of the total graph.

### Verification

Checked on 2026-12-10 against wiki index `df2f84311089e48341b6b83fdcdb3197eba3479e` and upstream main `ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36`. Exact proof paths checked on main and in the pending snapshot at 2026-12-10T17:46:21.098Z include `proofs/opg-behzads-conjecture.R2.H2.R1.H2.R1.H2.lean` `proofs/opg-behzads-conjecture.lean`. No new Lean proof or computation was run. The exact root, frontier and accepted certificate paths were rechecked on upstream main `cb23ffbe494c2c588e2edae94fef2b6e06cb25e7`.
