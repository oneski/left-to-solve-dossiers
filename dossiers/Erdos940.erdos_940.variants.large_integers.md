## Summary

Erdős Problem 940 — large integers

**Left to Solve ID** `Erdos940.erdos_940.variants.large_integers`

An integer is r-full if every prime in its factorization has exponent at least r. The large-integer variant asks whether, for every r ≥ 5, sums of at most r r-full numbers miss arbitrarily large integers.

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos940.erdos_940.variants.large_integers) · [Wiki brief](https://wiki.lefttosolve.com/api/brief/Erdos940.erdos_940.variants.large_integers)

Current route · [`Erdos940.erdos_940.variants.large_integers.R1.H3.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos940.erdos_940.variants.large_integers.R1.H3.R1.H2.R1.lean#L11-L12) [#3512092] [`Erdos940.erdos_940.variants.large_integers.R1.H3.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos940.erdos_940.variants.large_integers.R1.H3.R1.H2.R1.lean#L14-L15) [#3512093]

## Reduction tree

The cheapest route is [`R1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos940.erdos_940.variants.large_integers.R1.lean#L490-L496) [#956016] with two open leaves. The cubic density deficit and the quartic case are solved (`H1` [#956013], `H2` [#956014]). The remaining infinitude assertion for r ≥ 5 is split at r = 15. Indexed lemmas include the canonical r-full kernel decomposition [#955993]. A reduction only derives its target from its hypotheses.

## Open hypotheses

**`Erdos940.erdos_940.variants.large_integers.R1.H3.R1.H2.R1.H1`** · [#3512092] · [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos940.erdos_940.variants.large_integers.R1.H3.R1.H2.R1.lean#L11-L12)

```lean
∀ r : ℕ, 5 ≤ r → r ≤ 15 → ∀ N : ℕ, ∃ n : ℕ, N ≤ n ∧
  ∀ v : Fin r → ℕ, (∀ i, r.Full (v i)) → ∑ i, v i ≠ n
```

**`Erdos940.erdos_940.variants.large_integers.R1.H3.R1.H2.R1.H2`** · [#3512093] · [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos940.erdos_940.variants.large_integers.R1.H3.R1.H2.R1.lean#L14-L15)

The same statement for r > 15.

The brief lists no ready reuse proof.

## Useful lemmas

Proposed steps for [`Erdos940.erdos_940.variants.large_integers.R1.H3.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos940.erdos_940.variants.large_integers.R1.H3.R1.H2.R1.lean#L11-L12) [#3512092] [`Erdos940.erdos_940.variants.large_integers.R1.H3.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos940.erdos_940.variants.large_integers.R1.H3.R1.H2.R1.lean#L14-L15) [#3512093] (unverified)

The number of r-full integers up to X is O(X^{1/r}). The number of sums of at most r such integers is therefore O(X), but the implied constant and the lower-order terms decide whether every large n is represented. For r ≥ 5 the counting function of r-full numbers is small enough that a density argument can miss a positive proportion of integers, which is stronger than the infinitude asked here. The next step is to formalize the counting bound #{m ≤ X : m is r-full} ≪ X^{1/r} from the kernel decomposition, then show that the r-fold sumset has upper density less than 1. These suggestions are unverified.

## Attempts and obstacles

The remaining obligations on this route are [`Erdos940.erdos_940.variants.large_integers.R1.H3.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos940.erdos_940.variants.large_integers.R1.H3.R1.H2.R1.lean#L11-L12) [#3512092] [`Erdos940.erdos_940.variants.large_integers.R1.H3.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos940.erdos_940.variants.large_integers.R1.H3.R1.H2.R1.lean#L14-L15) [#3512093]. No failure reports were indexed for the root or these leaves at review. The proposed argument has not been Lean-checked.

Verified 2026-12-27 against wiki index `8f28ef159670fc0b6fca72fc12a84ca132752313` using the brief, frontier and pinned declaration records.
