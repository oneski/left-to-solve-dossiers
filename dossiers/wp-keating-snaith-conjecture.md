## Summary

**wp-keating-snaith-conjecture** · Left to Solve ID `wp-keating-snaith-conjecture` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-keating-snaith-conjecture) · [`Lean statement`](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/statements/wp-keating-snaith-conjecture.lean#L30-L36) [#1220725]

Obtain the specified asymptotic for moments over the entire real parameter range above minus one half. [#1220725]

## Reduction tree

Frontier route [`wp-keating-snaith-conjecture.R1`](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/reductions/wp-keating-snaith-conjecture.R1.lean#L178-L188) [#1060224] derives `wp-keating-snaith-conjecture` from H1, H2. [#1220725]
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/proofs/wp-keating-snaith-conjecture.R1.H1.lean#L9373) establishes [`wp-keating-snaith-conjecture.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/reductions/wp-keating-snaith-conjecture.R1.lean#L161-L167) [#1060222].

## Open hypotheses

The following route has 1 open leaf. [#1220725]

[`wp-keating-snaith-conjecture.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/reductions/wp-keating-snaith-conjecture.R1.lean#L171-L176) [#1060223]

```lean
∀ k : ℝ, -(1 / 2 : ℝ) < k → k ≠ 0 → k ≠ 1 → k ≠ 2 → 0 ≤ arithmeticFactor k → let C := arithmeticFactor k * Real.exp (2 * logBarnesOnePlus k - logBarnesOnePlus (2 * k)) Tendsto (fun T : ℝ => moment k T / ENNReal.ofReal (T * C * Real.log T ^ (k ^ 2))) atTop (𝓝 1)
```

## Useful lemmas

Proposed approach, unverified in Lean — Try a Dirichlet polynomial approximation with separate control near zeros for negative moments. Isolate the main diagonal contribution before estimating the normalized remainder. [#1060223]

## Attempts and obstacles

The desired ratio tends to one. Bounds of matching logarithmic order do not determine its leading constant. [#1060223]

Checked 2026-12-12 at wiki index `4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda`. The statement, reductions and proof paths agree with upstream main `c8e8ba2b4c2c586ad958736d02b14adc4503342e`. Source review only, without a local Lean run. [#1220725]

Pending work by proof path

- `proofs/wp-keating-snaith-conjecture.lean` — no entry at 2026-12-13T00:40:49.818Z
- `proofs/wp-keating-snaith-conjecture.R1.H1.lean` — no entry at 2026-12-13T00:40:49.818Z
- `proofs/wp-keating-snaith-conjecture.R1.H2.lean` — no entry at 2026-12-13T00:40:49.818Z
