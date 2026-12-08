# On power bounded operators with holomorphic eigenvectors, II

**Left to Solve ID** `arxiv-1901.03883`

## Summary

Under polynomial boundedness, a quasiaffinity intertwining with the unilateral shift, and the stated kernel lower bound, construct an invertible continuous linear intertwiner with that shift.

[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-1901.03883) · [Pinned complete Lean source](https://github.com/lefttosolve2/open-math-agents/blob/e60c9d82eabedc3729259f45cccb2a38a0ab94a3/statements/arxiv-1901.03883.lean). Source comments describe context; the formal target below controls the task.

## Reduction tree

The live problem record has one file, `statements/arxiv-1901.03883.lean`, and one open root theorem [#1062333]. There is no indexed reduction branch or accepted proof in this record. The route is therefore the root `arxiv-1901.03883` itself; proving a special case does not close it.

## Open hypotheses

Exact open node: `arxiv-1901.03883`. Declaration `OMA.S_arxiv_1901_03883.main` [#1062333] ([wiki declaration](https://wiki.lefttosolve.com/api/decl/1062333), [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1901.03883.lean#L45-L53)). The complete signature from the hash-matched source is:

```lean
theorem main : ∀ (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    (T : H →L[ℂ] H) (X : H →L[ℂ] lp (fun _ : ℕ => ℂ) 2),
    PolyBounded T →
    Function.Injective X → DenseRange X →
    ShiftIntertwines T X →
    (∃ c : ℝ, 0 < c ∧ ∀ l : ℂ, ‖l‖ < 1 → ∃ x : H, ‖x‖ ≤ 1 ∧
      c / Real.sqrt (1 - ‖l‖ ^ 2) ≤ ‖∑' n : ℕ, X x n * l ^ n‖) →
    ∃ Y : H ≃L[ℂ] lp (fun _ : ℕ => ℂ) 2, ShiftIntertwines T Y
```

All short names in this signature refer to the namespace and definitions in the linked source, not to similarly named sequences in other problems.

## Useful lemmas

- [#1062331] `OMA.S_arxiv_1901_03883.PolyBounded` (definition): T is polynomially bounded.
- [#1062332] `OMA.S_arxiv_1901_03883.ShiftIntertwines` (definition): The map f satisfies f ∘ T = S ∘ f, with S the unilateral shift on coefficients.

These definition citations provide interfaces, not proved hypotheses. No adapted reuse proof was downloaded or compared, and no candidate passed the official Lean proof checker in this dossier task.

Concrete unverified proof lead: Translate the kernel lower bound into an operator estimate and investigate whether polynomial boundedness yields a bounded inverse intertwiner. Keep the injective dense-range map X distinct from the sought isomorphism Y; the contraction case requires an additional bridge.

## Attempts and obstacles

The read-only failures lookup returned zero reported attempts. This is absence of indexed reports, not evidence that the problem has never been tried.

The proposed lead above has not been Lean checked, and no new computation or mathematical proof is claimed. Bounds and comments copied from the statement are source context rather than independently verified experiments.

### Verification

Checked 2026-12-08. Wiki index commit `305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94`. Pinned upstream main revision `e60c9d82eabedc3729259f45cccb2a38a0ab94a3`. Local statement bytes match Git blob `0323a3d6c3b1e321c506f54a224aa604b6dc1fb7` in the complete upstream statements tree. Checked exact root and leaf proof path `proofs/arxiv-1901.03883.lean` (the same path because this is a direct root): absent from the complete pinned proofs tree. No reduction path with this node prefix occurs in the pinned reductions tree. The live dossier endpoint reports no dossier; the local target path was absent before this atomic write. The live record reports open, not solved. Pending submissions and desk availability were not checked; absence from main is not a novelty or availability guarantee.
