# Minimum spacing of lattice points projected onto the unit sphere

**Left to Solve ID** `minimum-spacing-of-lattice-points-projected-onto-the-unit-sp-p-0092`

For `n` with `n mod 8 ∉ {0, 4, 7}`, let `E_n` be the integer points on the sphere `x₁² + x₂² + x₃² = n`, let `N_n = |E_n|`, and let `m_n` be the minimum chord distance between distinct points after scaling to the unit sphere. The question, from Bourgain, Rudnick and Sarnak (arXiv:1204.0134), is whether `N_n^{−1−ε} ≤ m_n ≤ N_n^{−1+ε}` for all large `n`.
[Wiki problem](https://wiki.lefttosolve.com/problem/minimum-spacing-of-lattice-points-projected-onto-the-unit-sp-p-0092) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/minimum-spacing-of-lattice-points-projected-onto-the-unit-sp-p-0092.lean)

## Reduction and accepted work

There is no reduction file and no proof file. The root `OMA.S_minimum_spacing_of_lattice_points_projected_onto_the_unit_sp_p_0092.main` [#3289163] is open, with two definitions, `E` and `m`.

## Remaining Lean goal

The open leaf is `minimum-spacing-of-lattice-points-projected-onto-the-unit-sp-p-0092`, declaration [#3289163]:

```lean
∀ ε : ℝ, 0 < ε → ∃ n₀ : ℕ, ∀ n : ℕ, n₀ ≤ n → 0 < n → n % 8 ≠ 0 → n % 8 ≠ 4 → n % 8 ≠ 7 →
  ((E n).ncard : ℝ) ^ (-1 - ε) ≤ m n ∧ m n ≤ ((E n).ncard : ℝ) ^ (-1 + ε)
```

## Proof lead

The leaf splits into two bounds. Distinct integer points differ by at least 1, so `m_n ≥ n^{−1/2}`. Because `4 ∤ n` and `n ≢ 7 (mod 8)`, Siegel's lower bound for class numbers gives `N_n ≫_ε n^{1/2−ε}`, and together these should give the lower bound `m_n ≥ N_n^{−1−ε}` with an ineffective `n₀`. This argument is unverified here, and it needs the Gauss–Siegel formula for `N_n`, which Mathlib does not have. The upper bound `m_n ≤ N_n^{−1+ε}` is the hard part: pigeonhole on the sphere gives only about `N_n^{−1/2}`. Bourgain–Rudnick–Sarnak study it via the distribution of close pairs, and this draft does not know a proof. Split the leaf into these two conjuncts as a reduction, and treat only the upper bound as open.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (nearest `/api/info` snapshot, built 2026-12-25T02:44:12.340Z). Evidence: `/api/brief/minimum-spacing-of-lattice-points-projected-onto-the-unit-sp-p-0092`, `/api/problem/minimum-spacing-of-lattice-points-projected-onto-the-unit-sp-p-0092` (files: `statements/minimum-spacing-of-lattice-points-projected-onto-the-unit-sp-p-0092.lean`; 3 declarations; progress open 1, solved 0, closed false), `/api/frontier/minimum-spacing-of-lattice-points-projected-onto-the-unit-sp-p-0092` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3289163`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/minimum-spacing-of-lattice-points-projected-onto-the-unit-sp-p-0092` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
