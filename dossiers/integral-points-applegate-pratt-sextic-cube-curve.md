# The integral points of `c^3 = 54x^6 - 108x^5 + 126x^4 - 107x^3 + 60x^2 - 24x + 8`

**Left to Solve ID** `integral-points-applegate-pratt-sextic-cube-curve`

Applegate and Pratt ask whether the only integer solution of `c³ = f(x)`, where `f` is the displayed sextic, is `(x, c) = (0, 2)`. The indexed Lean statement is that uniqueness claim for all integers `x` and `c`.

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/3d785b59e5a4c47d7367f0f2351f300bf340549e/statements/integral-points-applegate-pratt-sextic-cube-curve.lean#L44-L45) · [Wiki problem](https://wiki.lefttosolve.com/problem/integral-points-applegate-pratt-sextic-cube-curve)

## Reduction and accepted work

The wiki index lists only `statements/integral-points-applegate-pratt-sextic-cube-curve.lean`. There is no reduction file and no accepted proof. Progress is open 1, solved 0, closed false.

The module documentation cites arXiv:2609.20505, Section 5. The sextic arises from the question whether `t³ + a³ − (t − 2)³` can be a cube along the one-parameter family (5.2). The expected answer is that `(0, 2)` is the only integral point. The reverse implication of `main` is the evaluation `f(0) = 8 = 2³`. A disproof of `main` is exactly another integral point. Negative `x` and `c` are included.

The frontier cheapest path is `via=[]` with `openNeeded=1`, `ready=0`, `reduced=False`, `settled=False`. The single open leaf is the root.

The wiki declaration URLs for this problem are pinned to commit `3d785b59e5a4c47d7367f0f2351f300bf340549e`.

## Remaining Lean goal

The only open leaf is node `integral-points-applegate-pratt-sextic-cube-curve`, declaration `OMA.S_integral_points_applegate_pratt_sextic_cube_curve.main` [#3209262], status `open`.

```lean
∀ x c : ℤ, c ^ 3 = f x ↔ x = 0 ∧ c = 2
```

No reuse candidate is marked ready.

## Proof lead

A concrete next step is a descent or Baker bound for the superelliptic equation `c³ = f(x)`. First factor or transform `f` and search for a genus computation or a covering collection of elliptic curves; then bound integral points by linear forms in logarithms, or by a Mordell–Weil sieve on those covers. Any computational search should report the tested range of `|x|` and whether Lean checked the search.

A second route is a local obstruction: for each residue class of `x` modulo a small set of primes, test whether `f(x)` can be a cube. This draft did not run such a search, so no tested range is claimed.

Both routes are unverified in Lean. The reverse implication `f(0) = 8` is elementary and is not the open content.

## Verification

Checked 2026-12-23. Wiki `/api/info` index commit `f7239b762482fd2a64e09494420a69cd03eea23d`, index build `2026-12-24T02:52:21.687Z`. Declaration URLs returned by the wiki for this problem are pinned to `3d785b59e5a4c47d7367f0f2351f300bf340549e`. Evidence used: brief, problem, frontier, dossier HTTP 404, failures HTTP 200 with 0 reports, and the pinned statement declaration [#3209262]. Indexed files: `statements/integral-points-applegate-pratt-sextic-cube-curve.lean` only. Full upstream `main` sources were not downloaded; the pinned wiki declaration and module documentation were used. No Lean compilation and no `oma.sh check` were performed. This file is a local draft only.
