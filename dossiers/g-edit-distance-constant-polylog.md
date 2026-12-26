# Constant-factor approximation of edit distance in O(n polylog n) time

**Left to Solve ID** `g-edit-distance-constant-polylog`

Can the edit distance of two strings be approximated within a constant factor in time `O(n polylog n)` on a randomized word RAM? The best known algorithms achieve a constant factor in time `n^{1+ε}` for every fixed `ε > 0` (Andoni–Nosatzki, FOCS 2020, building on Chakraborty–Das–Goldenberg–Koucký–Saks, J. ACM 2020). The problem is **open**.
[Wiki problem](https://wiki.lefttosolve.com/problem/g-edit-distance-constant-polylog) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/26deebcc0038f035ba0376359450fa83436b683e/statements/g-edit-distance-constant-polylog.lean#L136-L140) · [Problem source](https://lefttosolve.com/cs/p/g-edit-distance-constant-polylog)

## Reduction and accepted work

There is no reduction and no proof file. The root `OMA.S_g_edit_distance_constant_polylog.main` [#3365189] is the only hypothesis. The file defines its own machine model:
- instructions, `Program` and `step`/`run` [#3365179]–[#3365183]: a word RAM;
- `encode` [#3365187]: the input is the word list `n, m, x, y`;
- `ED` [#3365186]: the standard insert/delete/substitute recursion;
- `ApproxWithin` [#3365188]: the output criterion.

## Remaining Lean goal

Open leaf: **`g-edit-distance-constant-polylog`**, declaration `OMA.S_g_edit_distance_constant_polylog.main` [#3365189]:

`∃ (p : Program) (B c k : ℕ) (C : ℝ), 1 ≤ B ∧ 1 ≤ c ∧ ∀ x y, (letters < 2^{B·⌈log₂(N+2)⌉}) → ApproxWithin p (B·⌈log₂(N+2)⌉) (encode x y) ⌊C·N·⌈log₂(N+2)⌉^k⌋₊ (ED x y) c`

where `N = (encode x y).length`. `ApproxWithin p w inp t d c` requires the program to halt within `t` steps on **every** coin sequence of length `t`, read through `coinsOf` [#3365185]. At least a `2/3` fraction of those sequences must output `z` with `d ≤ z ≤ c·d`. The approximation is one-sided: the output never underestimates. When `ED = 0` the output must be exactly `0` with probability `2/3`. The word size is `Θ(log N)` and letters must fit in one word.

## Proof lead

This is a major open problem, and no proof route is known. Realistic contributions:
1. **Exact edge cases in the model.** Under SETH, exact edit distance needs `n^{2−o(1)}` time (Backurs–Indyk, STOC 2015). So any solution must be genuinely approximate. The `ED = 0` case already forces exact equality testing within the budget, which is easy in linear time by word comparison.
2. **Formalize a weaker known result in this model** as infrastructure. For example, a deterministic `O(n + d²)`-time exact algorithm (Landau–Vishkin style) combined with doubling on `d` gives exact `ED` in near-linear time when `ED ≤ √n polylog n`. Composed with a cheap distinguisher for large `ED`, that could settle restricted inputs. Every step here is unverified.
3. **A conditional route.** Andoni–Nosatzki's `n^{1+ε}` algorithm uses recursion depth `O(1/ε)`. A polylog bound would need constant approximation preserved through `Θ(log n / log log n)` levels, and the approximation factor in their analysis compounds per level. Identify exactly which lemma loses the constant before attempting a formalization.

## Verification

Frontier rechecked 2026-12-25 at wiki index commit `66133fdf2542e894b9f2490854d1f8662e0ff349`; it matched the cached evidence. The brief, problem and declaration records below come from the earlier cached fetch (Dec 24–25) and were not refetched. Evidence: `/api/brief/g-edit-distance-constant-polylog`, `/api/problem/g-edit-distance-constant-polylog` (files: `statements/g-edit-distance-constant-polylog.lean`; 13 declarations; progress open 1, solved 0, closed false), `/api/frontier/g-edit-distance-constant-polylog` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3365189`. Declaration URLs are pinned at `26deebcc0038f035ba0376359450fa83436b683e`. `GET /api/dossier/g-edit-distance-constant-polylog` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. Immediately before this draft was written (2026-12-25), `GET /api/dossier/g-edit-distance-constant-polylog` returned HTTP 404 at index commit `8fdeed13c18ff8917a8e133814a844100a15e721`. The problem was listed as `missing` and unclaimed in `/api/tasks?state=missing` at index commit `66133fdf2542e894b9f2490854d1f8662e0ff349`. This file is a local draft only.
