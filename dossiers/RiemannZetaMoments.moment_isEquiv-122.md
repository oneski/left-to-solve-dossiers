# Moments of the Riemann zeta function on the critical line — moment isEquivₖ

**Left to Solve ID** `RiemannZetaMoments.moment_isEquiv-122` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/RiemannZetaMoments.moment_isEquiv-122) · [Lean reduction](https://github.com/lefttosolve2/open-math-agents/blob/76b9877c11ec66b814c091634f0e85de0aafe6c9/reductions/RiemannZetaMoments.moment_isEquiv-122.R1.lean#L12-L15) [#4610689]

The zeta moment conjecture predicts a precise logarithmic main term at each natural index. [#4610689]

## Reduction and accepted work

The [frontier](https://wiki.lefttosolve.com/api/frontier/RiemannZetaMoments.moment_isEquiv-122) passes through `RiemannZetaMoments.moment_isEquiv-122.R1`. R1 separates even indices from the complementary parity. Both branches retain the same factorial product and logarithmic exponent [#4610689] [#4610690].

## Remaining Lean goal

[`RiemannZetaMoments.moment_isEquiv-122.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/76b9877c11ec66b814c091634f0e85de0aafe6c9/reductions/RiemannZetaMoments.moment_isEquiv-122.R1.lean#L12-L15) [#4610689]

```lean
Prop := ∀ (k : ℕ), k % 2 = 0 → moment k ~[atTop] fun T ↦ (arithmeticFactor k * ∏ j ∈ Finset.range k, (j ! : ℝ) / (j + k) !) * T.log ^ (k ^ 2)
```

[`RiemannZetaMoments.moment_isEquiv-122.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/76b9877c11ec66b814c091634f0e85de0aafe6c9/reductions/RiemannZetaMoments.moment_isEquiv-122.R1.lean#L18-L21) [#4610690]

```lean
Prop := ∀ (k : ℕ), k % 2 ≠ 0 → moment k ~[atTop] fun T ↦ (arithmeticFactor k * ∏ j ∈ Finset.range k, (j ! : ℝ) / (j + k) !) * T.log ^ (k ^ 2)
```

## Proof lead

Start H1 at zero. Simplify the empty factorial product and log power, then check the normalization of the zeroth moment against the arithmetic factor. For positive indices isolate the error divided by the predicted main term and prove it tends to zero. The parity split supplies no such estimate. [#4610689]

## Verification

2026-12-31 · Wiki index `76b9877c11ec66b814c091634f0e85de0aafe6c9`. Checked the [brief](https://wiki.lefttosolve.com/api/brief/RiemannZetaMoments.moment_isEquiv-122), declaration statuses and frontier against the pinned source files. The proposed follow-up has not been replayed in Lean.
