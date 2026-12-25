# Does a Hadamard expander exist?

**Left to Solve ID** `hadamard-expander`

The problem is from arXiv:1808.02179, which the wiki statement cites as its source. It asks whether there is a single bounded-degree sequence of regular graphs `G(n)` whose vertex counts tend to infinity and which is an expander with respect to every Hadamard (complete CAT(0)) space `X`. Being an expander means a Poincaré inequality comparing average squared distance over all pairs with the average over edges, for every labeling of the vertices in `X`. The problem is **open**, with no proof attempts recorded on the wiki.
[Wiki problem](https://wiki.lefttosolve.com/problem/hadamard-expander) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/26deebcc0038f035ba0376359450fa83436b683e/statements/hadamard-expander.lean#L41-L47) · [Source](https://arxiv.org/abs/1808.02179)

## Reduction and accepted work

There is no reduction and no proof file. The root `OMA.S_hadamard_expander.main` [#3298970] is the only hypothesis. The brief lists no results or lemmas.

## Remaining Lean goal

Open leaf: **`hadamard-expander`**, declaration `OMA.S_hadamard_expander.main` [#3298970]:

`∃ N G, Tendsto N atTop atTop ∧ (∀ n, (G n).Connected) ∧ (∃ D, ∀ n, ∃ d ≤ D, ∀ v, |N(v)| = d) ∧ ∀ X [MetricSpace X], IsHadamard X → ∃ γ > 0, ∀ n x, (Σ_u Σ_v d(x_u, x_v)²)/N(n)² ≤ γ/|E(G n)| · edgeSum (G n) x`.

`IsHadamard` [#3298968] is completeness plus the CAT(0) midpoint-type inequality for every `t ∈ [0, 1]`. `edgeSum` [#3298969] sums `d(x_u, x_v)²` over edges. The constant `γ` may depend on `X`. Spaces are restricted to `Type`, which the module doc argues loses nothing.

## Proof lead

A proof needs one graph family and a separate Poincaré constant for each Hadamard space. A disproof needs a graph-dependent sequence of Hadamard spaces in `Type` that defeats each candidate family. The literature context below is recalled and was not re-read for this draft:
- Mendel and Naor (Duke 2015, *Expanders with respect to Hadamard spaces and random graphs*) constructed expanders with respect to some Hadamard spaces, and showed that random regular graphs are expanders with respect to random-graph-based Hadamard spaces.
- Eskenazis, Mendel and Naor (arXiv:1808.02179) showed that Hadamard spaces are not coarsely universal and pose this question.

A concrete formal step is the Euclidean special case: every classical expander family satisfies the inequality for `X = ℝ` with `γ` from the spectral gap. That would check the conventions (`|E|` normalization, ordered pairs) against the spectral definition. Mathlib's `SimpleGraph.lapMatrix` and its eigenvalue lemmas might support this. The `ℝ`-to-Hilbert-space extension is the standard coordinatewise argument.

## Verification

Checked 2026-12-24 against wiki index commit `26deebcc0038f035ba0376359450fa83436b683e` (`/api/info` snapshots before and after the evidence fetch, built 2026-12-25T03:47:22.294Z). Evidence: `/api/brief/hadamard-expander`, `/api/problem/hadamard-expander` (files: `statements/hadamard-expander.lean`; 3 declarations; progress open 1, solved 0, closed false), `/api/frontier/hadamard-expander` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3298970`. Declaration URLs are pinned at `26deebcc0038f035ba0376359450fa83436b683e`. `GET /api/dossier/hadamard-expander` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
