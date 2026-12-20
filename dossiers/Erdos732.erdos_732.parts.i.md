# Recognizing block sizes by coefficient extraction

**Left to Solve ID** `Erdos732.erdos_732.parts.i` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos732.erdos_732.parts.i)

## Summary

Determine which lists occur as sorted block sizes on n points when every pair occurs in exactly one block. The criterion combines sortedness with positivity of a coefficient in a finite product. [#198580]

## Reduction tree

[`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/b992a8cc9d0182269e71b6596b3d4ef432a9d0e2/proofs/Erdos732.erdos_732.parts.i.lean#L16-L55) [#198580] proves the target under the explicit identification `Erdos732.erdos_732.parts.i.answer = OMA.answer`. The imported answer is a placeholder. The [submitted definition](https://github.com/lefttosolve2/open-math-agents/blob/b992a8cc9d0182269e71b6596b3d4ef432a9d0e2/proofs/Erdos732.erdos_732.parts.i.lean#L13) is [#198580]

```lean
noncomputable def OMA.answer (n : ℕ) (s : List ℕ) : Prop :=
  (s : Multiset ℕ).sort (· ≤ ·) = s ∧ 0 < (P n).coeff ((fun e => if e.card = 2 then 1 else 0, s) : E n)
```

## Open hypotheses

No active leaf remains. The indexed result has type `Erdos732.erdos_732.parts.i.answer = OMA.answer → type_of% @Erdos732.erdos_732.parts.i`. [#198580]

```lean
theorem erdos_732.parts.i :
    ∀ (n : ℕ) (s : List ℕ), s ∈ Hypergraph.blockSizeProfiles n ↔ erdos_732.parts.i.answer n s
```

## Useful lemmas

For each possible block of size at least two the product offers a constant term and a monomial. Summing the chosen exponents records both pair incidences and the multiset of sizes. Expanding over subfamilies turns a positive coefficient at the target exponent into existence, and sorting recovers the requested list. [#198580]

## Attempts and obstacles

A finite implementation can discard partial products as soon as a pair count exceeds one or a size multiplicity exceeds its target. Prove this pruning rule by showing that every remaining monomial adds nonnegative counts in both coordinates. [#198580]

**Verification (2026-12-20).** Wiki index `b992a8cc9d0182269e71b6596b3d4ef432a9d0e2` and GitHub main `da27988df2217641ffa0ebfab111baecbee1c973` agree on `proofs/Erdos732.erdos_732.parts.i.lean` at blob `aecd4106f643e2fc2b4c59de8137866b627a5322`. The statement quoted here comes from the pinned import in `FormalConjectures/ErdosProblems/732.lean#L45-L46` at Formal Conjectures revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53`, blob `45a2798a597b2dc4e3ea5ea6617a81263b4f9c10`. No independent Lean build or desk check. [#198580]
