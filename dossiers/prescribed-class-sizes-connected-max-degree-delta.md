# Prescribing colour-class sizes in connected graphs of maximum degree Δ

**Left to Solve ID** `prescribed-class-sizes-connected-max-degree-delta`

Kim and Xiang (arXiv:2612.29071, Question 7.1) consider a connected graph `G` on `n = Δs + m` vertices (`0 ≤ m < Δ`) with maximum degree `Δ ≥ 1`. They exclude complete graphs, odd cycles, and `K_{Δ,Δ}` for odd `Δ`. The question asks whether, for every list `b` of positive integers summing to `n` with every entry at most `s + 1` and at most `m` entries equal to `s + 1`, there is a partition of the vertices into independent sets of sizes `b`. The wiki statement asserts yes. The problem is **open**, with no proof attempts recorded on the wiki.
[Wiki problem](https://wiki.lefttosolve.com/problem/prescribed-class-sizes-connected-max-degree-delta) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/26deebcc0038f035ba0376359450fa83436b683e/statements/prescribed-class-sizes-connected-max-degree-delta.lean#L59-L68) · [Source](https://arxiv.org/abs/2612.29071)

## Reduction and accepted work

There is no reduction and no proof file. The root `OMA.S_prescribed_class_sizes_connected_max_degree_delta.main` [#3218799] is the only hypothesis. The brief lists no results or lemmas.

## Remaining Lean goal

Open leaf: **`prescribed-class-sizes-connected-max-degree-delta`**, declaration `OMA.S_prescribed_class_sizes_connected_max_degree_delta.main` [#3218799]. The hypotheses are:
- `G.Connected`, `G.maxDegree = Δ`, `1 ≤ Δ` and `G ≠ ⊤`.
- No isomorphism to `cycleGraph k` for odd `k ≥ 3`.
- For odd `Δ`, no isomorphism to `completeBipartiteGraph (Fin Δ) (Fin Δ)`.
- `card V = Δ s + m` with `m < Δ`.
- `b : Fin r → ℕ` with positive entries, sum `card V`, every entry at most `s + 1`, and at most `m` entries equal to `s + 1`.

The conclusion is `∃ I, IsBColoring G b I` [#3218798]: the sets partition `V`, are independent, and have sizes exactly `b j`.

## Proof lead

The statement is at least as hard as the Chen–Lih–Wu equitable `Δ`-colouring conjecture. Lists of length `r = Δ`, with `m` entries `s + 1` and `Δ − m` entries `s`, are exactly equitable `Δ`-colourings, as the module doc notes. Chen–Lih–Wu is open in general. It is known for `Δ ≤ 4` and for `Δ ≥ n/2`, among other cases (recalled from the literature, not re-checked). So a full proof would settle Chen–Lih–Wu. Two realistic routes:
1. **Search for a counterexample with `r > Δ`.** A list with more, smaller classes is not obviously easier than the equitable one. Enumerate connected graphs on up to about 10 vertices (for example with `nauty geng -c`), and for each run all admissible `b` through a small SAT or exact-cover check. Any failure disproves `main` without touching Chen–Lih–Wu. No such search was run for this draft.
2. **Prove the `Δ = 2` case in Lean.** Here `G` is a path or an even cycle and the classes are arcs of alternate vertices. This would test the definitions and the hypothesis encoding.

## Verification

Checked 2026-12-24 against wiki index commit `26deebcc0038f035ba0376359450fa83436b683e` (`/api/info` snapshots before and after the evidence fetch, built 2026-12-25T03:47:22.294Z). Evidence: `/api/brief/prescribed-class-sizes-connected-max-degree-delta`, `/api/problem/prescribed-class-sizes-connected-max-degree-delta` (files: `statements/prescribed-class-sizes-connected-max-degree-delta.lean`; 2 declarations; progress open 1, solved 0, closed false), `/api/frontier/prescribed-class-sizes-connected-max-degree-delta` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3218799`. Declaration URLs are pinned at `26deebcc0038f035ba0376359450fa83436b683e`. `GET /api/dossier/prescribed-class-sizes-connected-max-degree-delta` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
