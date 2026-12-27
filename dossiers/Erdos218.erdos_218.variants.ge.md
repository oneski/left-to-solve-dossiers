## Summary

Density of nondecreasing consecutive prime gaps

**Left to Solve ID** `Erdos218.erdos_218.variants.ge`

Let d_n = p_{n+1} − p_n. This variant asks whether the set of n with d_n ≤ d_{n+1} has density 1/2.

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos218.erdos_218.variants.ge) · [Wiki brief](https://wiki.lefttosolve.com/api/brief/Erdos218.erdos_218.variants.ge) · [Erdős Problems 218](https://www.erdosproblems.com/218)

```lean
{n | primeGap n ≤ primeGap (n + 1)}.HasDensity (1 / 2)
```

Current route · [`Erdos218.erdos_218.variants.ge.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos218.erdos_218.variants.ge.R1.lean#L32-L33) [#928425]

## Reduction tree

[`R1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos218.erdos_218.variants.ge.R1.lean#L67-L96) [#928429] splits the comparison into the weak inequality and the equality case. Equal consecutive gaps have density zero, `R1.H2` [#928426], by an upper-bound sieve for prime triples (p, p+d, p+2d) uniform in d. The proof uses Mertens estimates already formalized on this problem, including `sum_log_div_le_nat` [#149975] and Mertens’ second theorem [#149982].

The remaining leaf is the density-1/2 statement itself, which the docstring identifies with the sibling variant `erdos_218.variants.le`. Once equal gaps have density zero, the two weak inequalities partition a density-one set, so density 1/2 for one direction is equivalent to density 1/2 for the other.

## Open hypotheses

**`Erdos218.erdos_218.variants.ge.R1.H1`** · [#928425] · [Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos218.erdos_218.variants.ge.R1.lean#L32-L33)

```lean
{n | primeGap n ≤ primeGap (n + 1)}.HasDensity (1 / 2)
```

## Useful lemmas

Proposed steps for [`Erdos218.erdos_218.variants.ge.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos218.erdos_218.variants.ge.R1.lean#L32-L33) [#928425] (unverified)

The equality case is solved, so the leaf is equivalent to showing that d_n < d_{n+1} and d_n > d_{n+1} have the same density. That is a symmetry statement for consecutive prime gaps.

No proof of this symmetry is known. The prime number theorem gives the average gap log n, but it does not compare consecutive gaps. A conditional lead is to assume a Hardy–Littlewood prime-tuple asymptotic strong enough to count triples (p_n, p_{n+1}, p_{n+2}) with prescribed gap pairs (a,b) for a, b ≤ (log n)^C, then compare the sums over a ≤ b and a ≥ b. The already solved uniform sieve for equal gaps is the a = b slice of that count.

A computational check of the proportion of n ≤ 10^8 with d_n ≤ d_{n+1} would test the conjectured density; it would not prove it. These leads are unverified.

## Attempts and obstacles

The remaining obligations on this route are [`Erdos218.erdos_218.variants.ge.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos218.erdos_218.variants.ge.R1.lean#L32-L33) [#928425]. No failure reports were indexed for the root or these leaves at review. The proposed argument has not been Lean-checked.

Verified 2026-12-27 against wiki index `8f28ef159670fc0b6fca72fc12a84ca132752313` using the brief, frontier and pinned declaration records.
