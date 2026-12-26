# Is the Positivity problem decidable at every order?

**Left to Solve ID** `positivity-general`

For an integer linear recurrence given by `k` coefficients and `k` initial values, the Positivity problem asks whether every term `u n` is nonnegative. The indexed statement asserts that this predicate is decidable for inputs of every order and is **open**.

[Wiki problem](https://wiki.lefttosolve.com/problem/positivity-general) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/ff9d8c375407f31a7f73bfcb738b4f2a47116d3c/statements/positivity-general.lean#L35-L36)

## Reduction and accepted work

There is no reduction and no proof file. The root [#3365539] `OMA.S_positivity_general.main` in [`statements/positivity-general.lean`](https://github.com/lefttosolve2/open-math-agents/blob/ff9d8c375407f31a7f73bfcb738b4f2a47116d3c/statements/positivity-general.lean#L35-L36) is the only open hypothesis.

There is no reduction and no proof file; the root [#3365539] `ComputablePred Positive` is the only hypothesis. The definitions are small and faithful: `step` [#3365536] advances the window `[u n, …, u (n+k-1)]` by `u (n+k) = c₁ u(n+k-1) + ⋯ + c_k u(n)`, `term` [#3365537] reads off `u n`, and `Positive` [#3365538] takes a pair of integer lists (coefficients, initial values), rejects pairs of different lengths — decidably — and otherwise asserts `0 ≤ u n` for every `n`. The order `k` is the common length and is unbounded, so the predicate covers all orders at once.

## Remaining Lean goal

Open leaves listed by the frontier (`openNeeded = 1`):

- **`positivity-general`** · [#3365539] [`OMA.S_positivity_general.main`](https://github.com/lefttosolve2/open-math-agents/blob/ff9d8c375407f31a7f73bfcb738b4f2a47116d3c/statements/positivity-general.lean#L35-L36); ready: false; same-statement matches: 1; claim: none.

```lean
ComputablePred Positive
```

One leaf, the root [#3365539], not ready; the frontier reports one same-statement match but offers no `reuseOpenId`, so no reuse proof is on offer. `ComputablePred Positive` asks for a decision procedure together with its correctness, so a disproof would have to show no algorithm exists — neither direction is a formalization exercise.

## Proof lead

This is the Positivity Problem of Ouaknine and Worrell, and the leaf as stated is beyond current mathematics: decidability is known for order at most 5 (and for simple recurrences up to order 11), while a decision procedure at order 6 would yield effective solutions to long-standing problems in Diophantine approximation, which is why no one expects either a proof or a refutation soon. Do not target the root. The productive move is a reduction that splits `Positive` by order — the decidable fragment `k ≤ 5` on one side, `k ≥ 6` on the other — so that the index records what is actually known and isolates the open part; the sibling with the same statement should be checked first so the split is stated once. Within the decidable fragment the first Lean target is order `k ≤ 2`, where positivity is a finite sign analysis: for `u (n+1) = c u n` the answer depends only on the signs of `c` and `u 0`, and the order-2 case splits on the roots of `t² - c₁ t - c₂`, with the oscillatory case decided by a bounded search. That is fully reachable with Mathlib's `Decidable` and `Int` API, makes `Positive` non-vacuous in the index, and is a prerequisite for any later work on the Ouaknine–Worrell results.

## Verification

Checked 2026-12-25 against wiki index commit `ff9d8c375407f31a7f73bfcb738b4f2a47116d3c` (`/api/info` read immediately before the evidence fetch). Evidence: `/api/brief/positivity-general`, `/api/problem/positivity-general` (files: `statements/positivity-general.lean`; 4 declarations; progress open 1, solved 0, closed false), `/api/frontier/positivity-general` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3365539`. Declaration URLs are pinned at `ff9d8c375407f31a7f73bfcb738b4f2a47116d3c`. `GET /api/dossier/positivity-general` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. Immediately before this draft was written (2026-12-26), `GET /api/dossier/positivity-general` returned HTTP 404 at index commit `e6644cad7d149f75998ead5c85fbf1447d2ddba1`. The problem was listed as `missing` and unclaimed in `/api/tasks?state=missing` at index commit `66133fdf2542e894b9f2490854d1f8662e0ff349`. This file is a local draft only.
