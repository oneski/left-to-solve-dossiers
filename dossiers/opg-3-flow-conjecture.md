# opg-3-flow-conjecture

**Left to Solve ID** `opg-3-flow-conjecture` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/opg-3-flow-conjecture)

## Summary

Construct a nowhere-zero integer three-flow on a four-edge-connected graph. [`OMA.S_opg_3_flow_conjecture.main`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/statements/opg-3-flow-conjecture.lean#L43-L46) [#1218374]

## Reduction tree

The current route uses opg-3-flow-conjecture.R2, opg-3-flow-conjecture.R2.H2.R2. Its remaining leaves are listed below.

[`opg-3-flow-conjecture.R1`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R1.lean#L198-L206) [#1055421] is conditional on `H1 → H2 → type_of% @OMA.S_opg_3_flow_conjecture.main`.
[`opg-3-flow-conjecture.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R1.H1.R1.lean#L711-L734) [#1055400] is conditional on `H1 → H2 → OMA.R_opg_3_flow_conjecture_R1.H1`.
[`opg-3-flow-conjecture.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R1.H2.R1.lean#L594-L604) [#1055414] is conditional on `H1 → H2 → OMA.R_opg_3_flow_conjecture_R1.H2`.
[`opg-3-flow-conjecture.R2`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R2.lean#L38-L42) [#1055434] is conditional on `H1 → H2 → type_of% @OMA.S_opg_3_flow_conjecture.main`.
[`opg-3-flow-conjecture.R2.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R2.H1.R1.lean#L49-L51) [#1055424] is conditional on `H1 → H2 → OMA.R_opg_3_flow_conjecture_R2.H1`.
[`opg-3-flow-conjecture.R2.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R2.H2.R1.lean#L34-L36) [#1055431] is conditional on `H1 → H2 → OMA.R_opg_3_flow_conjecture_R2.H2`.
[`opg-3-flow-conjecture.R2.H2.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R2.H2.R1.H2.R1.lean#L339-L345) [#1055428] is conditional on `H1 → H2 → OMA.R_opg_3_flow_conjecture_R2_H2_R1.H2`.
[`opg-3-flow-conjecture.R2.H2.R1.H2.R1.H2.R2`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R2.H2.R1.H2.R1.H2.R2.lean#L155-L166) [#2620018] is conditional on `H1 → H2 → OMA.R_opg_3_flow_conjecture_R2_H2_R1_H2_R1.H2`.
[`opg-3-flow-conjecture.R2.H2.R1.H2.R2`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R2.H2.R1.H2.R2.lean#L882-L963) [#2437369] is conditional on `H1 → H2 → OMA.R_opg_3_flow_conjecture_R2_H2_R1.H2`.
[`opg-3-flow-conjecture.R2.H2.R2`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R2.H2.R2.lean#L69-L75) [#2108945] is conditional on `H1 → H2 → OMA.R_opg_3_flow_conjecture_R2.H2`.
[Proof of opg-3-flow-conjecture.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/proofs/opg-3-flow-conjecture.R1.H2.R1.H1.lean#L6326-L6328) [#1055412]
[Proof of opg-3-flow-conjecture.R1.H2.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/proofs/opg-3-flow-conjecture.R1.H2.R1.H2.lean#L6326-L6327) [#1055413]
[Proof of opg-3-flow-conjecture.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/proofs/opg-3-flow-conjecture.R1.H2.lean#L2689-L2691) [#1055420]
[Proof of opg-3-flow-conjecture.R2.H1.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/proofs/opg-3-flow-conjecture.R2.H1.R1.H1.lean#L336-L350) [#1055422]
[Proof of opg-3-flow-conjecture.R2.H1.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/proofs/opg-3-flow-conjecture.R2.H1.R1.H2.lean#L2219-L2274) [#1055423]
[Proof of opg-3-flow-conjecture.R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/proofs/opg-3-flow-conjecture.R2.H1.lean#L2681-L2682) [#1055432]
[Proof of opg-3-flow-conjecture.R2.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/proofs/opg-3-flow-conjecture.R2.H2.R1.H1.lean#L253-L350) [#1055429]
[Proof of opg-3-flow-conjecture.R2.H2.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/proofs/opg-3-flow-conjecture.R2.H2.R1.H2.R1.H1.lean#L673-L685) [#1055426]
[Proof of opg-3-flow-conjecture.R2.H2.R2.H2](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/proofs/opg-3-flow-conjecture.R2.H2.R2.H2.lean#L328-L329) [#2108944]

## Open hypotheses

- [`opg-3-flow-conjecture.R2.H2.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R2.H2.R2.lean#L49-L57) [#2108943]

  `∀ (V E : Type) [Fintype V] [Fintype E] [DecidableEq V] (tail head : E → V), EdgeConnected tail head 4 → ¬ EdgeConnected tail head 6 → ∃ rev : E → Bool, let src := fun e => if rev e then head e else tail e let dst := fun e => if rev e then tail e else head e ∀ U : Finset V, (Finset.univ.filter fun e => src e ∉ U ∧ dst e ∈ U).card ≤ 2 * (Finset.univ.filter fun e => src e ∈ U ∧ dst e ∉ U).card`

## Useful lemmas

The remaining orientation problem assumes six-edge-connectivity fails. A single choice of reversals must bound incoming edges by twice outgoing edges on every cut.

- [`opg-3-flow-conjecture.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R1.lean#L188-L191) [#1055419] (open) The complete quantified statement is in the linked declaration.
- [`opg-3-flow-conjecture.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R1.H1.R1.lean#L692-L699) [#1055398] (open) The complete quantified statement is in the linked declaration.
- [`opg-3-flow-conjecture.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R1.H1.R1.lean#L702-L709) [#1055399] (open) The complete quantified statement is in the linked declaration.
- [`opg-3-flow-conjecture.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R2.lean#L33-L36) [#1055433] (open) The complete quantified statement is in the linked declaration.
- [`opg-3-flow-conjecture.R2.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R2.H2.R1.lean#L26-L32) [#1055430] (open) The complete quantified statement is in the linked declaration.
- [`opg-3-flow-conjecture.R2.H2.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R2.H2.R1.H2.R1.lean#L330-L337) [#1055427] (open) The complete quantified statement is in the linked declaration.
- [`opg-3-flow-conjecture.R2.H2.R1.H2.R1.H2.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R2.H2.R1.H2.R1.H2.R2.lean#L126-L138) [#2620016] (open) The complete quantified statement is in the linked declaration.
- [`opg-3-flow-conjecture.R2.H2.R1.H2.R1.H2.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R2.H2.R1.H2.R1.H2.R2.lean#L141-L153) [#2620017] (open) The complete quantified statement is in the linked declaration.
- [`opg-3-flow-conjecture.R2.H2.R1.H2.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R2.H2.R1.H2.R2.lean#L320-L337) [#2437366] (open) The complete quantified statement is in the linked declaration.
- [`opg-3-flow-conjecture.R2.H2.R1.H2.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R2.H2.R1.H2.R2.lean#L340-L357) [#2437367] (open) The complete quantified statement is in the linked declaration.
- [`opg-3-flow-conjecture.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R1.lean#L193-L196) [#1055420] (solved) The complete quantified statement is in the linked declaration.
- [`opg-3-flow-conjecture.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R1.H2.R1.lean#L577-L583) [#1055412] (solved) The complete quantified statement is in the linked declaration.
- [`opg-3-flow-conjecture.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R1.H2.R1.lean#L586-L592) [#1055413] (solved) The complete quantified statement is in the linked declaration.
- [`opg-3-flow-conjecture.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R2.lean#L28-L30) [#1055432] (solved) `∀ (V E : Type) [Fintype V] [Fintype E] [DecidableEq V] (tail head : E → V), EdgeConnected tail head 6 → ∃ f : E → ℤ, IsNowhereZeroFlow tail head 3 f`
- [`opg-3-flow-conjecture.R2.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R2.H1.R1.lean#L34-L39) [#1055422] (solved) The complete quantified statement is in the linked declaration.
- [`opg-3-flow-conjecture.R2.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R2.H1.R1.lean#L42-L47) [#1055423] (solved) The complete quantified statement is in the linked declaration.
- [`opg-3-flow-conjecture.R2.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R2.H2.R1.lean#L19-L24) [#1055429] (solved) The complete quantified statement is in the linked declaration.
- [`opg-3-flow-conjecture.R2.H2.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R2.H2.R1.H2.R1.lean#L316-L327) [#1055426] (solved) The complete quantified statement is in the linked declaration.
- [`opg-3-flow-conjecture.R2.H2.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/db20ca2e9191a5537d12fe69ed3874c03e1da280/reductions/opg-3-flow-conjecture.R2.H2.R2.lean#L60-L67) [#2108944] (solved) The complete quantified statement is in the linked declaration.

## Attempts and obstacles

Start with a cut of size four or five. Applying the inequality also to its complement forces a two-two or two-three split. Seek compatible orientations of the contracted sides and prove the bound for cuts meeting both sides before gluing.

Reviewed 2026-12-16 at wiki index `db20ca2e9191a5537d12fe69ed3874c03e1da280` against upstream main `e7f3012bac1c63db278975046092823cdf4decc9`. Checked paths `proofs/opg-3-flow-conjecture.R1.H2.R1.H1.lean` `proofs/opg-3-flow-conjecture.R1.H2.R1.H2.lean` `proofs/opg-3-flow-conjecture.R1.H2.lean` `proofs/opg-3-flow-conjecture.R2.H1.R1.H1.lean` `proofs/opg-3-flow-conjecture.R2.H1.R1.H2.lean` `proofs/opg-3-flow-conjecture.R2.H1.lean` `proofs/opg-3-flow-conjecture.R2.H2.R1.H1.lean` `proofs/opg-3-flow-conjecture.R2.H2.R1.H2.R1.H1.lean` `proofs/opg-3-flow-conjecture.R2.H2.R2.H1.lean` `proofs/opg-3-flow-conjecture.R2.H2.R2.H2.lean` `proofs/opg-3-flow-conjecture.lean` `reductions/opg-3-flow-conjecture.R1.H1.R1.lean` `reductions/opg-3-flow-conjecture.R1.H2.R1.lean` `reductions/opg-3-flow-conjecture.R1.lean` `reductions/opg-3-flow-conjecture.R2.H1.R1.lean` `reductions/opg-3-flow-conjecture.R2.H2.R1.H2.R1.H2.R2.lean` `reductions/opg-3-flow-conjecture.R2.H2.R1.H2.R1.lean` `reductions/opg-3-flow-conjecture.R2.H2.R1.H2.R2.lean` `reductions/opg-3-flow-conjecture.R2.H2.R1.lean` `reductions/opg-3-flow-conjecture.R2.H2.R2.lean` `reductions/opg-3-flow-conjecture.R2.lean` `statements/opg-3-flow-conjecture.lean`. Root and frontier proof paths are absent at both revisions. Listed sources match. Source review only, without a local Lean run.
