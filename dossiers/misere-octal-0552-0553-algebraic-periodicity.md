## Summary

For either game choice, reducing a sorted positive heap list with leading heap at least 22 preserves losing status. [#2821607]

## Reduction tree

The accepted proof targets `OMA.S_misere_octal_0552_0553_algebraic_periodicity.main` directly through `OMA.solution` [#3010969]. The root has type [#2821607]

```lean
∀ (g : Bool) (a : ℕ) (tail : List ℕ), 22 ≤ a → (∀ h ∈ a :: tail, 0 < h) → (a :: tail).Pairwise (fun x y => y ≤ x) → (Losing g (a :: tail) ↔ Losing g (reduce (a :: tail)))
```

## Open hypotheses

The frontier for `misere-octal-0552-0553-algebraic-periodicity` is closed. There are no remaining hypotheses [#2821607] [#3010969].

## Useful lemmas

Use char at total heap size plus one to identify losing with the Boolean test isP on phi. Rewrite both lists with this criterion and apply phi_reduce. [#3010969]

## Attempts and obstacles

The public failure list was empty at review. The lower bound on the first heap enters phi_reduce. The final argument does not use the sorting or positivity premises separately. [#2821607] [#3010969]
