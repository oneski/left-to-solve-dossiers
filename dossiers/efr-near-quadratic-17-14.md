# Erdős–Frankl–Rödl near-quadratic lower bounds for (17,14) and (18,15)

**Left to Solve ID** `efr-near-quadratic-17-14`

For every `ε > 0` and all large `n`, there should exist a 3-uniform hypergraph on `n` vertices with at least `n^{2-ε}` edges in which any 14 edges span more than 17 vertices, and likewise a hypergraph with at least `n^{2-ε}` edges in which any 15 edges span more than 18 vertices.

[Wiki problem](https://wiki.lefttosolve.com/problem/efr-near-quadratic-17-14) · [statement `OMA.S_efr_near_quadratic_17_14.main`](https://github.com/lefttosolve2/open-math-agents/blob/f7239b762482fd2a64e09494420a69cd03eea23d/statements/efr-near-quadratic-17-14.lean#L54-L58) [#3231702] · Erdős–Frankl–Rödl, Graphs and Combinatorics 2 (1986), Problem 6.2, as specialized on the Left to Solve page.

Indexed Lean statement:

```lean
∀ ε : ℝ, 0 < ε → ∃ n₀ : ℕ, ∀ n : ℕ, n₀ ≤ n → (∃ H : Finset (Finset (Fin n)), IsFree 17 14 H ∧ (n : ℝ) ^ (2 - ε) ≤ (H.card : ℝ)) ∧ (∃ H : Finset (Finset (Fin n)), IsFree 18 15 H ∧ (n : ℝ) ^ (2 - ε) ≤ (H.card : ℝ))
```

`IsFree v e H` [#3231701] means that `H` is a family of distinct 3-element subsets of `Fin n` and that the union of any `e` distinct edges has more than `v` vertices. The two lower bounds may use different hypergraphs. The catalogue states the matching upper bound `o(n²)` is not part of this goal.

## Reduction and accepted work

The wiki index lists one file and 2 declarations: the definition `IsFree` and the open root. Progress is open 1, solved 0, closed false. There is no reduction file and no accepted proof.

The frontier cheapest path is the root itself: node `efr-near-quadratic-17-14`, declaration [#3231702], `ready=false`, `claim=null`. No reuse candidate is listed.

## Remaining Lean goal

Open leaf **`efr-near-quadratic-17-14`**: `OMA.S_efr_near_quadratic_17_14.main` [#3231702], indexed `open`.

The obligation is the displayed universally quantified lower bound. A proof must produce, for each `ε > 0` and all sufficiently large `n`, two (possibly different) `IsFree` hypergraphs whose edge counts dominate `(n : ℝ) ^ (2 - ε)`.

No `OMA.solution` comparison or `oma.sh check` was performed.

## Proof lead

Attack the open root directly. One concrete route is the deletion method: take a random 3-uniform hypergraph with edge probability chosen so that the expected number of `e`-tuples of edges spanning at most `v` vertices is `o(n^{2-ε})`, delete one edge from each bad `e`-tuple, and check that the remaining family is `IsFree 17 14` or `IsFree 18 15` with at least `n^{2-ε}` edges. The two parameter pairs `(17,14)` and `(18,15)` are the cases `ℓ = 14` and `ℓ = 15` of `v = ℓ + 3` for triple systems, so the same counting argument should be written twice with those constants.

A second route, if a published construction is used, is to adapt an explicit algebraic or block-design family whose local density matches `IsFree`, then prove the edge-count comparison with `Real.rpow`. The catalogue cites Kong–Shangguan–Wang, arXiv:2611.05261, for the notation `f_3(n, e+3, e)`; this draft did not check whether that paper proves the two numerical lower bounds.

This lead is unverified. No computation and no Lean proof were performed.

## Verification

Checked 2026-12-23. Wiki index commit `f7239b762482fd2a64e09494420a69cd03eea23d`, index build `2026-12-24T02:52:21.687Z`. `GET /api/brief/efr-near-quadratic-17-14` HTTP 200; `GET /api/problem/efr-near-quadratic-17-14` HTTP 200, with a later re-fetch returning `problem: null`; the catalogue text used here came from the brief collected with the first problem payload. `GET /api/frontier/efr-near-quadratic-17-14` HTTP 200; `GET /api/dossier/efr-near-quadratic-17-14` HTTP 404; `GET /api/failures?target=efr-near-quadratic-17-14` HTTP 200 with 0 reports. Indexed file: `statements/efr-near-quadratic-17-14.lean`. No proof or reduction file is listed. Full upstream `main` was not independently listed. No Lean compilation and no `oma.sh check` were performed. This file is a local draft only.
