# arxiv-2608.11726

**Left to Solve ID** `arxiv-2608.11726`

## Summary

Arc-Kakeya subsets of the stated compact connected semisimple matrix groups should have lower Minkowski dimension at least (d+r)/2. This describes the formal target, not an accepted proof. See the [wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2608.11726) and [pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-2608.11726.lean#L48-L57).

## Reduction tree

The current problem index contains only `statements/arxiv-2608.11726.lean`, with one public open theorem and no indexed reduction or accepted proof. The route is therefore the root `arxiv-2608.11726` itself [#1072777]; there are no distinct reduced leaves or accepted intermediate claims on this indexed route.

## Open hypotheses

The sole open node is `arxiv-2608.11726`, declaration `OMA.S_arxiv_2608_11726.main` [#1072777]. Its exact signature is:

```lean
∀ (n : ℕ) (H : Subgroup (Matrix.unitaryGroup (Fin n) ℝ)) (d r : ℕ) (A : Set (Mat n)) (ρ : ℝ), let G
```

This is an obligation to prove, not a usable lemma. The [declaration record](https://wiki.lefttosolve.com/api/decl/1072777) and pinned source specify its namespace and surrounding definitions.

## Useful lemmas

- `OMA.S_arxiv_2608_11726.matrices` [#1072771]: A compact Lie group can be represented faithfully by real orthogonal matrices.
- `OMA.S_arxiv_2608_11726.lieAlgebra` [#1072772]: The Lie algebra of a closed matrix group, defined by one-parameter subgroups.
- `OMA.S_arxiv_2608_11726.hasDimension` [#1072773]: The dimension is the largest size of an independent family in the Lie algebra.
- `OMA.S_arxiv_2608_11726.hasRank` [#1072774]: For a compact Lie algebra, the rank is the largest size of an independent
commuting family.
- `OMA.S_arxiv_2608_11726.isArcKakeya` [#1072775]: definition with signature `{n : ℕ} (G A : Set (Mat n)) (ρ : ℝ) : Prop`.
- `OMA.S_arxiv_2608_11726.lowerMinkowskiAtLeast` [#1072776]: Covering-number characterization of a lower Minkowski dimension bound.
Ambient Frobenius distance and the induced Riemannian distance on the compact
matrix group give the same Minkowski dimension.

These are definitions, not proved auxiliary lemmas. Names are local to the namespace shown; no cross-problem `OMA.solution` match has been established.

**Unverified proof lead.** Develop a covering-number lower bound from transverse one-parameter subgroup arcs using independent commuting directions of rank r. The bridge must translate the estimate into the logarithmic definition lowerMinkowskiAtLeast and control finite covering numbers as delta tends to zero; the rank and dimension predicates are not yet analytic estimates.

## Attempts and obstacles

The read-only failure lookup returned no reported attempts for this problem. This is an empty report list, not evidence that the problem has never been attempted.

The proof lead above has not been implemented or compiled in Lean. No new numerical range was tested, no certificate was checked, and no the official Lean proof checker result is claimed. The missing bridge named in that lead is the obstacle to closing the exact root.

### Verification

Checked 2026-12-08 against wiki index commit `b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb` (index build `2026-12-08T21:02:27.338Z`). Read-only problem, dossier and failure responses were inspected; the dossier endpoint reports no existing dossier. The declaration list is complete and the root remains indexed open.

Pinned upstream `main` revision: `8cd13c46b8e7a359dd0fcc51d7afb2a378f0f8b3`. The local bytes of `statements/arxiv-2608.11726.lean` have Git blob SHA `14a9cae470a51646908133ae84421089a2dc5607`, matching the entry in the nontruncated statement tree at that revision. The complete pinned proof tree was checked for `proofs/arxiv-2608.11726.lean` and descendant `proofs/arxiv-2608.11726.*` paths; none is present. The pinned reduction tree likewise has no root or descendant reduction path for this ID. This checks the indexed route and pinned repository state, not pending submissions or desk availability; neither was queried. No claim or submission was made.
