# Plane spanners of maximum degree three

**Left to Solve ID** `plane-spanners-maximum-degree-three`

The question comes from the open-problem list of the Narasimhan–Smid spanner book. Is there a constant `C` such that every finite planar point set has a plane straight-line graph on exactly those points, with maximum degree 3, in which every pair `u, v` is joined by a path of length at most `C·|uv|`? Steiner points are not allowed. The Lean root asserts that such a `C` exists.
[Wiki problem](https://wiki.lefttosolve.com/problem/plane-spanners-maximum-degree-three) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/plane-spanners-maximum-degree-three.lean)

## Reduction and accepted work

There is no reduction file and no proof file. The root `OMA.S_plane_spanners_maximum_degree_three.main` [#3296650] is open, with three definitions: the plane `E`, `IsPlane`, and the walk length `len`.

## Remaining Lean goal

The open leaf is `plane-spanners-maximum-degree-three`, declaration [#3296650]:

```lean
∃ C : ℝ, ∀ P : Finset E, ∃ G : SimpleGraph P, IsPlane G ∧
  (∀ v, (G.neighborSet v).ncard ≤ 3) ∧ ∀ u v : P, ∃ w : G.Walk u v, len w ≤ C * dist (u : E) v
```

A single `C` must work for all finite `P`, including collinear and very small sets. No reuse candidate is listed.

## Proof lead

The literature, as recalled here without a check, has bounded-degree plane spanners down to maximum degree 4 (Bonichon et al.; Kanj, Perković and Türkoğlu, with stretch about 20). For points in convex position, degree-3 plane spanners are reported. The general degree-3 case is open. A proof would most likely start from a degree-4 construction built on the `L∞`- or `Θ`-Delaunay triangulation and remove one edge per degree-4 vertex locally with bounded detour. A disproof would need a family of point sets forcing degree 4 for bounded stretch. A cheap formal warm-up is the case `|P| ≤ 4`, or `P` in convex position using the convex-hull cycle plus chords. Both are unverified as stepping stones toward the full leaf.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (nearest `/api/info` snapshot, built 2026-12-25T02:44:12.340Z). Evidence: `/api/brief/plane-spanners-maximum-degree-three`, `/api/problem/plane-spanners-maximum-degree-three` (files: `statements/plane-spanners-maximum-degree-three.lean`; 4 declarations; progress open 1, solved 0, closed false), `/api/frontier/plane-spanners-maximum-degree-three` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3296650`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/plane-spanners-maximum-degree-three` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
