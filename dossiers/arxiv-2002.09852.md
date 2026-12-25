# Optimal values of two linear-network losses differ by a projection residual

**Left to Solve ID** `arxiv-2002.09852`

Eftekhari (arXiv:2002.09852, Lemma 2, first assertion) relates two linear-network training losses for data `X` (`d_x × m`, with `XXᵀ` invertible) and `Y` (`d_y × m`). They are `L₂(P,Q) = ½‖Y − PQX‖_F²` and `L₂'(P,Q') = ½‖Y Proj_X − PQ'‖_F²` with rank-`r` factorizations. The identity is `−½‖Y Proj_X^⊥‖_F² + min L₂ = min L₂'`, where `Proj_X = Xᵀ(XXᵀ)⁻¹X`. The indexed statement is this identity with minima written as infima.
[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2002.09852) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/arxiv-2002.09852.lean#L39-L46) · [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/proofs/arxiv-2002.09852.lean#L58-L113)

## Reduction and accepted work

There is no reduction file. The root `OMA.S_arxiv_2002_09852.main` [#3334434] is solved by `OMA.solution` [#3332622]. It uses Pythagoras for the projection (`pyth`), which gives `‖Y − PQX‖² = ‖Y Proj_X − P(QX)‖² + ‖Y Proj_X^⊥‖²`, together with `X_mul_proj` and `proj_idem`. The change of variables `Q = Q'Xᵀ(XXᵀ)⁻¹` shows that the two infima range over the same values.

## Remaining Lean goal

There is no open leaf. The frontier reports `openNeeded 0` and `settled true`. The second assertion of the lemma, the correspondence of first- and second-order stationary points, is **not** stated.

## Proof lead

The optimal-value identity is closed. The natural next target is the omitted second assertion. The map `(P, Q) ↦ (P, QX)` should send second-order stationary points of `L₂` bijectively to those of `L₂'`, and conversely through `Q' ↦ Q'Xᵀ(XXᵀ)⁻¹`. Stating this needs gradients and Hessians on matrix spaces. Mathlib's `fderiv` on `Matrix` with the Frobenius norm should support it. The `Matrix.frobeniusNormedAddCommGroup` instance is scoped, so the statement must open it explicitly.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (`/api/info` snapshots before and after the evidence fetch, built 2026-12-25T03:21:15.254Z). Evidence: `/api/brief/arxiv-2002.09852`, `/api/problem/arxiv-2002.09852` (files: `statements/arxiv-2002.09852.lean`, `proofs/arxiv-2002.09852.lean`; 10 declarations; progress open 0, solved 1, closed true), `/api/frontier/arxiv-2002.09852` (openNeeded 0, settled true, disproved false), and declaration records `/api/decl/3334434`, `/api/decl/3332622`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/arxiv-2002.09852` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
