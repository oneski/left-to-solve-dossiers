# Shallow realizations of fullerene patch boundaries

**Left to Solve ID** `fullerene-patch-boundary-shallow-solution`

A boundary word `s` encodes the rim of a fullerene patch: a planar piece made of pentagons and hexagons, with degree constraints. The statement says that if `s` is realized by some patch (`Realizes s r i d f`), then it is realized by a shallow one, of depth at most `max(|s| − 3, 10)`. The pinned files carry no module documentation, so the source of the question is not recorded here.
[Wiki problem](https://wiki.lefttosolve.com/problem/fullerene-patch-boundary-shallow-solution) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/fullerene-patch-boundary-shallow-solution.lean) · [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/proofs/fullerene-patch-boundary-shallow-solution.lean#L4397-L4401)

## Reduction and accepted work

There is no reduction file. The root `OMA.S_fullerene_patch_boundary_shallow_solution.main` [#3314677] is solved by `OMA.solution` [#3319889]. The proof file is large: the wiki reports 414 skipped declarations. The statement file has 17 definitions:
- `Word`, `Rim`, `Edge` and `Faces`;
- the rim data `names`, `code` and `ports`;
- the edge builders `along`, `circuit` and `sides`;
- `Exposed` and `MapOK`;
- the patch graph `graph` with `NoCut`, a no-cut-vertex condition;
- `Realizes` and `Shallow`.

## Remaining Lean goal

There is no open leaf. The frontier reports `openNeeded 0` and `settled true`. The solved statement is `∀ s : Word, (∃ r i d f, Realizes s r i d f) → ∃ r i d f, Realizes s r i d f ∧ Shallow r i d (max (s.length − 3) 10)`.

## Proof lead

The root is closed. The bound gives a decision procedure for whether a boundary word bounds a patch, since only patches of bounded depth need to be searched, and that procedure could be made executable in Lean. Before reusing the result, check that `Realizes` imposes the intended face-size and vertex-degree conditions (pentagons and hexagons, degree 3 inside), because the definitions are encoded combinatorially. This draft did not check that.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (nearest `/api/info` snapshot, built 2026-12-25T02:44:12.340Z). Evidence: `/api/brief/fullerene-patch-boundary-shallow-solution`, `/api/problem/fullerene-patch-boundary-shallow-solution` (files: `statements/fullerene-patch-boundary-shallow-solution.lean`, `proofs/fullerene-patch-boundary-shallow-solution.lean`; 19 declarations; progress open 0, solved 1, closed true), `/api/frontier/fullerene-patch-boundary-shallow-solution` (openNeeded 0, settled true, disproved false), and declaration records `/api/decl/3314677`, `/api/decl/3319889`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/fullerene-patch-boundary-shallow-solution` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
