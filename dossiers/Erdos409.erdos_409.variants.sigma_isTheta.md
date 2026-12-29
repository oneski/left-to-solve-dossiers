# Erdős Problem 409 — sigma isTheta

**Left to Solve ID** `Erdos409.erdos_409.variants.sigma_isTheta`

Bound the first prime hitting time for iteration of the divisor sum minus one up to constant factors. [#3815670]

[Pinned Lean answer theorem](https://github.com/lefttosolve2/open-math-agents/blob/3e46e788e37ec2f1dc97639d9641e4924cf388c8/proofs/Erdos409.erdos_409.variants.sigma_isTheta.lean#L158-L166) · [Wiki problem](https://wiki.lefttosolve.com/problem/Erdos409.erdos_409.variants.sigma_isTheta)

## Reduction and accepted work

[`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/3e46e788e37ec2f1dc97639d9641e4924cf388c8/proofs/Erdos409.erdos_409.variants.sigma_isTheta.lean#L158-L166) [#3815670] is indexed as proved, conditional on identifying the problem answer with `OMA.answer`. No intermediate reduction is listed. The proof file also indexes [`OMA.answer_error`](https://github.com/lefttosolve2/open-math-agents/blob/3e46e788e37ec2f1dc97639d9641e4924cf388c8/proofs/Erdos409.erdos_409.variants.sigma_isTheta.lean#L111-L132) [#3815668], [`OMA.moment_bounds`](https://github.com/lefttosolve2/open-math-agents/blob/3e46e788e37ec2f1dc97639d9641e4924cf388c8/proofs/Erdos409.erdos_409.variants.sigma_isTheta.lean#L46-L83) [#3815666].

## Remaining Lean goal

No open child is indexed. The original answer-dependent target is reproduced from the brief. [#3815670]

```lean
theorem erdos_409.variants.sigma_isTheta (c : ℕ → ℕ)
    (h : ∀ n > 1, IsLeast { i | (σ 1 · - 1)^[i] n |>.Prime } (c n)) :
    (fun n => (c n : ℝ)) =Θ[atTop] erdos_409.variants.sigma_isTheta.answer
```

## Proof lead

Suggested verification exercise (unverified) — Specialize the moment estimates at the least hitting time supplied by h. Check the zero-time branch separately on primes, where a strictly positive eventual lower bound would fail on an unbounded subsequence. [#3815670]

## Verification

2026-12-28 · Wiki index `3e46e788e37ec2f1dc97639d9641e4924cf388c8`. Checked the problem brief and its declaration records [#3815670]. Status follows the index. No independent Lean replay or full source audit.
