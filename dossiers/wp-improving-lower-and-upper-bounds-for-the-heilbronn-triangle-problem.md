# Improving lower and upper bounds for the Heilbronn triangle problem

**Left to Solve ID** `wp-improving-lower-and-upper-bounds-for-the-heilbronn-triangle-problem`

The Heilbronn triangle problem asks how to place `n` points in a planar region so that the smallest triangle spanned by three of the points is as large as possible. For a region `D`, `Delta_D(n)` is the largest achievable value of that smallest triangle area. Heilbronn conjectured `Delta(n) = O(1 / n ^ 2)`; Komlos, Pintz and Szemeredi disproved this in 1982, and the asymptotic growth rate of `Delta(n)` remains unknown.

Root statement:

```lean
(∃ c : ℝ, 0 < c ∧ ∀ᶠ n : ℕ in Filter.atTop, c * Real.log (n : ℝ) / (n : ℝ) ^ 2 ≤ delta n) ∧ (∀ ε : ℝ, 0 < ε → ∃ C : ℝ, 0 < C ∧ ∀ᶠ n : ℕ in Filter.atTop, delta n ≤ C / (n : ℝ) ^ (7 / 6 - ε))
```

The root declaration `OMA.S_wp_improving_lower_and_upper_bounds_for_the_heilbronn_triangle_problem.main` has status `open` and is not treated as proved. [#1312626]
[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/statements/wp-improving-lower-and-upper-bounds-for-the-heilbronn-triangle-problem.lean#L54-L59) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-improving-lower-and-upper-bounds-for-the-heilbronn-triangle-problem)

## Reduction and accepted work

The checked frontier lists no intermediate reduction. The open goal is the root declaration itself. No accepted proof file is treated as closing that goal.

## Remaining Lean goal

Open leaves on the cheapest frontier path (1). Frontier openNeeded=1, ready=0, reduced=False, settled=False, progress={'open': 1, 'solved': 0, 'closed': False}. `ready` is the wiki reuse flag, not a checked proof.

- `wp-improving-lower-and-upper-bounds-for-the-heilbronn-triangle-problem` · `OMA.S_wp_improving_lower_and_upper_bounds_for_the_heilbronn_triangle_problem.main` · [#1312626] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/statements/wp-improving-lower-and-upper-bounds-for-the-heilbronn-triangle-problem.lean#L54-L59)
  File `statements/wp-improving-lower-and-upper-bounds-for-the-heilbronn-triangle-problem.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
(∃ c : ℝ, 0 < c ∧ ∀ᶠ n : ℕ in Filter.atTop, c * Real.log (n : ℝ) / (n : ℝ) ^ 2 ≤ delta n) ∧ (∀ ε : ℝ, 0 < ε → ∃ C : ℝ, 0 < C ∧ ∀ᶠ n : ℕ in Filter.atTop, delta n ≤ C / (n : ℝ) ^ (7 / 6 - ε))
```

The root declaration `OMA.S_wp_improving_lower_and_upper_bounds_for_the_heilbronn_triangle_problem.main` has status `open` and is not treated as proved. [#1312626]

## Proof lead

Address `wp-improving-lower-and-upper-bounds-for-the-heilbronn-triangle-problem` (`OMA.S_wp_improving_lower_and_upper_bounds_for_the_heilbronn_triangle_problem.main`) first. The exact goal is `(∃ c : ℝ, 0 < c ∧ ∀ᶠ n : ℕ in Filter.atTop, c * Real.log (n : ℝ) / (n : ℝ) ^ 2 ≤ delta n) ∧ (∀ ε : ℝ, 0 < ε → ∃ C : ℝ, 0 < C ∧ ∀ᶠ n : ℕ in Filter.atTop, delta n ≤ C / (n : ℝ) ^ (7 / 6 - ε))`. Prove that statement without changing a binder, a bound, or a definition named in it. The statement names `c`, `n`, `Filter.atTop`, `Real.log`, `delta`, `C`. The frontier lists no intermediate reduction, so this leaf is the root goal. `wp-improving-lower-and-upper-bounds-for-the-heilbronn-triangle-problem` has ready=false. No reuse proof was compared, and `oma.sh check` was not run. This lead is conditional on the indexed frontier and was not Lean-checked.

The failure index for target `wp-improving-lower-and-upper-bounds-for-the-heilbronn-triangle-problem` returned no reports.

`wp-improving-lower-and-upper-bounds-for-the-heilbronn-triangle-problem` has ready=false, so no suggested reuse proof was available to compare.

## Verification

Checked 2026-12-09 against wiki index `6b0658b70e2ecb29d81e8b29ceff156f30b508ba`. Upstream revision recorded by `/api/info` is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. A full upstream checkout was not used. Root proof path `proofs/wp-improving-lower-and-upper-bounds-for-the-heilbronn-triangle-problem.lean` was checked on the wiki file list (1 of 1 files returned) and by HTTP status against raw GitHub at that upstream revision: HTTP 404. Leaf proof paths checked: proofs/wp-improving-lower-and-upper-bounds-for-the-heilbronn-triangle-problem.lean. Present in the wiki file list: none. GitHub statuses: proofs/wp-improving-lower-and-upper-bounds-for-the-heilbronn-triangle-problem.lean HTTP 404.
The dossier endpoint returned no public dossier. Declaration paging covered the fetched pages. Pending submissions and desk availability were not checked. The proof lead was not Lean-checked and `oma.sh check` was not run.
[Wiki record](https://wiki.lefttosolve.com/api/problem/wp-improving-lower-and-upper-bounds-for-the-heilbronn-triangle-problem)
