# Alzer inequality for Hilbert space operators

**Left to Solve ID** `arxiv-1806.10806`

## Summary

An Alzer-type inequality compares arithmetic-minus-geometric operator means for positive operators bounded by one half and their complements. This describes the formal target, not an accepted proof. See the [wiki problem](https://wiki.lefttosolve.com/problem/arxiv-1806.10806) and [pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-1806.10806.lean#L56-L64).

## Reduction tree

The current problem index contains only `statements/arxiv-1806.10806.lean`, with one public open theorem and no indexed reduction or accepted proof. The route is therefore the root `arxiv-1806.10806` itself [#1061758]; there are no distinct reduced leaves or accepted intermediate claims on this indexed route.

## Open hypotheses

The sole open node is `arxiv-1806.10806`, declaration `OMA.S_arxiv_1806_10806.main` [#1061758]. Its exact signature is:

```lean
∀ (H : Type u) [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H], ∀ (a b : H →L[ℂ] H) (as : List (H →L[ℂ] H)), (∀ c ∈ a :: b :: as, positiveForm c ∧ c ≤ (1 / 2 : ℝ) • (1 : H →L[ℂ] H)) → ∀ x : H, form (arithmetic (1 - a) ((b :: as).map fun c => 1 - c)) x - geometricForm (1 - a) ((b :: as).map fun c => 1 - c) x ≤ form (arithmetic a (b :: as)) x - geometricForm a (b :: as) x
```

This is an obligation to prove, not a usable lemma. The [declaration record](https://wiki.lefttosolve.com/api/decl/1061758) and pinned source specify its namespace and surrounding definitions.

## Useful lemmas

- `OMA.S_arxiv_1806_10806.step` [#1061752]: Equation (3.7), on positive invertible operators.
- `OMA.S_arxiv_1806_10806.geometric` [#1061753]: Equation (3.12) for the nonempty list `a :: as`.
- `OMA.S_arxiv_1806_10806.arithmetic` [#1061754]: Equation (3.4) for the nonempty list `a :: as`.
- `OMA.S_arxiv_1806_10806.form` [#1061755]: The real quadratic form of a bounded operator.
- `OMA.S_arxiv_1806_10806.positiveForm` [#1061756]: The paper uses strictly positive quadratic forms, which need not have bounded inverses.
- `OMA.S_arxiv_1806_10806.geometricForm` [#1061757]: Quadratic form of the geometric mean under positive diagonal regularization.

These are definitions, not proved auxiliary lemmas. Names are local to the namespace shown; no cross-problem `OMA.solution` match has been established.

**Unverified proof lead.** First prove the inequality for boundedly invertible inputs using the exact ordered recursive geometric mean. Then establish monotonicity and lower boundedness of the regularized quadratic forms to pass to the sInf. A scalar or commuting-operator inequality does not supply the noncommutative step.

## Attempts and obstacles

The read-only failure lookup returned no reported attempts for this problem. This is an empty report list, not evidence that the problem has never been attempted.

The proof lead above has not been implemented or compiled in Lean. No new numerical range was tested, no certificate was checked, and no the official Lean proof checker result is claimed. The missing bridge named in that lead is the obstacle to closing the exact root.

### Verification

Checked 2026-12-08 against wiki index commit `b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb` (index build `2026-12-08T21:02:27.338Z`). Read-only problem, dossier and failure responses were inspected; the dossier endpoint reports no existing dossier. The declaration list is complete and the root remains indexed open.

Pinned upstream `main` revision: `8cd13c46b8e7a359dd0fcc51d7afb2a378f0f8b3`. The local bytes of `statements/arxiv-1806.10806.lean` have Git blob SHA `6cf688a9e31dac018611dc386096895387d36abe`, matching the entry in the nontruncated statement tree at that revision. The complete pinned proof tree was checked for `proofs/arxiv-1806.10806.lean` and descendant `proofs/arxiv-1806.10806.*` paths; none is present. The pinned reduction tree likewise has no root or descendant reduction path for this ID. This checks the indexed route and pinned repository state, not pending submissions or desk availability; neither was queried. No claim or submission was made.
