# Decidability of determinacy of a path query by unions of path-query views

**Left to Solve ID** `path-query-determinacy-union-views`

On finite directed graphs, `q_k` returns pairs joined by a walk of exactly `k` edges, and `q_S` returns pairs joined by a walk with length in a finite set `S`. The problem, from the ICDT 2015 literature on view determinacy, asks whether it is decidable, given `S₁, …, S_n` and `k`, whether the views `q_{S₁}, …, q_{S_n}` determine `q_k`. The Lean root asserts that a computable decision procedure exists.
[Wiki problem](https://wiki.lefttosolve.com/problem/path-query-determinacy-union-views) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/path-query-determinacy-union-views.lean#L46-L49)

## Reduction and accepted work

There is no reduction file and no proof file. The root `OMA.S_path_query_determinacy_union_views.main` [#3425846] is open. The statement file defines `Walk`, `query` and `Determines` [#3425843–#3425845]. `Determines` quantifies over pairs of graphs on `Fin m`, for every `m`, on which all views agree.

## Remaining Lean goal

The open leaf is `path-query-determinacy-union-views`, declaration [#3425846]: `∃ d, Computable d ∧ ∀ Ss k, (lengths ≥ 1) → (d (Ss, k) = true ↔ Determines Ss k)`.

## Proof lead

Recalled here without a check: for views that are single path queries, each `S_i` a singleton, determinacy of `q_k` is decidable, through a characterization by the lengths, and the union case is the stated open problem. A natural conjecture is that determinacy holds exactly when `k` lies in a suitable closure of the view lengths under the operations that view answers can express. Proving a criterion of this kind, plus a bound on the size of counterexample graphs, would give decidability. Concrete steps:
1. Formalize the singleton case in this framework.
2. Test small union cases by brute force on graphs with at most 6 vertices, for example whether `q_{\{1,2\}}` and `q_{\{2\}}` determine `q_1`, to guess the criterion.

This draft did no computation.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (nearest `/api/info` snapshot, built 2026-12-25T03:32:06.908Z). Evidence: `/api/brief/path-query-determinacy-union-views`, `/api/problem/path-query-determinacy-union-views` (files: `statements/path-query-determinacy-union-views.lean`; 4 declarations; progress open 1, solved 0, closed false), `/api/frontier/path-query-determinacy-union-views` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3425846`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/path-query-determinacy-union-views` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
