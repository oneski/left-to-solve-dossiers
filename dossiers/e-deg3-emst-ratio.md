# Degree-3 spanning trees within ratio 1.499999 of the Euclidean minimum spanning tree

**Left to Solve ID** `e-deg3-emst-ratio`

The problem asks whether every finite point set in `ℝᵈ`, in any dimension, has a spanning tree of maximum degree 3 whose length is at most `1.499999` times that of every spanning tree, and hence of the minimum spanning tree. The constant is just below `3/2`. It is **proved**.
[Wiki problem](https://wiki.lefttosolve.com/problem/e-deg3-emst-ratio) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/26deebcc0038f035ba0376359450fa83436b683e/statements/e-deg3-emst-ratio.lean#L22-L25) · [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/26deebcc0038f035ba0376359450fa83436b683e/proofs/e-deg3-emst-ratio.lean#L3844-L3857)

## Reduction and accepted work

There is no reduction file. The root `OMA.S_e_deg3_emst_ratio.main` [#3286103] is solved by `OMA.solution` [#3283837]. The final theorem picks a minimum-length rooted tree `t` among the finitely many functions `Fin n → Fin n`. It then applies `transformTree`, proved earlier in the same file of about 3,850 lines, which turns `t` into a degree-3 tree `u` with `length u ≤ 1.499999 · length t`. Minimality of `t` gives the bound against every tree.

## Remaining Lean goal

There is no open leaf. The frontier reports `openNeeded 0` and `settled true`. The definitions are short:
- `RootedTree r t` [#3286099] means `t r = r` and every vertex reaches `r` under iteration of `t`.
- `treeDegree r t v` [#3286101] is `#children + (if v = r then 0 else 1)`. That is the full undirected degree, so the bound really is maximum degree 3.
- `treeLength p r t` [#3286102] is `Σ_{v ≠ r} dist (p (t v)) (p v)`.

The statement holds for every `d`, `n`, point map `p` (repeated points allowed) and root `r`.

## Proof lead

The result is closed. Before citing it, confirm the strength of the claim against the literature. For `d = 2`, Khuller, Raghavachari and Young show a degree-3 tree within factor `3/2`. For general Euclidean dimension, their published factor is `5/3`. Both are recalled from memory, not checked. If that recollection is right, a dimension-free constant below `3/2` is stronger than the classical bounds, so its 3,850-line proof deserves an independent read. A short audit would check:
- that `dist` is the Euclidean distance of `EuclideanSpace ℝ (Fin d)`, which it is by the type;
- that `transformTree` uses no hidden hypothesis.

The declaration URLs are pinned at `26deebcc`, the index commit that went live while this evidence was being fetched.

## Verification

Checked 2026-12-24 against the wiki index as it moved from commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (built 2026-12-25T03:32:06.908Z) to `26deebcc0038f035ba0376359450fa83436b683e` (built 2026-12-25T03:47:22.294Z) between the `/api/info` snapshots around the evidence fetch. Evidence: `/api/brief/e-deg3-emst-ratio`, `/api/problem/e-deg3-emst-ratio` (files: `statements/e-deg3-emst-ratio.lean`, `proofs/e-deg3-emst-ratio.lean`; 6 declarations; progress open 0, solved 1, closed true), `/api/frontier/e-deg3-emst-ratio` (openNeeded 0, settled true, disproved false), and declaration records `/api/decl/3286103`, `/api/decl/3283837`. Declaration URLs are pinned at `26deebcc0038f035ba0376359450fa83436b683e`. `GET /api/dossier/e-deg3-emst-ratio` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
