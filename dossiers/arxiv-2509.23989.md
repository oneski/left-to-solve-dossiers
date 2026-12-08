# arxiv-2509.23989

**Left to Solve ID** `arxiv-2509.23989`

## Summary

The target is a three-dimensional Schiffer-type rigidity statement: a bounded Lipschitz domain with the specified overdetermined eigenfunction must be a ball.

[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2509.23989) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/8cd13c46b8e7a359dd0fcc51d7afb2a378f0f8b3/statements/arxiv-2509.23989.lean) · [Indexed source](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-2509.23989.lean#L52-L56) · [Declaration](https://wiki.lefttosolve.com/api/decl/1070920).

## Reduction tree

The current wiki record has one statement file and one public open theorem, with no indexed reduction or accepted proof. The route is the root `arxiv-2509.23989` itself: proving [#1070920] would close this statement. There are no accepted intermediate hypotheses to treat as established facts.

## Open hypotheses

The exact open node is `arxiv-2509.23989`, declaration `OMA.S_arxiv_2509_23989.main` [#1070920]. Its complete indexed signature is:

```lean
∀ Ω : Set Point, BoundedLipschitzDomain Ω → HasSchifferEigenfunction Ω → ∃ (a : Point) (r : ℝ), 0 < r ∧ Ω = {x | (∑ i : Fin 3, (x i - a i) ^ 2) < r ^ 2}
```

The identifiers are scoped to this statement's namespace; any candidate reuse proof must match these definitions and the full quantifiers. The theorem is open, not a reusable lemma.

## Useful lemmas

- `OMA.S_arxiv_2509_23989.Point` [#1070912] is a definition: .
- `OMA.S_arxiv_2509_23989.BoundedLipschitzDomain` [#1070914] is a definition: A local orthogonal graph chart at every boundary point.
- `OMA.S_arxiv_2509_23989.HasSchifferEigenfunction` [#1070919] is a definition: (Ω : Set Point) : Prop.
- `OMA.S_arxiv_2509_23989.Gradient` [#1070913] is a definition: .
- `OMA.S_arxiv_2509_23989.SmoothTest` [#1070915] is a definition: (Ω : Set Point) (φ : Point → ℝ) : Prop.
- `OMA.S_arxiv_2509_23989.coordinateDerivative` [#1070916] is a definition: (i : Fin 3) (φ : Point → ℝ) (x : Point) : ℝ.
- `OMA.S_arxiv_2509_23989.HasWeakGradient` [#1070917] is a definition: The weak H¹ gradient with respect to Lebesgue measure.

The record contains 8 definitions in total; inspect the linked statement for the remaining local definitions.

First extract the exact boundary and nontriviality conditions from HasSchifferEigenfunction and prove their weak-to-strong regularity bridge. A moving-planes argument needs a usable sign or comparison principle; eigenfunction sign changes prevent importing a positive-solution symmetry argument without proof. This is an unverified proof lead; no Lean proof or computation was checked for this dossier.

## Attempts and obstacles

The read-only failure lookup returned no recorded attempts for this root. This is absence of reports, not evidence that the problem is easy or that a proposed method succeeds.

### Verification

Checked on 2026-12-08 against wiki index commit `b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb`. The problem, existing-dossier, and failures endpoints were read serially through the shared limiter. The exact open root was identified with the statement-only checks in `direct.py`; the full local statement bytes were matched by Git blob SHA-1 against the pinned upstream statement tree, and the complete indexed signature was compared with that source after whitespace normalization. The complete upstream proof tree at `8cd13c46b8e7a359dd0fcc51d7afb2a378f0f8b3` was checked for `proofs/arxiv-2509.23989.lean` and descendants `proofs/arxiv-2509.23989.*.lean`; none was present. The root source path is `statements/arxiv-2509.23989.lean`. No claim, desk availability, pending queue, or pull-request status was checked. No compilation or the official Lean proof checker was run; no reuse proof is asserted to match.
