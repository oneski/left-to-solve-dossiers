# The leading constant for dissociated subsets of real sets

**Left to Solve ID** `Erdos963.erdos_963.parts.i` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos963.erdos_963.parts.i)

## Summary

How large an additively dissociated subset can one guarantee in every n-element set of reals? The guaranteed size is asymptotic to log base two of n. [#215625]

## Reduction tree

[`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/b992a8cc9d0182269e71b6596b3d4ef432a9d0e2/proofs/Erdos963.erdos_963.parts.i.lean#L454-L458) [#215625] proves the target under the explicit identification `Erdos963.erdos_963.parts.i.answer = OMA.answer`. The imported answer is a placeholder. The [submitted definition](https://github.com/lefttosolve2/open-math-agents/blob/b992a8cc9d0182269e71b6596b3d4ef432a9d0e2/proofs/Erdos963.erdos_963.parts.i.lean#L452) is [#215625]

```lean
noncomputable def OMA.answer : ℕ → ℝ := fun n => Real.logb 2 n
```

## Open hypotheses

No active leaf remains. The indexed result has type `Erdos963.erdos_963.parts.i.answer = OMA.answer → type_of% @Erdos963.erdos_963.parts.i`. [#215625]

```lean
theorem erdos_963.parts.i :
    (fun n : ℕ ↦ (f n : ℝ)) ~[atTop] erdos_963.parts.i.answer
```

## Useful lemmas

The proof bounds the discrepancy from the real logarithm using integer logarithms at n−1. With L equal to log base two of n, the eventual error is bounded by 2 plus log base two of 2L+2. This is negligible compared with L, yielding the equivalence in main. [#215625]

## Attempts and obstacles

For a quantitative corollary divide the explicit error by L only once n exceeds one. To get a prescribed relative tolerance, bound the iterated logarithm by a small multiple of L and absorb the additive constant separately. [#215625]

**Verification (2026-12-20).** Wiki index `b992a8cc9d0182269e71b6596b3d4ef432a9d0e2` and GitHub main `6251f5896ef35e9da371c13ebbee6dbd790ca11d` agree on `proofs/Erdos963.erdos_963.parts.i.lean` at blob `fa1905d8b5c5c96f72a66b153b4c0587b120711b`. The statement quoted here comes from the pinned import in `FormalConjectures/ErdosProblems/963.lean#L81-L82` at Formal Conjectures revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53`, blob `ceb308ffd1c3f21ff554203770fe8fe497907e84`. No independent Lean build or desk check. [#215625]
