# Continuous blooming of a given convex polyhedral net

**Left to Solve ID** `wp-connellys-blooming-conjecture`

Does every net of a convex polyhedron admit a continuous blooming?
Source: https://en.wikipedia.org/wiki/Blooming_(geometry) (Wikipedia, CC BY-SA 4.0).
Geometric conventions: Demaine et al., *Continuous Blooming of Convex Polyhedra*,
https://doi.org/10.1007/s00373-011-1024-3.
Credit: @Dolcruz [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/statements/wp-connellys-blooming-conjecture.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-connellys-blooming-conjecture)

## Reduction and accepted work

The selected conditional route is shown below; its reduction theorems require the remaining inputs, rather than asserting them unconditionally. Accepted-input context: `wp-connellys-blooming-conjecture.R1.H2.R1.H1` supplies A finite triangular cover adapted to the interiors of the original facets. [R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/wp-connellys-blooming-conjecture.R1.lean) → [R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/wp-connellys-blooming-conjecture.R1.H2.R1.lean)

Accepted proof files on this route include [R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/proofs/wp-connellys-blooming-conjecture.R1.H2.R1.H1.lean).

## Remaining Lean goal

- `wp-connellys-blooming-conjecture.R1.H1` · [Lean declaration 1022042](https://wiki.lefttosolve.com/api/decl/1022042). Local geometry of the space of collision-free, plate-rigid placements.

```lean
∀ (vertices : Finset Space), let P := convexHull ℝ (vertices : Set Space) (interior P).Nonempty → ∀ (D : Set Paper) (folded flat : Paper → Space), IsNet P D folded flat → let S : Set C(D, Space) := {f | ∃ pos : Paper → Space, (∀ x : D, pos x = f x) ∧ RigidOnPlates P D folded pos ∧ WithoutOverlap D pos} LocallyPathConnectedSpace S
```
- `wp-connellys-blooming-conjecture.R1.H2.R1.H2` · [Lean declaration 1022040](https://wiki.lefttosolve.com/api/decl/1022040). The prescribed endpoint coordinates are in one component of the finite image.

## Proof lead

Construct a continuous unfolding path and prove both nonintersection and preservation of the required geometric constraints throughout time. Endpoint flatness alone is insufficient for the blooming assertion. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `b5e5328b95fd573da1ae6e0464c7d6c0395b071f`. The wiki reported no existing dossier. Upstream revision `1e99b5a3aec37484f26b0f846707cc3bc7f14151` has no file at `proofs/wp-connellys-blooming-conjecture.lean`, `proofs/wp-connellys-blooming-conjecture.R1.H1.lean`, `proofs/wp-connellys-blooming-conjecture.R1.H2.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. Full Lean source bodies were not downloaded for this dossier; the linked pinned declarations and indexed signatures supply the goal evidence. No Lean compilation, new numerical experiment, pending-submission audit, or desk-availability check was performed. [Frontier](https://wiki.lefttosolve.com/api/frontier/wp-connellys-blooming-conjecture)
