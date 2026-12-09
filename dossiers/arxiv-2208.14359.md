# arxiv-2208.14359

**Left to Solve ID** `arxiv-2208.14359`

## Summary

For algebraic real numbers of degree greater than two, prove that every convergent rational approximation has error times denominator squared times log denominator tending to infinity.

[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2208.14359) · [Pinned complete Lean source](https://github.com/lefttosolve2/open-math-agents/blob/e60c9d82eabedc3729259f45cccb2a38a0ab94a3/statements/arxiv-2208.14359.lean). Source comments describe context; the formal target below controls the task.

## Reduction tree

The live problem record has one file, `statements/arxiv-2208.14359.lean`, and one open root theorem [#1066387]. There is no indexed reduction branch or accepted proof in this record. The route is therefore the root `arxiv-2208.14359` itself; proving a special case does not close it.

## Open hypotheses

Exact open node: `arxiv-2208.14359`. Declaration `OMA.S_arxiv_2208_14359.main` [#1066387] ([wiki declaration](https://wiki.lefttosolve.com/api/decl/1066387), [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-2208.14359.lean#L11-L18)). The complete signature from the hash-matched source is:

```lean
theorem main :
    ∀ a : ℝ, IsAlgebraic ℚ a → 2 < (minpoly ℚ a).natDegree →
      ∀ (A : ℕ → ℤ) (B : ℕ → ℕ), (∀ n, 0 < B n) →
        Tendsto (approximation A B) atTop (nhds a) →
          Tendsto (fun n : ℕ =>
            |a - approximation A B n| * (B n : ℝ) ^ 2 * Real.log (B n : ℝ))
            atTop atTop
```

All short names in this signature refer to the namespace and definitions in the linked source, not to similarly named sequences in other problems.

## Useful lemmas

- [#1066386] `OMA.S_arxiv_2208_14359.approximation` (definition): (A : ℕ → ℤ) (B : ℕ → ℕ) (n : ℕ) : ℝ

These definition citations provide interfaces, not proved hypotheses. No adapted reuse proof was downloaded or compared, and no candidate passed the official Lean proof checker in this dossier task.

Concrete unverified proof lead: Reformulate the limit as a uniform lower bound for |a-A/B| B² log B outside finitely many rational approximants. Show denominators escape to infinity using irrationality. Ordinary irrationality estimates do not automatically give this logarithmic strengthening.

## Attempts and obstacles

The read-only failures lookup returned zero reported attempts. This is absence of indexed reports, not evidence that the problem has never been tried.

The proposed lead above has not been Lean checked, and no new computation or mathematical proof is claimed. Bounds and comments copied from the statement are source context rather than independently verified experiments.

### Verification

Checked 2026-12-08. Wiki index commit `305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94`. Pinned upstream main revision `e60c9d82eabedc3729259f45cccb2a38a0ab94a3`. Local statement bytes match Git blob `8f1a340da54cba066e7d17f99e67f3edfd31c502` in the complete upstream statements tree. Checked exact root and leaf proof path `proofs/arxiv-2208.14359.lean` (the same path because this is a direct root): absent from the complete pinned proofs tree. No reduction path with this node prefix occurs in the pinned reductions tree. The live dossier endpoint reports no dossier; the local target path was absent before this atomic write. The live record reports open, not solved. Pending submissions and desk availability were not checked; absence from main is not a novelty or availability guarantee.
