# The Hilali inequality at the radius of convergence

**Left to Solve ID** `arxiv-2007.01490`

## Summary

Question 4.3 of Toshihiro Yamaguchi and Shoji Yokura. The homotopical series starts in degree two. The homological polynomial starts with one in degree zero and has no linear term because the space is simply connected. The radius is the supremum of the nonnegative real arguments at which the homotopical series is summable.

The exact formal target is linked in the [pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6/statements/arxiv-2007.01490.lean) and the [wiki problem record](https://wiki.lefttosolve.com/api/problem/arxiv-2007.01490).

## Reduction tree

The current record contains one statement file and one open root theorem, [#1066150]. There is no indexed reduction route or accepted proof in this record. The root `arxiv-2007.01490` is therefore the entire remaining task; there are no separately indexed child hypotheses to discharge.

## Open hypotheses

Open node: `arxiv-2007.01490`. Declaration [#1066150] `OMA.S_arxiv_2007_01490.main` ([pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-2007.01490.lean#L42-L48)). Its complete current signature is:

```lean
∀ (X : Type) [TopologicalSpace X] [SimplyConnectedSpace X] (x : X), IsRationallyHyperbolic x → ∀ r : ℝ, IsLUB {t : ℝ | 0 ≤ t ∧ Summable (homotopyTerm x t)} r → Summable (homotopyTerm x r) → (∑' k, homotopyTerm x r k) ≤ homologyPolynomial X r
```

The theorem is open; the statement's placeholder supplies no usable proof. Definitions and notation belong to `OMA.S_arxiv_2007_01490`; identically named sequences in other namespaces are not interchangeable.

## Useful lemmas

- [#1066145] `OMA.S_arxiv_2007_01490.rationalHomology`: (X : Type) [TopologicalSpace X] (k : ℕ) : ModuleCat ℚ. This is a definition, not an accepted theorem.
- [#1066146] `OMA.S_arxiv_2007_01490.rationalHomotopy`: The rational homotopy group in degree `k + 2`. This is a definition, not an accepted theorem.
- [#1066147] `OMA.S_arxiv_2007_01490.homotopyTerm`: {X : Type} [TopologicalSpace X] (x : X) (t : ℝ) (k : ℕ) : ℝ. This is a definition, not an accepted theorem.
- [#1066148] `OMA.S_arxiv_2007_01490.homologyPolynomial`: (X : Type) [TopologicalSpace X] (t : ℝ) : ℝ. This is a definition, not an accepted theorem.
- [#1066149] `OMA.S_arxiv_2007_01490.IsRationallyHyperbolic`: {X : Type} [TopologicalSpace X] (x : X) : Prop. This is a definition, not an accepted theorem.

Concrete unverified lead: Prove a comparison between the rational homotopy series at its convergence radius and the homology polynomial. Summability at that radius is an explicit assumption; convergence alone supplies no coefficientwise inequality.

No external reuse proof was downloaded or compared in this pass, and no candidate was checked by the official Lean proof checker. The proposed route is not an accepted reduction.

## Attempts and obstacles

The failures endpoint returned an empty `items` list for this target. This is evidence of no recorded wiki failures, not evidence that no one has tried the problem.

The obstacle described in the lead is an analysis of the displayed goal, not a newly executed failed proof attempt. No computation or Lean proof was run for this dossier.

### Verification

Checked 2026-12-08. Wiki index commit: `305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94` (index build `2026-12-08T22:05:03.816Z`). Read the problem, dossier and failures endpoints serially through the shared reader. The dossier endpoint reported no dossier. The complete root declaration and all indexed file/declaration counts were checked.

The local bytes of `statements/arxiv-2007.01490.lean` match Git blob `ad1e842e384ba2a33d9233f90ea4915a9493b5bd` in the complete statement tree pinned by upstream revision `b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6`. The complete upstream proof tree at that revision contains no `proofs/arxiv-2007.01490.lean`; root and leaf are the same node, so this is also the exact leaf proof path checked. No separate reduction or child proof path is indicated by the current record. The [pinned source](https://github.com/lefttosolve2/open-math-agents/blob/b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6/statements/arxiv-2007.01490.lean) supplies the definitions behind the signature.

This is a local research dossier. Pending submissions and desk availability were not checked; no claim or submission was made.

Declaration citations rechecked against wiki index `00f0eea3091f06a08d1e755cf318cd79a1cdbd85` after the index rebuild. Each citation retains the same declaration name, file, kind, signature and status.
