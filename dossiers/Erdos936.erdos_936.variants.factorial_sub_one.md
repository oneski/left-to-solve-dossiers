## Summary

Erdős Problem 936, factorial minus one

**Left to Solve ID** `Erdos936.erdos_936.variants.factorial_sub_one`

Eventually `n! - 1` is not a powerful number: some prime divides `n! - 1` to the first power only.

```lean
theorem erdos_936.variants.factorial_sub_one :
   EventuallyNotPowerful (·! - 1)
```

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos936.erdos_936.variants.factorial_sub_one) · [pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos936.erdos_936.variants.factorial_sub_one.R1.lean#L47-L69)

The brief lists no statements file. The published dossier records the Lean target above.

Current route · [`Erdos936.erdos_936.variants.factorial_sub_one.R1.H3.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos936.erdos_936.variants.factorial_sub_one.R1.H3.R1.lean#L30-L33) [#955706]

## Reduction tree

Two root reductions exist. The cheaper is [`R1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos936.erdos_936.variants.factorial_sub_one.R1.lean#L47-L69) [#955714] with one open leaf. Route `R2` has cost 2. The square of the radical divides each positive powerful number [#955711]. Factorials eventually dominate every fixed power of the primorial [#955712]. The remaining work is an abc-type estimate for the triples `(1, n! - 1, n!)`. A reduction only derives its target from its hypotheses.

## Open hypotheses

**`Erdos936.erdos_936.variants.factorial_sub_one.R1.H3.R1.H1`** · [#955706] · [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos936.erdos_936.variants.factorial_sub_one.R1.H3.R1.lean#L30-L33)

```lean
∀ ε : ℝ, 0 < ε → ∃ K : ℝ, ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c →
  ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
    (c : ℝ) < K * ((∏ p ∈ (a * b * c).primeFactors, p : ℕ) : ℝ) ^ (1 + ε)
```

The abc conjecture in constant form, with the radical written as a product of prime factors.

The brief lists no ready reuse proof.

## Useful lemmas

Proposed steps for [`Erdos936.erdos_936.variants.factorial_sub_one.R1.H3.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos936.erdos_936.variants.factorial_sub_one.R1.H3.R1.lean#L30-L33) [#955706] (unverified)

If `n! - 1` were powerful, its radical would be at most the square root of `n! - 1`, while the radical of `n!` is at most the primorial of `n`. The abc conjecture applied to `1 + (n! - 1) = n!` would then force `n!` to be smaller than a fixed power of that primorial, contradicting the already proved growth comparison. The remaining leaf is the full abc conjecture, which is stronger than needed: a version restricted to triples involving `n!` would suffice. These suggestions are unverified. Unconditionally, one can still try to exhibit a prime `p > n` dividing `n! - 1` to the first power.

## Attempts and obstacles

The remaining obligations on this route are [`Erdos936.erdos_936.variants.factorial_sub_one.R1.H3.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos936.erdos_936.variants.factorial_sub_one.R1.H3.R1.lean#L30-L33) [#955706]. No failure reports were indexed for the root or these leaves at review. The proposed argument has not been Lean-checked.

Verified 2026-12-27 against wiki index `8f28ef159670fc0b6fca72fc12a84ca132752313` using the brief, frontier and pinned declaration records.
