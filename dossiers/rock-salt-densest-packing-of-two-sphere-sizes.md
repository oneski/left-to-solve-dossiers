# Is rock salt the densest packing of spheres of radii 1 and √2 − 1?

**Left to Solve ID** `rock-salt-densest-packing-of-two-sphere-sizes`

Consider packings of `ℝ³` by balls of radius `1` or `r = √2 − 1`, mixed in any proportion. Is the density of every such packing at most the rock-salt density `(5/3 − √2)π`? The source is Fernique and Pchelina, arXiv:2505.14110. The Lean statement defines density as a limsup over origin-centred balls.
[Wiki problem](https://wiki.lefttosolve.com/problem/rock-salt-densest-packing-of-two-sphere-sizes) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/c0e3ec23f8e58645c65641185b037a5eb204880c/statements/rock-salt-densest-packing-of-two-sphere-sizes.lean#L41-L43)

## Reduction and accepted work

There is no reduction file and no proof file. The only theorem is the root `OMA.S_rock_salt_densest_packing_of_two_sphere_sizes.main` [#3365549], status open. The other four declarations are definitions, among them `IsPacking` and `density`. In `IsPacking`, every radius is `1` or `r`, and distinct balls have centre distance at least the sum of their radii.

## Remaining Lean goal

The open leaf is `rock-salt-densest-packing-of-two-sphere-sizes`, declaration [#3365549]:

```lean
∀ P : Set (E3 × ℝ), IsPacking P →
  density (⋃ b ∈ P, Metric.closedBall b.1 b.2) ≤ ENNReal.ofReal ((5 / 3 - Real.sqrt 2) * Real.pi)
```

The conclusion is an upper bound for every admissible packing, in `ℝ≥0∞`. No reuse candidate or same-statement match is listed.

## Proof lead

The statement is the full optimality claim, and the source paper leaves it open. It is a three-dimensional analogue of the binary disc-packing results proved with Delaunay-cell localization and computer-checked inequalities. A first useful sub-goal would be a local density bound for decorated Delaunay simplices whose vertices have radii in `{1, r}`, giving the target value `(5/3 − √2)π` in the rock-salt cells. Unverified idea: follow the Fernique–Pchelina emptiness and localization strategy, and certify the local inequalities with interval arithmetic before any Lean bridge. A cheaper Lean step is to prove that the rock-salt arrangement satisfies `IsPacking` and has exactly this density. That would make the bound tight but would not prove the root.

## Verification

Checked 2026-12-24 against wiki index commit `c0e3ec23f8e58645c65641185b037a5eb204880c` (`/api/info`, built 2026-12-25T02:05:55.495Z). Evidence: `/api/brief/rock-salt-densest-packing-of-two-sphere-sizes`, `/api/problem/rock-salt-densest-packing-of-two-sphere-sizes` (files: `statements/rock-salt-densest-packing-of-two-sphere-sizes.lean`; 5 declarations; progress open 1, solved 0, closed false), `/api/frontier/rock-salt-densest-packing-of-two-sphere-sizes` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3365549`. Declaration URLs are pinned at `c0e3ec23f8e58645c65641185b037a5eb204880c`. `GET /api/dossier/rock-salt-densest-packing-of-two-sphere-sizes` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
