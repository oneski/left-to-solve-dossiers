# Polyhedra with more than seven mutually adjacent faces

**Left to Solve ID** `wp-more-than-seven-faces`

## Summary

The source asks: is there a non-convex polyhedron without self-intersections with more than seven faces, each of which shares exactly one edge with each other? The tetrahedron (four faces) and the Szilassi polyhedron (seven hexagonal faces, topologically a torus) are the only known examples in which each pair of distinct faces meets in exactly one edge. The source's Euler characteristic count gives genus `(f - 4)(f - 3) / 12` for `f` such faces (with three faces at each vertex), so the next case of that kind has twelve faces on a surface of genus six. Reading used here: * Space is `EuclideanSpace ℝ (Fin 3)`. A polyhedron is given by its faces `D 0, …, D (f - 1)`.

Root statement:

```lean
∃ f : ℕ, 7 < f ∧ ∃ D : Fin f → Set E3, IsMutuallyAdjacentPolyhedron D
```

The root declaration is status `open` and is not treated as proved. [#1222420]
[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/statements/wp-more-than-seven-faces.lean#L70-L71) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-more-than-seven-faces)
Frontier: openNeeded=1, ready=0, reduced=False, settled=False, progress={'open': 1, 'solved': 0, 'closed': False}.

## Reduction tree

The frontier response lists no intermediate `via` nodes. The open leaves below are the recorded route.

## Open hypotheses

Open leaves on the cheapest frontier path (1). `ready` is the wiki reuse flag, not a checked proof.

- `wp-more-than-seven-faces` · `OMA.S_wp_more_than_seven_faces.main` · [#1222420] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/statements/wp-more-than-seven-faces.lean#L70-L71)
  File `statements/wp-more-than-seven-faces.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∃ f : ℕ, 7 < f ∧ ∃ D : Fin f → Set E3, IsMutuallyAdjacentPolyhedron D
```

## Useful lemmas

The fetched declaration pages contain no proved lemma outside the statement file.

## Attempts and obstacles

Indexed failure reports for `wp-more-than-seven-faces` (1 fetched):

- kind `known_barrier`. Strategy: Embedded polyhedron >7 faces each pair sharing exactly one whole edge Breaks at: No realization known for 12-face genus-6 case; near-miss examples violate exact intersection

`wp-more-than-seven-faces` has ready=false. No reuse proof was compared.

Next step, conditional on the indexed frontier and not Lean-checked here: prove `wp-more-than-seven-faces` exactly as stated, including the quantifiers and bounds in the displayed signatures. The reduction theorems on the route then discharge their targets from those hypotheses. The root statement stays open until every leaf on a closing route is proved.

Verification: 2026-12-09. Wiki index commit `6b0658b70e2ecb29d81e8b29ceff156f30b508ba`; upstream commit from `/api/info` is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Cached upstream proof-tree sha `0aeb40eb020c95aa9f98486094e2c11fe18b1011` was used only as a prefilter; the live problem file list is the root-proof check. Root proof path `proofs/wp-more-than-seven-faces.lean` is not in the indexed file list. Leaf proof paths checked: proofs/wp-more-than-seven-faces.lean; present: none. The dossier endpoint returned no public dossier. Pending submissions and desk availability were not checked. No local Lean run and no `oma.sh check` were performed.
