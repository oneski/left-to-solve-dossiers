# Maxima of triangular arrays of Student-t random variables

**Left to Solve ID** `arxiv-1812.10742`

For Student-t row maxima with any diverging positive degrees-of-freedom sequence, find centering and positive scaling so the row maximum distribution converges to the standard Gumbel law. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-1812.10742.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1812.10742)

## Reduction and accepted work

The checked wiki record is statement-only. No reduction or accepted helper proof is indexed for this root.

The wiki record contains the statement and no accepted reductions, so the root is the remaining goal.

The root itself is the open input; there is no accepted reduction route to trace.

## Remaining Lean goal

- `arxiv-1812.10742` · [Lean declaration 1025588](https://wiki.lefttosolve.com/api/decl/1025588).

```lean
∀ ν : ℕ → ℕ, (∀ k, 0 < ν k) → Tendsto ν atTop atTop → ∃ (location scale : ℕ → ℝ), (∀ k, 0 < scale k) ∧ ∀ x : ℝ, Tendsto (fun k : ℕ => studentCDF (ν k) (location k + scale k * x) ^ k) atTop (𝓝 (Real.exp (-Real.exp (-x))))
```

## Proof lead

Define location by the upper 1/k quantile and scale through the reciprocal tail hazard, then prove k*(1-studentCDF(ν k)(location k+scale k*x)) tends to exp(-x). The needed tail-ratio estimate must be uniform for every divergence rate of ν k; fixed-degree Student-t extreme-value asymptotics do not suffice. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `11f4e7370d10c88084285a0edf6fa6345e013807`. The wiki reported no existing dossier. Upstream revision `480c335ac5c68105c151e2b5664104e475baa8d5` has no file at `proofs/arxiv-1812.10742.lean`. Full Lean source was not downloaded; the pinned wiki declaration record and indexed definition signatures are the evidence used. No reuse proof is proposed, and no oma.sh check or Lean computation was run. Pending submissions and desk availability were not checked. The checks cover the indexed declarations and exact proof paths. [Wiki record](https://wiki.lefttosolve.com/api/problem/arxiv-1812.10742)
