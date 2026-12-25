# Reid's conjecture: Ádám's conjecture for 3- but not 4-arc-connected tournaments

**Left to Solve ID** `reid-conjecture-adam-three-arc-connected-tournaments`

Ádám's conjecture says that every digraph with a directed cycle has an arc whose reversal decreases the number of cycles. Reid (1984) conjectured that this holds for tournaments that are 3-arc-connected but not 4-arc-connected, having proved the 2-but-not-3 case. Salas' 2016 CSU San Bernardino thesis proved one subcase and described the question as open. The accepted proof here settles the full conjecture as stated.
[Wiki problem](https://wiki.lefttosolve.com/problem/reid-conjecture-adam-three-arc-connected-tournaments) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/reid-conjecture-adam-three-arc-connected-tournaments.lean) · [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/proofs/reid-conjecture-adam-three-arc-connected-tournaments.lean)

## Reduction and accepted work

There is no reduction file. The root `OMA.S_reid_conjecture_adam_three_arc_connected_tournaments.main` [#3218827] is solved by `OMA.solution` [#3303495]. The proof file is large: the wiki reports 416 skipped declarations. The statement encodes tournaments on `Fin n` by an irreflexive relation `adj` with exactly one direction between distinct vertices, `IsArcConnected adj k` following the source's definition (reversing fewer than `k` arcs keeps the tournament strongly connected), and `cycles` as the set of directed cycles.

## Remaining Lean goal

There is no open leaf. The frontier reports `openNeeded 0` and `settled true`. The solved statement is: for every tournament on `Fin n` that is 3-arc-connected but not 4-arc-connected, there is an arc `a → b` with `(cycles (reverse adj a b)).ncard < (cycles adj).ncard`.

## Proof lead

This closes an open conjecture in formal form, so the main follow-up is verification. Check that `cycles` counts directed cycles as subgraphs, not as cyclic vertex sequences, and that `ncard` is finite, so that the inequality is meaningful. Then extract the human-readable argument from the proof file and compare it with Salas' Chapter 5 subcase. The natural next target is the `k`-but-not-`(k+1)`-arc-connected case for `k ≥ 4`, toward Ádám's conjecture for tournaments. Ádám's conjecture is false for general digraphs with multiple arcs (Grinberg's counterexample), but it is open for simple digraphs, as recalled here without a check.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (nearest `/api/info` snapshot, built 2026-12-25T02:44:12.340Z). Evidence: `/api/brief/reid-conjecture-adam-three-arc-connected-tournaments`, `/api/problem/reid-conjecture-adam-three-arc-connected-tournaments` (files: `statements/reid-conjecture-adam-three-arc-connected-tournaments.lean`, `proofs/reid-conjecture-adam-three-arc-connected-tournaments.lean`; 11 declarations; progress open 0, solved 1, closed true), `/api/frontier/reid-conjecture-adam-three-arc-connected-tournaments` (openNeeded 0, settled true, disproved false), and declaration records `/api/decl/3218827`, `/api/decl/3303495`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/reid-conjecture-adam-three-arc-connected-tournaments` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
