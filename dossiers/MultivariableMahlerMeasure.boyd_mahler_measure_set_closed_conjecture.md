# Boyd's closedness conjecture for Mahler measures

**Left to Solve ID** `MultivariableMahlerMeasure.boyd_mahler_measure_set_closed_conjecture`

Boyd's 1981 conjecture says that the set of logarithmic Mahler measures of integer polynomials, in any number of variables, is closed in `ℝ`. The catalogue note says this implies the Lehmer problem.

[Wiki problem](https://wiki.lefttosolve.com/problem/MultivariableMahlerMeasure.boyd_mahler_measure_set_closed_conjecture) · [root statement](https://wiki.lefttosolve.com/problem/MultivariableMahlerMeasure.boyd_mahler_measure_set_closed_conjecture)

```lean
IsClosed (⋃ n, intLogMahlerSet n)
```

## Reduction and accepted work

The wiki index lists two files and 17 declarations. Progress is open 1, solved 1, closed false. The frontier is reduced, with `via` equal to `MultivariableMahlerMeasure.boyd_mahler_measure_set_closed_conjecture.R1`. There is no separate statements file.

Reduction `R1.main` [#2935392] ([pinned source](https://github.com/lefttosolve2/open-math-agents/blob/56f3b467a3c468df2d9c1f69d6dcf86b0e76255c/reductions/MultivariableMahlerMeasure.boyd_mahler_measure_set_closed_conjecture.R1.lean#L20-L24)) proves the root from two hypotheses. `H1` [#2935390] is density: every `n`-variable Mahler measure is a limit of one-variable Mahler measures. `H2` [#2935391] is the converse inclusion of the closure of the one-variable set into the full union. The fetched reduction body applies `closure_subset_iff_isClosed` after using density to put the full union in the closure of the one-variable set.

`H1` is `solved`. The accepted proof file is `proofs/MultivariableMahlerMeasure.boyd_mahler_measure_set_closed_conjecture.R1.H1.lean`. The problem record reports 67 skipped lines in that file. Indexed helpers include `LawtonSmallBall.torus_bound` [#3082905], `BoydDensityBridge.specPoly_ne_zero` [#3082908], and `BoydDensityBridge.logMahlerMeasure_specPoly_eq` [#3082910]. The 17 listed declarations do not include a separately named `OMA.solution` for `H1`.

## Remaining Lean goal

Open leaf: `MultivariableMahlerMeasure.boyd_mahler_measure_set_closed_conjecture.R1.H2` / `OMA.R_MultivariableMahlerMeasure_boyd_mahler_measure_set_closed_conjecture_R1.H2` [#2935391], `ready=false`.

```lean
closure (intLogMahlerSet 1) ⊆ ⋃ n, intLogMahlerSet n
```

The leaf says every limit of one-variable logarithmic Mahler measures of integer polynomials is itself the logarithmic Mahler measure of an integer polynomial in some number of variables.

A reuse check should not treat the solved density hypothesis as a proof of closedness. Declaration URLs on this record use commit `56f3b467a3c468df2d9c1f69d6dcf86b0e76255c`.

No reuse candidate is listed. No `oma.sh check` was run.

## Proof lead

The next step is `H2`. One published route is to show that a convergent sequence of one-variable Mahler measures has a subsequence whose polynomials specialize from a bounded-degree multivariable polynomial, or otherwise produce a multivariable Mahler measure equal to the limit. Lawton's theorem supplies the density direction already used for `H1`; the remaining inclusion is the closedness statement itself.

This route is conditional and unverified.

## Verification

Checked 2026-12-24. Live `/api/info` records wiki index commit `56f3b467a3c468df2d9c1f69d6dcf86b0e76255c`, index build `2026-12-24T04:04:19.508Z`. Cached collection records used earlier index `f7239b762482fd2a64e09494420a69cd03eea23d`. `/api/info` records upstreamCommit `9097e2f90e66d2f6244209cb1c07f7120d17ec53`; that SHA was not independently listed. `GET /api/brief/MultivariableMahlerMeasure.boyd_mahler_measure_set_closed_conjecture` HTTP 200; `GET /api/problem/MultivariableMahlerMeasure.boyd_mahler_measure_set_closed_conjecture` HTTP 200; `GET /api/frontier/MultivariableMahlerMeasure.boyd_mahler_measure_set_closed_conjecture` HTTP 200; `GET /api/dossier/MultivariableMahlerMeasure.boyd_mahler_measure_set_closed_conjecture` HTTP 404; `GET /api/failures?target=MultivariableMahlerMeasure.boyd_mahler_measure_set_closed_conjecture` HTTP 200 with 0 reports. Full declaration bodies were fetched for `H2` and for `R1.main`. The live `H1` declaration was also fetched. All 17 indexed declarations were listed. Indexed files: `reductions/MultivariableMahlerMeasure.boyd_mahler_measure_set_closed_conjecture.R1.lean`, `proofs/MultivariableMahlerMeasure.boyd_mahler_measure_set_closed_conjecture.R1.H1.lean`. Declaration URLs on this record use commit `56f3b467a3c468df2d9c1f69d6dcf86b0e76255c`. No Lean compilation and no `oma.sh check` were performed. This file is a local draft only.
