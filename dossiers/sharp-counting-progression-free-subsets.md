# Sharp counting of progression-free subsets at every interval length

**Left to Solve ID** `sharp-counting-progression-free-subsets`

Let `I_k(n)` count subsets of `{1, …, n}` with no nonconstant `k`-term arithmetic progression, and let `r_k(n)` be the maximum size of such a subset. The Cameron–Erdős question asks whether `log₂(I_k(n)) / r_k(n)` tends to 1 as `n` runs through all positive integers, for each fixed `k ≥ 3`. The indexed Lean statement is that full-sequence limit.

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/56f3b467a3c468df2d9c1f69d6dcf86b0e76255c/statements/sharp-counting-progression-free-subsets.lean#L36-L40) · [Wiki problem](https://wiki.lefttosolve.com/problem/sharp-counting-progression-free-subsets)

## Reduction and accepted work

The wiki index lists only `statements/sharp-counting-progression-free-subsets.lean`. There is no reduction file and no accepted proof. Progress is open 1, solved 0, closed false.

The module documentation cites Morris–Ortega–Rué, arXiv:2607.17746, Sections 1 and 7. The Lean functions are `count k n` and `maxSize k n`. The limit is taken as `n → ∞` through all natural numbers.

The frontier cheapest path is `via=[]` with `openNeeded=1`, `ready=0`, `reduced=False`, `settled=False`. The single open leaf is the root.

The wiki declaration URLs for this problem are pinned to commit `56f3b467a3c468df2d9c1f69d6dcf86b0e76255c`.

## Remaining Lean goal

The only open leaf is node `sharp-counting-progression-free-subsets`, declaration `OMA.S_sharp_counting_progression_free_subsets.main` [#2789908], status `open`.

```lean
∀ k : ℕ, 3 ≤ k → Filter.Tendsto (fun n : ℕ => (Real.log (count k n : ℝ) / Real.log 2) / (maxSize k n : ℝ)) Filter.atTop (nhds (1 : ℝ))
```

No reuse candidate is marked ready.

## Proof lead

A concrete next step is to formalize a container theorem for `k`-term progression-free sets, then compare the number of such sets with `2^{r_k(n)}`. The Lean bridge is to define `count` and `maxSize` as in the statement file, prove the elementary lower bound `count k n ≥ 2^{maxSize k n}`, and then prove the matching upper bound `count k n ≤ 2^{(1+o(1)) maxSize k n}` from the container argument.

A second route is to adapt the Cameron–Erdős argument for sum-free sets, which already gives a sharp count in the 3-term-free setting for certain configurations. Both routes are unverified in Lean. This draft did not download the arXiv source.

## Verification

Checked 2026-12-23. Wiki `/api/info` index commit `f7239b762482fd2a64e09494420a69cd03eea23d`, index build `2026-12-24T02:52:21.687Z`. Declaration URLs returned by the wiki for this problem are pinned to `56f3b467a3c468df2d9c1f69d6dcf86b0e76255c`. Evidence used: brief, problem, frontier, dossier HTTP 404, failures HTTP 200 with 0 reports, and the pinned statement declaration [#2789908]. Indexed files: `statements/sharp-counting-progression-free-subsets.lean` only. Full upstream `main` sources were not downloaded; the pinned wiki declaration and module documentation were used. No Lean compilation and no `oma.sh check` were performed. This file is a local draft only.
