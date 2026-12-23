## Summary

Eleven compact convex polygons satisfy the three-of-four condition but cannot all be pierced by three points. [#2796176]

## Reduction tree

The accepted proof refutes `OMA.S_community_hadwigerdebrunner_s_three_of_four_piercing_problem.main` directly through `OMA.disproof` [#3048007]. The refuted statement has type [#2796176]

```lean
∀ (n : ℕ), 4 ≤ n → ∀ (F : Fin n → Set (ℝ × ℝ)), (∀ i, (F i).Nonempty) → (∀ i, IsCompact (F i)) → (∀ i, Convex ℝ (F i)) → ThreeOfFour F → PiercedBy F 3
```

## Open hypotheses

The frontier for `community-hadwigerdebrunner-s-three-of-four-piercing-problem` is closed. There are no remaining hypotheses [#2796176] [#3048007].

## Useful lemmas

Apply the proposed universal claim at n equal to eleven with polygon. The lemmas nonempty, compact and property supply the hypotheses together with convexity of convex hulls. The result contradicts impossible. [#3048007]

## Attempts and obstacles

The public failure list was empty at review. The local intersection condition is verified for the same family used in the global piercing obstruction. [#2796176] [#3048007]
