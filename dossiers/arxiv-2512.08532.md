# Bipartitions and reduced Lusztig symbols of defect one

**Left to Solve ID** `arxiv-2512.08532`

In an example following `prop:jclasses`, arXiv:2512.08532 sends a bipartition `(λ, μ)` of `n` to a reduced Lusztig symbol of rank `n` and defect 1. The map pads `λ` or `μ` with zeros so that `ℓ(λ') = ℓ(μ') + 1` and converts the rows into strictly increasing sequences. The statement proves that this map is a bijection for every `n` and checks that both sides have 10 elements at `n = 3`.
[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2512.08532) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/arxiv-2512.08532.lean#L64-L70) · [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/proofs/arxiv-2512.08532.lean#L166-L168)

## Reduction and accepted work

There is no reduction file. The root `OMA.S_arxiv_2512_08532.main` [#3313523] is solved by `OMA.solution` [#3438204], using 25 proved declarations. The first conjunct requires the bijection `f` to agree with the explicit `toSymbolRows`, so it is the paper's map and not an arbitrary equivalence. The `n = 3` conjuncts only assert equivalences with `Fin 10`.

## Remaining Lean goal

There is no open leaf. The frontier reports `openNeeded 0` and `settled true`.

## Proof lead

The combinatorial bijection is closed. The paper uses it to index unipotent characters or `j`-classes in type `B/C`. Connecting the symbols to those representation-theoretic objects is not formalized and would need Lusztig's classification. A cheaper extension is a statement for arbitrary defect `d` (bipartitions versus symbols of defect `d`, odd `d`), which follows the same padding rule with `ℓ(λ') = ℓ(μ') + d`. This is unverified as a target.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (nearest `/api/info` snapshot, built 2026-12-25T02:44:12.340Z). Evidence: `/api/brief/arxiv-2512.08532`, `/api/problem/arxiv-2512.08532` (files: `statements/arxiv-2512.08532.lean`, `proofs/arxiv-2512.08532.lean`; 37 declarations; progress open 0, solved 1, closed true), `/api/frontier/arxiv-2512.08532` (openNeeded 0, settled true, disproved false), and declaration records `/api/decl/3313523`, `/api/decl/3438204`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/arxiv-2512.08532` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
