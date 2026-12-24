# The abundancy quotient I(v)/I(v+1) is never a positive integer

**Left to Solve ID** `integral-abundancy-quotient-consecutive-integers`

For `v ≥ 2`, the abundancy index `I(v) = σ(v)/v` is a positive rational. The claim is that `I(v)/I(v+1)` is never a positive integer. The root reduces to multiperfect and divisor-sum cases: consecutive perfect numbers, small-support multiperfect numbers, consecutive multiperfect numbers with restricted multipliers, and a nonintegral right abundancy.

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/56f3b467a3c468df2d9c1f69d6dcf86b0e76255c/statements/integral-abundancy-quotient-consecutive-integers.lean#L39-L40) · [Wiki problem](https://wiki.lefttosolve.com/problem/integral-abundancy-quotient-consecutive-integers) · [Wiki declaration](https://wiki.lefttosolve.com/api/decl/3225339)

## Reduction and accepted work

Indexed files: `statements/integral-abundancy-quotient-consecutive-integers.lean`, `reductions/integral-abundancy-quotient-consecutive-integers.R1.lean`, `reductions/integral-abundancy-quotient-consecutive-integers.R1.H3.R1.lean`, `reductions/integral-abundancy-quotient-consecutive-integers.R1.H4.R1.lean`. Frontier: `openNeeded=10`, `reduced=True`, `via=['integral-abundancy-quotient-consecutive-integers.R1', 'integral-abundancy-quotient-consecutive-integers.R1.H3.R1', 'integral-abundancy-quotient-consecutive-integers.R1.H4.R1']`. The statement documentation says that for shift one the first number must be multiperfect, and cites Fatehizadeh–Luca, arXiv:2609.04980.

The reduction theorems on those files derive their targets from the open hypotheses. They do not prove the root by themselves. No accepted proof of the root is indexed.

## Remaining Lean goal

The cheapest frontier path has ten open leaves, all `ready=false`:

- `R1.H1` [#3230175]: two consecutive integers cannot both be perfect.
- `R1.H2` [#3230176]: a multiperfect number with multiplier at least 3 and at most three prime factors is 120 or 672 with multiplier 3.
- `R1.H3` is reduced further. Its open leaves are `R1.H3.R1.H1` [#3230166] through `R1.H3.R1.H4` [#3230169]: an abundancy-at-least-nine size and support bound, a perfect-number range, the case of a perfect right neighbour, and the case of both multipliers at least three.
- `R1.H4` is reduced further. Its open leaves are `R1.H4.R1.H1` [#3236257] through `R1.H4.R1.H4` [#3236260]: an extremal divisor-sum estimate, exclusion of right index `7/5` in a finite range, the remaining `7/5` square case, and the remaining large multipliers.

The root itself is:

```lean
∀ v : ℕ, 2 ≤ v → ¬ ∃ k : ℕ, 0 < k ∧ I v / I (v + 1) = (k : ℚ)
```

## Proof lead

Address `R1.H1` first: prove that `v` and `v+1` cannot both be perfect. Then take `R1.H2`, which is a finite classification of multiperfect numbers with small prime support. The remaining leaves are the large-support cases with explicit size thresholds. Keep `σ 1` as the sum-of-divisors function used on the reduction files. This lead is unverified.

## Verification

Checked 2026-12-23 against wiki index `f7239b762482fd2a64e09494420a69cd03eea23d` (built `2026-12-24T02:52:21.687Z`). Upstream commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Declaration URLs pointed at blob `56f3b467a3c468df2d9c1f69d6dcf86b0e76255c`. Indexed files: the statement and the three reduction files listed above. `GET /api/dossier/integral-abundancy-quotient-consecutive-integers` returned HTTP 404. Failure reports: 0. No Lean compilation and no `oma.sh check`. This file is a local draft only.
