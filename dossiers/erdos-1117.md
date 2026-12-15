# The number of maximum-modulus points does not tend to infinity

**Left to Solve ID** `erdos-1117` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/erdos-1117) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7c5dd118c4236aa9a8020eacf4d9e21a7e62be8b/statements/erdos-1117.lean#L34-L37)

The statement records the second question of Erdős Problem 1117: whether there is a non-monomial entire `f` for which the number `ν(r)` of points on the circle of radius `r` attaining the maximum modulus tends to infinity. The accepted file proves the negation, giving a cofinal finite bound on `ν`. [#1075308]

## Reduction and accepted work

The root [`OMA.S_erdos_1117.main`](https://github.com/lefttosolve2/open-math-agents/blob/7c5dd118c4236aa9a8020eacf4d9e21a7e62be8b/statements/erdos-1117.lean#L34-L37) is refuted directly by the accepted [`OMA.disproof`](https://github.com/lefttosolve2/open-math-agents/blob/7c5dd118c4236aa9a8020eacf4d9e21a7e62be8b/proofs/erdos-1117.lean#L6929-L6946); there are no reduction files or intermediate leaves. The disproof invokes `MaxModulusPoints.Blueprint.cofinal`, which produces a bound `B` such that `ν(r) ≤ B` at arbitrarily large radii. Assuming the claimed limit, `htend.eventually` gives radii with `ν(r) ≥ B + 1`, and the pointwise bound contradicts it after rewriting `ν` through `MaxModulusPoints.Port.supSet_eq_maximumPoints` and passing from `encard` to `ncard`. [#1075308] [#313638]

## Remaining Lean goal

None. The exact root proposition is refuted. [#1075308] [#313638]

```lean
∃ f : ℂ → ℂ, Differentiable ℂ f ∧ (¬ ∃ (c : ℂ) (n : ℕ), f = fun z => c * z ^ n) ∧
  Tendsto (nu f) atTop atTop
```

## Proof lead

The file is a port of Yao Xu's formalization of Li's preprint, so it inherits that argument's ineffective constants. A concrete next step is to extract the bound `B` as a function of the Taylor coefficients of `f` and test it on the known Herzog-Piranian examples for the first question. [#313638]

## Verification

**Verification (2026-12-15).** Wiki index `7c5dd118c4236aa9a8020eacf4d9e21a7e62be8b`. Pinned Git blobs: `statements/erdos-1117.lean` sha1 `77ea50a78ea944e5db611d9df561fb90ea862dea` (sha256 `f19c3943e2fdbfc9c8096c29b78f4b67d34106b45c2f5beaf7b6e8a130125690`) and `proofs/erdos-1117.lean` sha1 `060e17d564ed36d669f51dbc8358ce9e750f940d` (sha256 `239191c2588d200a5546b804b337f7ca80abdaa1a2a6ed763333b21cde52371d`); both byte-identical at upstream `main` `0b1eb3df73dea896bad72d49729553f57e6c5c19`. Statement read in full and the accepted proof checked across its declarations, comments and main body; brief, frontier and declaration records checked live. No independent Lean build or desk check was run and no wiki write was made. [#1075308] [#313638]
