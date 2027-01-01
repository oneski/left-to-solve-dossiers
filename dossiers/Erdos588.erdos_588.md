# Erdős Problem 588

**Left to Solve ID** `Erdos588.erdos_588`

Let $f_k(n)$ be minimal such that if $n$ points in $\mathbb{R}^2$ have no $k+1$ points on a line then there must be at most $f_k(n)$ many lines containing at least $k$ points. Is it true that $$f_k(n) = o(n^2)$$ for $k \geq 4$? [Lean source](https://github.com/lefttosolve2/open-math-agents/blob/5af709398956cee7c57e577b240e05895a97609a/proofs/Erdos588.erdos_588.lean#L5777-L5777) [#2556477] · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos588.erdos_588)

```lean
theorem erdos_588 :
    ∀ k : ℕ, 4 ≤ k →
      (fun n : ℕ ↦ (numLinesWithPointsMax k n : ℝ)) =o[atTop] (fun n : ℕ ↦ (n : ℝ) ^ 2)
```

## Reduction and accepted work

[Root proof](https://github.com/lefttosolve2/open-math-agents/blob/5af709398956cee7c57e577b240e05895a97609a/proofs/Erdos588.erdos_588.lean#L5777-L5777) [#2556477] establishes the statement directly.

## Remaining Lean goal

No open leaves on the indexed route. The frontier marks the root settled.

## Proof lead

Audit the transition from rich lines to triples by charging each triple to its unique supporting line. Bound the multiplicity using the fixed line cap before taking the asymptotic limit. Keep the cap fixed when choosing the threshold in n. [#2556477]

## Verification

Reviewed 2026-12-31 at wiki index `5af709398956cee7c57e577b240e05895a97609a` against the [brief](https://wiki.lefttosolve.com/api/brief/Erdos588.erdos_588) and [frontier](https://wiki.lefttosolve.com/api/frontier/Erdos588.erdos_588). Source references use indexed Lean declarations and file records. The proposed argument is unverified. No Lean replay, upstream main, desk or pending submission check.
