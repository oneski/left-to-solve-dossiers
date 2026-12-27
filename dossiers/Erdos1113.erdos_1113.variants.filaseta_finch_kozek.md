## Summary

Filaseta–Finch–Kozek conjecture (2008)

**Left to Solve ID** `Erdos1113.erdos_1113.variants.filaseta_finch_kozek`

Must every Sierpiński number be a perfect power or admit a finite prime covering set? The two classical families of Selfridge and of 271129 are already handled.

```lean
theorem erdos_1113.variants.filaseta_finch_kozek :
  ∀ k, k.IsSierpinskiNumber → k.IsPerfectPower ∨ HasFinitePrimeCoveringSet k
```

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1113.erdos_1113.variants.filaseta_finch_kozek) · [Wiki brief](https://wiki.lefttosolve.com/api/brief/Erdos1113.erdos_1113.variants.filaseta_finch_kozek)

Current route · [`Erdos1113.erdos_1113.variants.filaseta_finch_kozek.R1.H2.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos1113.erdos_1113.variants.filaseta_finch_kozek.R1.H2.R2.lean#L11-L18) [#3723469]

## Reduction tree

Two root reductions exist. The cheaper is [`R1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos1113.erdos_1113.variants.filaseta_finch_kozek.R1.lean#L22-L29) [#911808] with one open leaf. Solved input `H1` [#911806] treats the two classical covering families. The open core is reduced by [`R1.H2.R2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos1113.erdos_1113.variants.filaseta_finch_kozek.R1.H2.R2.lean#L20-L67) [#3723470], whose solved input is Fermat periodicity. The remaining leaf is a density statement for uncovered exponents. A reduction only derives its target from its hypotheses.

## Open hypotheses

**`Erdos1113.erdos_1113.variants.filaseta_finch_kozek.R1.H2.R2.H2`** · [#3723469] · [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos1113.erdos_1113.variants.filaseta_finch_kozek.R1.H2.R2.lean#L11-L18)

For a Sierpiński number k outside the two classical residue families and not a perfect power, there is a bound B such that for every d > 0 some N makes the number of exponents i < N for which k·2^{i+1}+1 has no prime factor ≤ B strictly smaller than (N−d)/d.

The brief lists no ready reuse proof.

## Useful lemmas

Proposed steps for [`Erdos1113.erdos_1113.variants.filaseta_finch_kozek.R1.H2.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos1113.erdos_1113.variants.filaseta_finch_kozek.R1.H2.R2.lean#L11-L18) [#3723469] (unverified)

A Sierpiński number has k·2^n+1 composite for every n. If the covering primes are unbounded, the uncovered exponents for each finite B should still have positive density unless a new covering prime appears. The leaf asks for a density strictly less than 1 after discarding a set of size d. The next step is to use the period B! from Fermat and show that on each period the proportion of exponents covered by primes ≤ B is bounded away from 1 unless those primes form a covering. If they do not cover, infinitely many n have least prime factor of k·2^n+1 tending to infinity, which contradicts a standard primitive-divisor bound for the sequence. These suggestions are unverified.

## Attempts and obstacles

The remaining obligations on this route are [`Erdos1113.erdos_1113.variants.filaseta_finch_kozek.R1.H2.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos1113.erdos_1113.variants.filaseta_finch_kozek.R1.H2.R2.lean#L11-L18) [#3723469]. No failure reports were indexed for the root or these leaves at review. The proposed argument has not been Lean-checked.

Verified 2026-12-27 against wiki index `8f28ef159670fc0b6fca72fc12a84ca132752313` using the brief, frontier and pinned declaration records.
