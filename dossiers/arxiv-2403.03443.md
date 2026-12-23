## Summary

The inner alternating sum counts the specified tableaux, and the hook restriction coefficient has two filtered counting formulas. [#2702798]

## Reduction tree

The accepted proof targets `OMA.S_arxiv_2403_03443.main` directly through `OMA.solution` [#2838316]. The root has type [#2702798]

```lean
(∀ (d : ℕ) (μ : Fin d → ℕ), IsPartition μ → ∀ (r w : ℕ), innerAltSum μ r w = ((sptFinset μ r w).card : ℤ)) ∧ (∀ (d : ℕ) (hd : 0 < d) (μ : Fin d → ℕ), IsPosPartition μ → ∀ (k ℓ : ℕ), hookRestrictionCoeff μ k ℓ = (((sptFinset μ ℓ (k + 1)).filter (IsOuterFixed hd)).card : ℤ) ∧ hookRestrictionCoeff μ k ℓ = (((sptFinset μ (ℓ + 1) k).filter (IsRedWitness hd)).card : ℤ))
```

## Open hypotheses

The frontier for `arxiv-2403.03443` is closed. There are no remaining hypotheses [#2702798] [#2838316].

## Useful lemmas

Apply innerAltSum_eq_spt_card and hookRestrictionCoeff_eq_outerFixed. The identity outerFixed_card_eq_redWitness_card converts the latter count into the red witness formula. [#2838316]

## Attempts and obstacles

The public failure list was empty at review. The two filters use different parameters. One increases k by one while the other increases ℓ by one. [#2702798] [#2838316]
