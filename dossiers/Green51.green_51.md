# Guaranteed coset dimension in a binary sumset

**Left to Solve ID** `Green51.green_51` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Green51.green_51)

## Summary

Among subsets A of the n-dimensional binary vector space with density at least α, determine the minimum over A of the largest coset dimension in A + A. [#2086271]

## Reduction tree

[`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/b992a8cc9d0182269e71b6596b3d4ef432a9d0e2/proofs/Green51.green_51.lean#L249-L252) [#2086271] proves the target under the explicit identification `Green51.green_51.answer = OMA.answer`. The imported answer is a placeholder. The [submitted definition](https://github.com/lefttosolve2/open-math-agents/blob/b992a8cc9d0182269e71b6596b3d4ef432a9d0e2/proofs/Green51.green_51.lean#L200) is [#2086271]

```lean
noncomputable def OMA.answer : ℕ → ℝ → ℕ := fun n α =>
  let N := Fintype.card (OMA.V n)
  let m := ⌈α * (N : ℝ)⌉₊
  if N < m then 0 else ((Finset.range n).filter fun i => OMA.obstructions n (i + 1) m = 0).card
```

## Open hypotheses

No active leaf remains. The indexed result has type `Green51.green_51.answer = OMA.answer → type_of% @Green51.green_51`. [#2086271]

```lean
theorem green_51 : green_51.answer = guaranteedMaxCosetDim
```

## Useful lemmas

The proof rounds the density constraint up to a cardinality m. Every qualifying set contains an m-element subset and inclusion preserves sumsets and the dimension bound. Zero obstruction counts therefore pick out exactly the positive dimensions through the infimum, whose number gives the answer. An impossible cardinality returns zero. [#2086271]

## Attempts and obstacles

For small dimensions enumerate only sets of size m and test their sumsets for affine translates. Keep the distinction between dimension and number of points when comparing output. A coset of dimension j contains 2^j points. [#2086271]

**Verification (2026-12-20).** Wiki index `b992a8cc9d0182269e71b6596b3d4ef432a9d0e2` and GitHub main `4f4c5d96e295feba4422ecedcfa9b42ef09fc59c` agree on `proofs/Green51.green_51.lean` at blob `1d4f02da67d8815ac73d8e060ca4c8d160493a89`. The statement quoted here comes from the pinned import in `FormalConjectures/GreensOpenProblems/51.lean#L56-L56` at Formal Conjectures revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53`, blob `fc022c8a408e758de72fbc6f062aeddd69de8054`. No independent Lean build or desk check. [#2086271]
