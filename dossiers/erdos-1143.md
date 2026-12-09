# Erdős Problem 1143

**Left to Solve ID** `erdos-1143`

## Summary

The source says: let `p₁ < ⋯ < p_u` be primes and let `k ≥ 1`. Let `F_k(p₁, …, p_u)` be such that
every interval of `k` positive integers contains at least `F_k(p₁, …, p_u)` multiples of at least
one of the `pᵢ`. Estimate `F_k(p₁, …, p_u)`, particularly in the range `k = α p_u` for a constant
`α > 2`. [Va99, 1.8]

What is conjectured

The source page links (via its forum thread) to B. Green and I. Z. Ruzsa, *On the arithmetic
Kakeya conjecture of Katz and Tao* (arXiv:1712.02108), which identifies the Erdős–Selfridge
question [Er78, §6] behind this problem and states it precisely as their Conjecture 1.5:

> Fix a positive integer `k`. Then, uniformly for all `N`, all finite sets `p₁ < ⋯ < p_N` of
> primes and all intervals `I ⊂ ℕ` of length `k p_N`,
> `#(I ∩ ⋃ᵢ pᵢℤ) ≫_k N^(1 - γ_k)`, where `γ_k → 0` as `k → ∞`.

Erdős and Selfridge asked whether one may take `γ_k = 0`. Ruzsa (*Few multiples of many primes*,
1995) showed that one may not (`γ_k ≥ 1/k`), and Green–Ruzsa improve this to
`γ_k ≫ 1 / log log k`. So the `γ_k = 0` form is false, and Conjecture 1.5 is the surviving
estimate. Green and Ruzsa prove it equivalent to the arithmetic Kakeya conjecture (their
Theorem 1.6 and Proposition 4.1). It is open.

Formalization notes

* `coveredCount P n k` is the number of integers in the interval `{n+1, …, n+k}` of `k` positive
integers that are divisible by at least one prime in `P`. "Multiples of at least one of the
`pᵢ`" is read as the size of the union `I ∩ ⋃ᵢ pᵢℤ`. This is the reading Green–Ruzsa use. The
other reading raised on the forum (for some single `i`, the number of multiples of `pᵢ`) makes the
problem trivial: it is always at least `⌊k / p₁⌋`.
* `F k P` is the largest valid `F_k`, namely the minimum of `coveredCount P n k` over all
`n : ℕ`. It is defined as an infimum over `ℕ`, which is attained.
* The source's range `k = α p_u` with real constant `α > 2` is stated as interval length
`⌊α · p_u⌋`. Green–Ruzsa use integer `k` and length `k p_N`. Since `F k P` is monotone in `k`,
the real-`α` form with `γ_α → 0` as `α → ∞` is equivalent to theirs. The range `α > 2` is kept
as in the source. Only `α → ∞` matters for the conjecture, since `γ` may be large for small
`α`.
* The implied constant `c` depends only on `α`, and the bound is uniform over every nonempty finite
set `P` of primes. Here `u = N = P.card` and `p_u = P.max' _`.

[Wiki problem](https://wiki.lefttosolve.com/problem/erdos-1143) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/e60c9d82eabedc3729259f45cccb2a38a0ab94a3/statements/erdos-1143.lean).

## Reduction tree

The inspected wiki record is statement-only: its sole file is `statements/erdos-1143.lean`, and progress reports one open theorem, zero solved goals, and `closed: false`. The route is therefore the root `erdos-1143` itself, not a reduction with discharged hypotheses. No accepted proof or reduction is listed for this problem. The open root is [#1074599]. Its indexed copy count is 1; no proved duplicate is listed in this problem record.

## Open hypotheses

Exact open node: `erdos-1143`. Declaration: `OMA.S_erdos_1143.main` [#1074599] ([indexed source](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/erdos-1143.lean#L65-L70)). The complete indexed signature is:

```lean
∃ γ : ℝ → ℝ, Tendsto γ atTop (𝓝 0) ∧ ∀ α : ℝ, 2 < α → ∃ c : ℝ, 0 < c ∧ ∀ (P : Finset ℕ) (hP : P.Nonempty), (∀ p ∈ P, p.Prime) → c * (P.card : ℝ) ^ (1 - γ α) ≤ (F ⌊α * (P.max' hP : ℝ)⌋₊ P : ℝ)
```

Names in this signature must be resolved in the statement's namespace and imports, including its local definitions; similarly named sequences in another statement are not interchangeable. The pinned file gives the full elaboration context. This is an open proposition, not an available theorem.

## Useful lemmas

- `OMA.S_erdos_1143.coveredCount` [#1074597] is a definition, not a proved lemma. The number of integers in `{n+1, …, n+k}` divisible by at least one element of `P`.
- `OMA.S_erdos_1143.F` [#1074598] is a definition, not a proved lemma. `F_k(P)`: the least number of multiples of elements of `P` in an interval of `k` consecutive
positive integers. Every such interval contains at least `F k P` of them, and this is optimal.

Proposed proof lead (unverified): Prove the monotonicity of F in interval length and bridge the natural infimum to uniform lower bounds for coveredCount. A sufficient missing estimate is c(alpha)*|P|^(1-gamma(alpha)) for every interval, with gamma tending to zero; a bound for multiples of only the smallest prime does not control the desired union estimate.

No reusable OMA.solution is proposed or claimed checked here. The statement-only record supplies no accepted solution to compare against this exact root. No Lean proof or numerical experiment was run for this dossier.

## Attempts and obstacles

The read-only failure endpoint returned an empty items list. No recorded failed attempt was available; this is not evidence that the problem is easy or that no attempt has occurred.

The proposed route above remains a mathematical/formalization task; it has not been compiled or validated by the official Lean proof checker. The open statement itself cannot be used to fill its missing steps.

### Verification

Checked 2026-12-08. Wiki index commit: `305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94` (index build `2026-12-08T22:05:03.816Z`). Pinned upstream main revision: `e60c9d82eabedc3729259f45cccb2a38a0ab94a3`. The local bytes of `statements/erdos-1143.lean` were Git-blob hash checked against `upstream-statements.json`: `61f192160d4cef3b0f520da17bd01dd085434df5`. The complete pinned proof and reduction trees have no files for this root or descendants; in particular there is no `proofs/erdos-1143.lean`; root and leaf are the same path for this direct target. The problem endpoint lists no additional problem files. The dossier endpoint returned “no dossier for this problem yet”, and the local destination was absent before writing. These checks establish absence in those inspected sources, not a global search of pending work. Pending submissions, desk availability, and alternative proofs were not checked. Only read-only problem, dossier, and failure lookups were used; no wiki submission was made.
