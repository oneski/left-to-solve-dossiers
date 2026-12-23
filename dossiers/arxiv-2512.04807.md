## Summary

Effective resistance is unchanged within either graph after gluing at one vertex. Between opposite sides it is the sum of the two resistances to the cut vertex. [#3106285]

## Reduction tree

The accepted proof targets `OMA.S_arxiv_2512_04807.main` directly through `OMA.solution` [#3104270]. The root has type [#3106285]

```lean
∀ {α : Type*} [DecidableEq α] (V₁ V₂ : Finset α) (z : α) (w₁ w₂ : α → α → ℝ), V₁ ∩ V₂ = {z} → IsConductance V₁ w₁ → IsConnected V₁ w₁ → IsConductance V₂ w₂ → IsConnected V₂ w₂ → ∀ x ∈ V₁ ∪ V₂, ∀ y ∈ V₁ ∪ V₂, effRes (V₁ ∪ V₂) (glueConductance V₁ V₂ w₁ w₂) x y = if x ∈ V₁ ∧ y ∈ V₁ then effRes V₁ w₁ x y else if x ∈ V₂ ∧ y ∈ V₂ then effRes V₂ w₂ x y else if x ∈ V₁ ∧ y ∈ V₂ then effRes V₁ w₁ x z + effRes V₂ w₂ z y else effRes V₁ w₁ y z + effRes V₂ w₂ z x
```

## Open hypotheses

The frontier for `arxiv-2512.04807` is closed. There are no remaining hypotheses [#3106285] [#3104270].

## Useful lemmas

Identify the common vertex from the singleton intersection. Apply cross when each endpoint lies strictly on its own side and use effRes_symm for the reverse orientation. [#3104270]

## Attempts and obstacles

The public failure list was empty at review. An endpoint at the cut vertex already belongs to both pieces. The same-side cases handle it before cross is used. [#3106285] [#3104270]
