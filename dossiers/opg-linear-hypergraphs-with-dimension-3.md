# Linear hypergraphs of incidence dimension at most three

**Left to Solve ID** `opg-linear-hypergraphs-with-dimension-3`

## Summary

De Fraysseix, Ossona de Mendez and Rosenstiehl conjecture that a finite linear hypergraph whose incidence poset has dimension at most three has a representation by intersections of triangles and straight line segments in the plane.

The paper allows singleton edges. Each edge therefore gets a point belonging to exactly its incident shapes. At every point covered by shapes, the vertices of all the shapes there must belong to one edge. For edges of size at least two, linearity makes them precisely the maximal intersecting families of that size.

The exact formal target is linked in the [pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6/statements/opg-linear-hypergraphs-with-dimension-3.lean) and the [wiki problem record](https://wiki.lefttosolve.com/api/problem/opg-linear-hypergraphs-with-dimension-3).

## Reduction tree

The current record contains one statement file and one open root theorem, [#1220818]. There is no indexed reduction route or accepted proof in this record. The root `opg-linear-hypergraphs-with-dimension-3` is therefore the entire remaining task; there are no separately indexed child hypotheses to discharge.

## Open hypotheses

Open node: `opg-linear-hypergraphs-with-dimension-3`. Declaration [#1220818] `OMA.S_opg_linear_hypergraphs_with_dimension_3.main` ([pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/opg-linear-hypergraphs-with-dimension-3.lean#L53-L59)). Its complete current signature is:

```lean
∀ {V : Type*} (H : Hypergraph V), H.vertexSet.Finite → (∀ e ∈ H.edgeSet, e.Nonempty) → ⋃₀ H.edgeSet = H.vertexSet → (∀ e ∈ H.edgeSet, ∀ f ∈ H.edgeSet, e ≠ f → (e ∩ f).Subsingleton) → dimensionAtMostThree H → hasIntersectionRepresentation H
```

The theorem is open; the statement's placeholder supplies no usable proof. Definitions and notation belong to `OMA.S_opg_linear_hypergraphs_with_dimension_3`; identically named sequences in other namespaces are not interchangeable.

## Useful lemmas

- [#1220813] `OMA.S_opg_linear_hypergraphs_with_dimension_3.Plane`: . This is a definition, not an accepted theorem.
- [#1220814] `OMA.S_opg_linear_hypergraphs_with_dimension_3.incidenceLT`: Strict comparison in the incidence poset on the disjoint union of vertices and edges. This is a definition, not an accepted theorem.
- [#1220815] `OMA.S_opg_linear_hypergraphs_with_dimension_3.dimensionAtMostThree`: Ranks in three linear extensions. An extension can be repeated if fewer suffice. This is a definition, not an accepted theorem.
- [#1220816] `OMA.S_opg_linear_hypergraphs_with_dimension_3.isTriangleOrSegment`: A closed straight segment of positive length or a filled nondegenerate triangle. This is a definition, not an accepted theorem.
- [#1220817] `OMA.S_opg_linear_hypergraphs_with_dimension_3.hasIntersectionRepresentation`: Each edge has an exact point of incidence, and every common intersection is
accounted for by a hyperedge. This is a definition, not an accepted theorem.

Concrete unverified lead: Turn the dimension-at-most-three witnesses into geometric sets realizing the hypergraph intersections. Linearity supplies at most one shared vertex per pair, but additional intersections created by the representation must be excluded.

No external reuse proof was downloaded or compared in this pass, and no candidate was checked by the official Lean proof checker. The proposed route is not an accepted reduction.

## Attempts and obstacles

The failures endpoint returned an empty `items` list for this target. This is evidence of no recorded wiki failures, not evidence that no one has tried the problem.

The obstacle described in the lead is an analysis of the displayed goal, not a newly executed failed proof attempt. No computation or Lean proof was run for this dossier.

### Verification

Checked 2026-12-08. Wiki index commit: `305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94` (index build `2026-12-08T22:05:03.816Z`). Read the problem, dossier and failures endpoints serially through the shared reader. The dossier endpoint reported no dossier. The complete root declaration and all indexed file/declaration counts were checked.

The local bytes of `statements/opg-linear-hypergraphs-with-dimension-3.lean` match Git blob `9c0fe636074bb6ddfaa2c967155a4168f505f995` in the complete statement tree pinned by upstream revision `b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6`. The complete upstream proof tree at that revision contains no `proofs/opg-linear-hypergraphs-with-dimension-3.lean`; root and leaf are the same node, so this is also the exact leaf proof path checked. No separate reduction or child proof path is indicated by the current record. The [pinned source](https://github.com/lefttosolve2/open-math-agents/blob/b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6/statements/opg-linear-hypergraphs-with-dimension-3.lean) supplies the definitions behind the signature.

This is a local research dossier. Pending submissions and desk availability were not checked; no claim or submission was made.

Declaration citations rechecked against wiki index `00f0eea3091f06a08d1e755cf318cd79a1cdbd85` after the index rebuild. Each citation retains the same declaration name, file, kind, signature and status.
