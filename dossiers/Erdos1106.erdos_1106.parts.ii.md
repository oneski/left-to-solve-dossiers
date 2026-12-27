## Summary

Erdős Problem 1106, part ii

**Left to Solve ID** `Erdos1106.erdos_1106.parts.ii`

Eventually, the product of the first `n` partition numbers has more than `n` distinct prime divisors. Equivalently, more than `n` primes each divide some `p(i)` with `1 ≤ i ≤ n`.

```lean
∃ N : ℕ, ∀ n : ℕ, N ≤ n →
  ∃ S : Finset ℕ, n < S.card ∧
    ∀ p ∈ S, p.Prime ∧ ∃ i : ℕ, 1 ≤ i ∧ i ≤ n ∧ p ∣ Nat.partitionNumber i
```

[Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1106.lean#L51) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1106.erdos_1106.parts.ii)

The brief lists no statements file for this problem.

Current route · [`Erdos1106.erdos_1106.parts.ii.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos1106.erdos_1106.parts.ii.R1.H2.R1.lean#L12-L15) [#3228865] [`Erdos1106.erdos_1106.parts.ii.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos1106.erdos_1106.parts.ii.R1.H2.R1.lean#L18-L22) [#3228866]

## Reduction tree

Two root reductions exist. The cheaper is [`R1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos1106.erdos_1106.parts.ii.R1.lean#L42-L44) [#911598] with two open leaves. Route `R2` has cost 3. The bridge from a prime-witness set to the original claim is solved [#911596]. The remaining work is a first-moment lower bound and a second-moment upper bound on primes larger than `n` that divide the partition numbers up to `n`. A reduction only derives its target from its hypotheses.

## Open hypotheses

**`Erdos1106.erdos_1106.parts.ii.R1.H2.R1.H1`** · [#3228865] · [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos1106.erdos_1106.parts.ii.R1.H2.R1.lean#L12-L15)

Count each prime above `n` at most once per index: eventually `5n < 4 ∑_{i < n} #{p > n : p ∣ p(i+1)}`.

**`Erdos1106.erdos_1106.parts.ii.R1.H2.R1.H2`** · [#3228866] · [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos1106.erdos_1106.parts.ii.R1.H2.R1.lean#L18-L22)

Count each pair of different indices just once: eventually the pairwise intersection sum of those large prime factors is at most `n/4`.

The brief lists no ready reuse proof.

## Useful lemmas

Proposed steps for [`Erdos1106.erdos_1106.parts.ii.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos1106.erdos_1106.parts.ii.R1.H2.R1.lean#L12-L15) [#3228865] [`Erdos1106.erdos_1106.parts.ii.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos1106.erdos_1106.parts.ii.R1.H2.R1.lean#L18-L22) [#3228866] (unverified)

The Hardy–Ramanujan asymptotic gives `p(n) = exp(π √(2n/3) (1+o(1)))`, so `p(n)` has many prime factors, but those factors may be small or repeated across nearby indices. The first leaf asks that large primes appear often enough in total. The second leaf asks that the same large prime rarely divide two different partition numbers. The next step is a congruence obstruction: if a prime `q > n` divides both `p(a)` and `p(b)`, then the partition generating function satisfies a linear relation modulo `q`. Bounding the number of such collisions would close the second leaf. These suggestions are unverified.

## Attempts and obstacles

The remaining obligations on this route are [`Erdos1106.erdos_1106.parts.ii.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos1106.erdos_1106.parts.ii.R1.H2.R1.lean#L12-L15) [#3228865] [`Erdos1106.erdos_1106.parts.ii.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos1106.erdos_1106.parts.ii.R1.H2.R1.lean#L18-L22) [#3228866]. No failure reports were indexed for the root or these leaves at review. The proposed argument has not been Lean-checked.

Verified 2026-12-27 against wiki index `8f28ef159670fc0b6fca72fc12a84ca132752313` using the brief, frontier and pinned declaration records.
