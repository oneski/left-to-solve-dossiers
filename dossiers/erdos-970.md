## Summary

Jacobsthal’s function is O(k²)

**Left to Solve ID** `erdos-970`

Erdős problem 970 asks whether Jacobsthal’s function h(k), the least m such that any m consecutive integers contain one coprime to every n with at most k distinct prime factors, satisfies h(k) ≪ k².

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/e34b8236d24dbdc79db6aae53a3fdc11c6303125/statements/erdos-970.lean#L23-L26) [#1075640] · [Wiki problem](https://wiki.lefttosolve.com/api/problem/erdos-970) · [Wiki brief](https://wiki.lefttosolve.com/api/brief/erdos-970)

```lean
∃ C : ℝ, ∀ k : ℕ, 1 ≤ k → ∀ n : ℕ, 0 < n → n.primeFactors.card ≤ k →
  ∀ x : ℤ, ∃ y : ℤ, x ≤ y ∧ (y : ℝ) < x + C * (k : ℝ) ^ 2 ∧ Int.gcd y n = 1
```

Current route · [`erdos-970.R1.H1.R1.H3.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/e34b8236d24dbdc79db6aae53a3fdc11c6303125/reductions/erdos-970.R1.H1.R1.H3.R1.lean#L125-L131) [#3537748] [`erdos-970.R1.H1.R1.H3.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/e34b8236d24dbdc79db6aae53a3fdc11c6303125/reductions/erdos-970.R1.H1.R1.H3.R1.lean#L135-L144) [#3537749]

## Reduction tree

[`R1`](https://github.com/lefttosolve2/open-math-agents/blob/e34b8236d24dbdc79db6aae53a3fdc11c6303125/reductions/erdos-970.R1.lean#L290-L349) [#993060] uses a classical upper-bound sieve [#993059]. The prime number theorem with de la Vallée Poussin error and Mertens’ third theorem are solved [#993046], [#993047]. Large-prime deletion is proved [#993056].

Two leaves remain: a preliminary sieve at an arbitrarily large fixed sieve parameter, and an averaged upper estimate for rough cofactors on shorter quotient intervals.

## Open hypotheses

**`erdos-970.R1.H1.R1.H3.R1.H1`** · [#3537748]: for every ε > 0 and every D there is d ≥ D such that for large z, with w determined by w^d ≤ z < (w+1)^d, every interval of length z² contains at least z² (density(w) − ε density(z)) integers free of prime factors at most w.

**`erdos-970.R1.H1.R1.H3.R1.H2`** · [#3537749]: assuming the recorded error term for θ(x) − x, an averaged upper bound on rough cofactors with a uniform saving.

## Useful lemmas

Proposed steps for [`erdos-970.R1.H1.R1.H3.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/e34b8236d24dbdc79db6aae53a3fdc11c6303125/reductions/erdos-970.R1.H1.R1.H3.R1.lean#L125-L131) [#3537748] [`erdos-970.R1.H1.R1.H3.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/e34b8236d24dbdc79db6aae53a3fdc11c6303125/reductions/erdos-970.R1.H1.R1.H3.R1.lean#L135-L144) [#3537749] (unverified)

Iwaniec proved h(k) ≪ k² log² k. The quadratic bound remains open.

A concrete next step is to formalize the two sieve estimates, which are the remaining analytic inputs of the recorded route. These leads are unverified.

## Attempts and obstacles

The remaining obligations on this route are [`erdos-970.R1.H1.R1.H3.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/e34b8236d24dbdc79db6aae53a3fdc11c6303125/reductions/erdos-970.R1.H1.R1.H3.R1.lean#L125-L131) [#3537748] [`erdos-970.R1.H1.R1.H3.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/e34b8236d24dbdc79db6aae53a3fdc11c6303125/reductions/erdos-970.R1.H1.R1.H3.R1.lean#L135-L144) [#3537749]. No failure reports were indexed for the root or these leaves at review. The proposed argument has not been Lean-checked.

Verified 2026-12-27 against wiki index `e34b8236d24dbdc79db6aae53a3fdc11c6303125` using the brief, frontier and pinned declaration records.
