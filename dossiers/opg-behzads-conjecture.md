# Behzad’s total coloring conjecture for connected graphs

**Left to Solve ID** `opg-behzads-conjecture` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/opg-behzads-conjecture)

## Summary

Color vertices and edges together with at most two more colors than the maximum degree, respecting adjacency and incidence. [`OMA.S_opg_behzads_conjecture.main`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/statements/opg-behzads-conjecture.lean#L46-L50) [#1218570]

## Reduction tree

The current route uses opg-behzads-conjecture.R2, opg-behzads-conjecture.R2.H1.R2, opg-behzads-conjecture.R2.H2.R1, opg-behzads-conjecture.R2.H2.R1.H2.R1. Its remaining leaves are listed below.

[`opg-behzads-conjecture.R1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R1.lean#L205-L215) [#1055795] is conditional on `H1 → H2 → type_of% @OMA.S_opg_behzads_conjecture.main`.
[`opg-behzads-conjecture.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R1.H2.R1.lean#L166-L178) [#1055786] is conditional on `H1 → H2 → OMA.R_opg_behzads_conjecture_R1.H2`.
[`opg-behzads-conjecture.R2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.lean#L449-L467) [#1055874] is conditional on `H1 → H2 → type_of% @OMA.S_opg_behzads_conjecture.main`.
[`opg-behzads-conjecture.R2.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.H1.R1.lean#L676-L678) [#1055843] is conditional on `H1 → H2 → H3 → OMA.R_opg_behzads_conjecture_R2.H1`.
[`opg-behzads-conjecture.R2.H1.R1.H3.R1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.H1.R1.H3.R1.lean#L1419-L1433) [#1055826] is conditional on `H1 → H2 → OMA.R_opg_behzads_conjecture_R2_H1_R1.H3`.
[`opg-behzads-conjecture.R2.H1.R2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.H1.R2.lean#L439-L453) [#1055853] is conditional on `H1 → H2 → H3 → OMA.R_opg_behzads_conjecture_R2.H1`.
[`opg-behzads-conjecture.R2.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.H2.R1.lean#L32-L36) [#1055859] is conditional on `H1 → H2 → OMA.R_opg_behzads_conjecture_R2.H2`.
[`opg-behzads-conjecture.R2.H2.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.H2.R1.H2.R1.lean#L51-L53) [#1055856] is conditional on `H1 → H2 → OMA.R_opg_behzads_conjecture_R2_H2_R1.H2`.
[`opg-behzads-conjecture.R2.H2.R1.H2.R2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.H2.R1.H2.R2.lean#L240-L243) [#2393386] is conditional on `H1 → H2 → H3 → OMA.R_opg_behzads_conjecture_R2_H2_R1.H2`.
[`opg-behzads-conjecture.R2.H2.R2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.H2.R2.lean#L33-L37) [#2671282] is conditional on `H1 → H2 → OMA.R_opg_behzads_conjecture_R2.H2`.
[Proof of opg-behzads-conjecture.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/opg-behzads-conjecture.R1.H1.lean#L103-L106) [#1055787]
[Proof of opg-behzads-conjecture.R2.H1.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/opg-behzads-conjecture.R2.H1.R1.H1.lean#L960-L964) [#1055827]
[Proof of opg-behzads-conjecture.R2.H1.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/opg-behzads-conjecture.R2.H1.R1.H2.lean#L2912-L2936) [#1055828]
[Proof of opg-behzads-conjecture.R2.H1.R1.H3.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/opg-behzads-conjecture.R2.H1.R1.H3.R1.H1.lean#L345-L349) [#1055796]
[Proof of opg-behzads-conjecture.R2.H1.R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/opg-behzads-conjecture.R2.H1.R2.H1.lean#L9371-L9396) [#1055844]
[Proof of opg-behzads-conjecture.R2.H1.R2.H2](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/opg-behzads-conjecture.R2.H1.R2.H2.lean#L5234-L5235) [#1055845]
[Proof of opg-behzads-conjecture.R2.H1.R2.H3](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/opg-behzads-conjecture.R2.H1.R2.H3.lean#L10965-L11013) [#1055846]
[Proof of opg-behzads-conjecture.R2.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/opg-behzads-conjecture.R2.H2.R1.H1.lean#L13-L51) [#1055857]
[Proof of opg-behzads-conjecture.R2.H2.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/opg-behzads-conjecture.R2.H2.R1.H2.R1.H1.lean#L157-L318) [#1055854]
[Proof of opg-behzads-conjecture.R2.H2.R1.H2.R2.H3](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/opg-behzads-conjecture.R2.H2.R1.H2.R2.H3.lean#L12-L222) [#2393378]

## Open hypotheses

- [`opg-behzads-conjecture.R2.H2.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.H2.R1.H2.R1.lean#L45-L49) [#1055855]

  `∀ (n D : ℕ) (G : SimpleGraph (Fin n)) [DecidableRel G.Adj], G.Connected → 6 ≤ D → G.maxDegree ≤ D → D + 2 ≤ n → ∃ (cv : Fin n → Fin (D + 2)) (ce : G.edgeSet → Fin (D + 2)), OMA.S_opg_behzads_conjecture.IsTotalColoring G cv ce`

## Useful lemmas

The accepted small-order branch leaves connected graphs on at least D + 2 vertices with maximum degree bounded by D ≥ 6. The alternative split at degrees six and seven uses the actual maximum degree, so its hypotheses differ from the bound D.

- [`opg-behzads-conjecture.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R1.lean#L31-L40) [#1055788] (open) The complete quantified statement is in the linked declaration.
- [`opg-behzads-conjecture.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R1.H2.R1.lean#L152-L156) [#1055784] (open) The complete quantified statement is in the linked declaration.
- [`opg-behzads-conjecture.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R1.H2.R1.lean#L160-L164) [#1055785] (open) The complete quantified statement is in the linked declaration.
- [`opg-behzads-conjecture.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.lean#L32-L36) [#1055860] (open) The complete quantified statement is in the linked declaration.
- [`opg-behzads-conjecture.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.lean#L39-L43) [#1055861] (open) The complete quantified statement is in the linked declaration.
- [`opg-behzads-conjecture.R2.H1.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.H1.R1.lean#L44-L47) [#1055829] (open) The complete quantified statement is in the linked declaration.
- [`opg-behzads-conjecture.R2.H1.R1.H3.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.H1.R1.H3.R1.lean#L51-L58) [#1055797] (open) The complete quantified statement is in the linked declaration.
- [`opg-behzads-conjecture.R2.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.H2.R1.lean#L26-L30) [#1055858] (open) The complete quantified statement is in the linked declaration.
- [`opg-behzads-conjecture.R2.H2.R1.H2.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.H2.R1.H2.R2.lean#L16-L19) [#2393376] (open) The complete quantified statement is in the linked declaration.
- [`opg-behzads-conjecture.R2.H2.R1.H2.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.H2.R1.H2.R2.lean#L22-L25) [#2393377] (open) The complete quantified statement is in the linked declaration.
- [`opg-behzads-conjecture.R2.H2.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.H2.R2.lean#L20-L24) [#2671280] (open) The complete quantified statement is in the linked declaration.
- [`opg-behzads-conjecture.R2.H2.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.H2.R2.lean#L27-L31) [#2671281] (open) The complete quantified statement is in the linked declaration.
- [`opg-behzads-conjecture.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R1.lean#L23-L27) [#1055787] (solved) The complete quantified statement is in the linked declaration.
- [`opg-behzads-conjecture.R2.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.H1.R1.lean#L32-L35) [#1055827] (solved) The complete quantified statement is in the linked declaration.
- [`opg-behzads-conjecture.R2.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.H1.R1.lean#L38-L41) [#1055828] (solved) The complete quantified statement is in the linked declaration.
- [`opg-behzads-conjecture.R2.H1.R1.H3.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.H1.R1.H3.R1.lean#L35-L46) [#1055796] (solved) The complete quantified statement is in the linked declaration.
- [`opg-behzads-conjecture.R2.H1.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.H1.R2.lean#L29-L43) [#1055844] (solved) The complete quantified statement is in the linked declaration.
- [`opg-behzads-conjecture.R2.H1.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.H1.R2.lean#L47-L60) [#1055845] (solved) The complete quantified statement is in the linked declaration.
- [`opg-behzads-conjecture.R2.H1.R2.H3`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.H1.R2.lean#L64-L95) [#1055846] (solved) The complete quantified statement is in the linked declaration.
- [`opg-behzads-conjecture.R2.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.H2.R1.lean#L19-L23) [#1055857] (solved) The complete quantified statement is in the linked declaration.
- [`opg-behzads-conjecture.R2.H2.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.H2.R1.H2.R1.lean#L33-L41) [#1055854] (solved) The complete quantified statement is in the linked declaration.
- [`opg-behzads-conjecture.R2.H2.R1.H2.R2.H3`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/opg-behzads-conjecture.R2.H2.R1.H2.R2.lean#L28-L34) [#2393378] (solved) The complete quantified statement is in the linked declaration.

## Attempts and obstacles

Try deleting a vertex of degree at most two. After coloring the smaller graph componentwise, each incident edge excludes at most D colors at its old endpoint. Choose distinct remaining colors, then color the restored vertex avoiding at most four colors. The high minimum-degree case remains.

Reviewed 2026-12-16 at wiki index `2d7e08e8f496e94fa5c41b790fac2a1101818efc` against upstream main `d510b30f03f945ee6ebd194a1247166a9c1b209d`. Checked paths `proofs/opg-behzads-conjecture.R1.H1.lean` `proofs/opg-behzads-conjecture.R2.H1.R1.H1.lean` `proofs/opg-behzads-conjecture.R2.H1.R1.H2.lean` `proofs/opg-behzads-conjecture.R2.H1.R1.H3.R1.H1.lean` `proofs/opg-behzads-conjecture.R2.H1.R2.H1.lean` `proofs/opg-behzads-conjecture.R2.H1.R2.H2.lean` `proofs/opg-behzads-conjecture.R2.H1.R2.H3.lean` `proofs/opg-behzads-conjecture.R2.H2.R1.H1.lean` `proofs/opg-behzads-conjecture.R2.H2.R1.H2.R1.H1.lean` `proofs/opg-behzads-conjecture.R2.H2.R1.H2.R1.H2.lean` `proofs/opg-behzads-conjecture.R2.H2.R1.H2.R2.H3.lean` `proofs/opg-behzads-conjecture.lean` `reductions/opg-behzads-conjecture.R1.H2.R1.lean` `reductions/opg-behzads-conjecture.R1.lean` `reductions/opg-behzads-conjecture.R2.H1.R1.H3.R1.lean` `reductions/opg-behzads-conjecture.R2.H1.R1.lean` `reductions/opg-behzads-conjecture.R2.H1.R2.lean` `reductions/opg-behzads-conjecture.R2.H2.R1.H2.R1.lean` `reductions/opg-behzads-conjecture.R2.H2.R1.H2.R2.lean` `reductions/opg-behzads-conjecture.R2.H2.R1.lean` `reductions/opg-behzads-conjecture.R2.H2.R2.lean` `reductions/opg-behzads-conjecture.R2.lean` `statements/opg-behzads-conjecture.lean`. Root and frontier proof paths are absent at both revisions. Listed sources match. Source review only, without a local Lean run.
