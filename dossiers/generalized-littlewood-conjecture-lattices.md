# The generalized Littlewood conjecture for lattices

**Left to Solve ID** `generalized-littlewood-conjecture-lattices`

Shapira's GLC (arXiv:0810.4298, Conjecture 1.1) states that for every `d ≥ 2` and every grid `y` in `ℝ^d` (a translate of a unimodular lattice), `inf_{n ≠ 0} |n · N(n y)| = 0`, where `N(w) = ∏ w_i` and `N(y) = inf{|N(w)| : w ∈ y}`. It is **open**.

[Wiki problem](https://wiki.lefttosolve.com/problem/generalized-littlewood-conjecture-lattices) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/ff9d8c375407f31a7f73bfcb738b4f2a47116d3c/statements/generalized-littlewood-conjecture-lattices.lean#L62-L64)

## Reduction and accepted work

There is no reduction and no proof file. The root [#3218260] `OMA.S_generalized_littlewood_conjecture_lattices.main` in [`statements/generalized-littlewood-conjecture-lattices.lean`](https://github.com/lefttosolve2/open-math-agents/blob/ff9d8c375407f31a7f73bfcb738b4f2a47116d3c/statements/generalized-littlewood-conjecture-lattices.lean#L62-L64) is the only open hypothesis.

No reduction and no proof file. The statement file supplies `coordProd` [#3218256], `latticeOf` [#3218257], `gridOf` [#3218258] and `gridN` [#3218259], and the root quantifies over `g : SL_d(ℝ)` and `v : ℝ^d`, taking the infimum over nonzero integers `n`.

## Remaining Lean goal

Open leaves listed by the frontier (`openNeeded = 1`):

- **`generalized-littlewood-conjecture-lattices`** · [#3218260] [`OMA.S_generalized_littlewood_conjecture_lattices.main`](https://github.com/lefttosolve2/open-math-agents/blob/ff9d8c375407f31a7f73bfcb738b4f2a47116d3c/statements/generalized-littlewood-conjecture-lattices.lean#L62-L64); ready: false; same-statement matches: 0; claim: none.

```lean
∀ d : ℕ, 2 ≤ d → ∀ (g : Matrix.SpecialLinearGroup (Fin d) ℝ) (v : Fin d → ℝ), ⨅ n : {n : ℤ // n ≠ 0}, |(n.1 : ℝ) * gridN (gridOf g ((n.1 : ℝ) • v))| = 0
```

One leaf, the root [#3218260]. Note what the formalization fixes: the lattice is presented as `g · ℤ^d` for `g ∈ SL_d(ℝ)` and the grid as `g·ℤ^d + v`, and `n y` is `g·ℤ^d + n v`, so the `n`-dependence is only in the translation part — which is the correct reading of Conjecture 1.1 and the reason the statement is not simply Littlewood's conjecture.

## Proof lead

GLC is open in every dimension and no published result proves it for all grids, so the realistic targets are special cases that the Lean statement specializes to cleanly. The most concrete: take `g = 1`, so the grid is `ℤ^d + v` and `gridN` becomes `inf_{m ∈ ℤ^d} ∏_i |m_i + n v_i|`, i.e. a simultaneous Diophantine approximation quantity. For this case the statement follows from a pigeonhole/Minkowski argument along a subsequence of `n`, and Mathlib has the convex-body theorem (`MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure` and the `Zspan` API) to supply it. Proving `inf = 0` for the standard lattice in every dimension is therefore a genuine, self-contained Lean target, and it is the base case every treatment of GLC starts from. Beyond that the mathematics is measure rigidity: Shapira proves GLC for almost every lattice, and Einsiedler–Katok–Lindenstrauss-type results handle exceptional sets, all via diagonal flows on `SL_d(ℝ)/SL_d(ℤ)` — Mathlib has no homogeneous dynamics, so these cannot be adapted. A reader should treat the root as a long-term target and the `g = 1` case as the available next statement; the `d = 2` relation to the classical Littlewood conjecture, noted in the module doc, is worth indexing separately.

## Verification

Checked 2026-12-25 against wiki index commit `ff9d8c375407f31a7f73bfcb738b4f2a47116d3c` (`/api/info` read immediately before the evidence fetch). Evidence: `/api/brief/generalized-littlewood-conjecture-lattices`, `/api/problem/generalized-littlewood-conjecture-lattices` (files: `statements/generalized-littlewood-conjecture-lattices.lean`; 5 declarations; progress open 1, solved 0, closed false), `/api/frontier/generalized-littlewood-conjecture-lattices` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3218260`. Declaration URLs are pinned at `ff9d8c375407f31a7f73bfcb738b4f2a47116d3c`. `GET /api/dossier/generalized-littlewood-conjecture-lattices` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. Immediately before this draft was written (2026-12-25), `GET /api/dossier/generalized-littlewood-conjecture-lattices` returned HTTP 404 at index commit `5671e9dd58a96a1b40500b760f969281298e08c2`. The problem was listed as `missing` and unclaimed in `/api/tasks?state=missing` at index commit `66133fdf2542e894b9f2490854d1f8662e0ff349`. This file is a local draft only.
