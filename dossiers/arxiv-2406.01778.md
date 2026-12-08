# arxiv-2406.01778

**Left to Solve ID** `arxiv-2406.01778`

## Summary

The pinned statement describes the problem as follows; source-reported computations below were not independently reproduced.

arxiv-2406.01778. The exact quantified target is recorded below.

[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2406.01778) · [Pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2406.01778.lean).

## Reduction tree

The current index contains only `statements/arxiv-2406.01778.lean`: the root `arxiv-2406.01778` is itself the sole open leaf. There is no indexed reduction or accepted proof on this route. The open declaration [#1070920] is an obligation, not an established lemma.

## Open hypotheses

Exact open node: `arxiv-2406.01778`. Declaration `OMA.S_arxiv_2406_01778.main` [#1070920] ([source](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2406.01778.lean#L37-L42)).

```lean
(∀ Ω : Set Plane, IsConvexDomain Ω → Real.pi ^ 2 / 24 < polyaFunctional Ω ∧ polyaFunctional Ω < Real.pi ^ 2 / 12) ∧ (∀ ε : ℝ, 0 < ε → ∃ A B : Set Plane, IsConvexDomain A ∧ IsConvexDomain B ∧ polyaFunctional A < Real.pi ^ 2 / 24 + ε ∧ Real.pi ^ 2 / 12 - ε < polyaFunctional B)
```

This is the complete root target; all its conjuncts and quantifiers remain required.

## Useful lemmas

The local definitions fix the meaning of the target; they are not proved results:

- `OMA.S_arxiv_2406_01778.Plane` [#1070912] ([source](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2406.01778.lean#L12-L12)): definition with signature ``.

- `OMA.S_arxiv_2406_01778.IsConvexDomain` [#1070913] ([source](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2406.01778.lean#L14-L15)): definition with signature `(Ω : Set Plane) : Prop`.

- `OMA.S_arxiv_2406_01778.squaredMass` [#1070914] ([source](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2406.01778.lean#L17-L18)): definition with signature `(Ω : Set Plane) (u : Plane → ℝ) : ℝ`.

- `OMA.S_arxiv_2406_01778.energy` [#1070915] ([source](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2406.01778.lean#L20-L21)): definition with signature `(Ω : Set Plane) (u : Plane → ℝ) : ℝ`.

- `OMA.S_arxiv_2406_01778.DirichletTest` [#1070916] ([source](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2406.01778.lean#L23-L24)): definition with signature `(Ω : Set Plane) (u : Plane → ℝ) : Prop`.

- `OMA.S_arxiv_2406_01778.firstEigenvalue` [#1070917] ([source](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2406.01778.lean#L26-L27)): definition with signature `(Ω : Set Plane) : ℝ`.

- `OMA.S_arxiv_2406_01778.torsionalRigidity` [#1070918] ([source](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2406.01778.lean#L29-L31)): definition with signature `(Ω : Set Plane) : ℝ`.

- `OMA.S_arxiv_2406_01778.polyaFunctional` [#1070919] ([source](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2406.01778.lean#L33-L34)): definition with signature `(Ω : Set Plane) : ℝ`.

No proved local helper is indexed. No external reuse proof has been audited against this target.

**Concrete proof lead — unverified.** Separate the two strict universal bounds from sharpness. Seek domain estimates for the exact torsion/eigenvalue functional, then explicit degenerating convex domains approaching each endpoint; non-strict estimates alone do not prove the root.

## Attempts and obstacles

The failure endpoint returned an empty report list for this exact problem. This is evidence of no indexed reports, not evidence that no one has tried the problem. No Lean proof attempt or computational range was checked for this dossier.

The proof lead above remains conditional until its central construction or estimate is proved and checked against the complete declaration.

### Verification

Checked 2026-12-08 for `arxiv-2406.01778`. Wiki index commit `00f0eea3091f06a08d1e755cf318cd79a1cdbd85`; upstream source snapshot `00f0eea3091f06a08d1e755cf318cd79a1cdbd85`. The local complete statement was Git-blob-hash matched to the pinned statements tree. [Root statement](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2406.01778.lean); exact root/leaf proof path [`proofs/arxiv-2406.01778.lean`](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/proofs/arxiv-2406.01778.lean) is absent from the complete upstream proofs tree, and no reduction descendant path for this root occurs in the complete reduction tree. The current problem response has one file and one open theorem, with `closed=false`; its full declaration list was checked for the cited IDs.

The [dossier endpoint](https://wiki.lefttosolve.com/api/dossier/arxiv-2406.01778) reported no existing dossier. [Failure reports](https://wiki.lefttosolve.com/api/failures?target=arxiv-2406.01778) were read. No desk availability, pending-submission queue, or Lean compilation was checked.

At the separate pinned upstream snapshot `b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6`, the exact root and leaf path `proofs/arxiv-2406.01778.lean` was absent, and the reduction tree contained no route for this root.
