# Density one for distinct zeta zeros

## Summary

`riemannZeta.distinct_prop_one_hundred` has target `theorem distinct_prop_one_hundred : ∃ o : ℝ → ℝ, o =o[atTop] (1 : ℝ → ℝ) ∧     ∀ T > 0, (1 - o T) * N riemannZeta T (2 * T) ≤ Nd riemannZeta T (2 * T)`. [#1133682]

## Reduction tree

- `R2` takes `R2.H1` [#1133680], `R2.H2` [#1133681] and derives the root. Its conditional conclusion is `H1 → H2 → type_of% @riemannZeta.distinct_prop_one_hundred`. [#1133682]

## Open hypotheses

- `riemannZeta.distinct_prop_one_hundred.R2.H2` asks for `∀ j : ℕ, 1 ≤ j → ∃ T₀ : ℝ, ∀ T ≥ T₀, (j - 1) * N riemannZeta T (2 * T) ≤ j * Nd riemannZeta T (2 * T)`. [#1133681]

## Useful lemmas

- The accepted discharge of `R2.H1` establishes `(∀ j : ℕ, 1 ≤ j → ∃ T₀ : ℝ, ∀ T ≥ T₀, (j - 1) * N riemannZeta T (2 * T) ≤ j * Nd riemannZeta T (2 * T)) → ∃ o : ℝ → ℝ, o =o[atTop] (1 : ℝ → ℝ) ∧ ∀ T > 0, (1 - o T) * N riemannZeta T (2 * T) ≤ Nd riemannZeta T (2 * T)`. [#1133680] [#879496]

## Attempts and obstacles

Check the exact N and Nd interval, multiplicities and endpoint conventions before transferring an analytic estimate. A possible route bounds N−Nd by same-ordinate pairs and proves that this contribution is o(N). A fixed positive lower proportion leaves the quantifier over j unresolved. [#1133681]

The failure report refers to work on the alternative R1 route. The selected R2 ratio hypothesis remains open. [Failure history](https://wiki.lefttosolve.com/api/failures?target=riemannZeta.distinct_prop_one_hundred)

Checked on 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `56085b25e5636d1e261abfb5b10a3f6bf842b463`. The root and listed leaves have no exact accepted proof file at that upstream revision.
