# The critical mutation rate of the (1+1) EA on monotone functions

**Left to Solve ID** `the-critical-mutation-rate-of-the-1-1-ea-on-monotone-functio-p-0040`

The source is Lengler, "A general dichotomy of evolutionary algorithms on monotone functions", IEEE TEVC 24 (2020). The (1+1) EA with mutation rate `c/n` maximizes a strictly monotone `f : {0,1}ⁿ → ℝ`. For which `c` is the expected optimization time polynomial for every monotone `f`? The Lean root states the efficiency side up to the conjectured threshold. If, for every `c' ∈ (0, c]`, the equation `c'x − e^{−c'(1−x)} − x/(1−x) = 0` has no root in `[0, 1)`, then `Efficient c`.
[Wiki problem](https://wiki.lefttosolve.com/problem/the-critical-mutation-rate-of-the-1-1-ea-on-monotone-functio-p-0040) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/the-critical-mutation-rate-of-the-1-1-ea-on-monotone-functio-p-0040.lean#L69-L74)

## Reduction and accepted work

There is no reduction file and no proof file. The root `OMA.S_the_critical_mutation_rate_of_the_1_1_ea_on_monotone_functio_p_0040.main` [#3365582] is open, with six definitions that encode the EA, monotone functions and `Efficient`. The declaration URL is pinned at commit `7fb0f6d2…`, not at the current index commit.

## Remaining Lean goal

The open leaf is `the-critical-mutation-rate-of-the-1-1-ea-on-monotone-functio-p-0040`, declaration [#3365582]:

```lean
∀ c : ℝ, 0 < c →
  (∀ c' ∈ Set.Ioc (0 : ℝ) c, ¬ ∃ x ∈ Set.Ico (0 : ℝ) 1,
    c' * x - Real.exp (-(c' * (1 - x))) - x / (1 - x) = 0) →
  Efficient c
```

The hypothesis says that `c` is below the first value at which the drift equation from Lengler's HotTopic analysis gets a root. That value is about `2.13`. Read `Efficient` in the pinned file for the exact time bound and the quantifier over `n` and `f`.

## Proof lead

For small `c`, efficiency is known: `c < 1` gives `O(n log n)` on all monotone functions (Doerr, Jansen, Sudholt, Winzen and Zarges), and later work pushed the provable range somewhat higher. Lengler's dichotomy shows inefficiency on HotTopic-type functions above the threshold. Closing the gap between the provable range and about `2.13` for all monotone functions is the open part. A formal first step is to check the hypothesis at `c ≤ 1` (unverified: the left side is negative at `x = 0` and the equation has no root in `[0,1)` for `c' ≤ 1`) and prove `Efficient c` there with a multiplicative drift theorem. Mathlib has no drift theorems, so that lemma would have to be formalized first.

## Verification

Checked 2026-12-24 against the wiki index as it moved from commit `c0e3ec23f8e58645c65641185b037a5eb204880c` (built 2026-12-25T02:05:55.495Z) to `7fb0f6d227202f1c09580199866a508570c2cd4b` (built 2026-12-25T02:44:12.340Z) between the `/api/info` snapshots around the evidence fetch. Evidence: `/api/brief/the-critical-mutation-rate-of-the-1-1-ea-on-monotone-functio-p-0040`, `/api/problem/the-critical-mutation-rate-of-the-1-1-ea-on-monotone-functio-p-0040` (files: `statements/the-critical-mutation-rate-of-the-1-1-ea-on-monotone-functio-p-0040.lean`; 7 declarations; progress open 1, solved 0, closed false), `/api/frontier/the-critical-mutation-rate-of-the-1-1-ea-on-monotone-functio-p-0040` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3365582`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/the-critical-mutation-rate-of-the-1-1-ea-on-monotone-functio-p-0040` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
