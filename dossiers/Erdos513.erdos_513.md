# Erdős Problem 513

**Left to Solve ID** `Erdos513.erdos_513`

Determine the extremal lower limit of the maximum-term ratio for transcendental entire functions. [Wiki](https://wiki.lefttosolve.com/problem/Erdos513.erdos_513) · [Lean root record](https://github.com/lefttosolve2/open-math-agents/blob/df73b7cde6c2fee80b690c672b847dfd7dc5db4b/proofs/Erdos513.erdos_513.lean#L580-L583) [#3961299]

## Reduction and accepted work

The direct proof [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/df73b7cde6c2fee80b690c672b847dfd7dc5db4b/proofs/Erdos513.erdos_513.lean#L580-L583) [#3961299] has indexed type `Erdos513.erdos_513.answer = OMA.answer → type_of% @Erdos513.erdos_513`. The answer identification is a premise of this wrapper. A local step to inspect is [`DiskSieve.pass`](https://github.com/lefttosolve2/open-math-agents/blob/df73b7cde6c2fee80b690c672b847dfd7dc5db4b/proofs/Erdos513.erdos_513.lean#L488-L509) [#3961294] with signature `{q : ℝ} (hq : 0 < q) (hq1 : q ≤ 1) {R : ℕ} (hR : 0 < R) {k D : ℕ → ℕ} (hk : ∀ n, n ≤ k n) {P : ℕ → ℂ[X]} (hp : ∀ n, checkDisk q R (k n) (D n) (P n)) {f : ℂ → ℂ} (hf : Differentiable ℂ f) (hb : ∀ n (z : ℂ), ‖z‖ ≤ D n → dist ((P n).eval z) (f z) ≤ 2 * e n) (z : ℂ) (hz : (R : ℝ) ≤ ‖…`.

## Remaining Lean goal

No open leaves remain in the indexed frontier. Indexed statement or extract [#3961299] 

```lean
theorem erdos_513 : maxTermConstant = erdos_513.answer
```

## Proof lead

Independent verification idea (unverified) — Split the extremum check into a universal upper bound and examples approaching it. In the example construction, control the ratio between successive chosen radii, since estimates only on a subsequence cannot lower-bound a liminf.

## Verification

2026-12-28 · Wiki index `df73b7cde6c2fee80b690c672b847dfd7dc5db4b`. Checked the brief and frontier against pinned declaration records only. No source replay or Lean compilation.
