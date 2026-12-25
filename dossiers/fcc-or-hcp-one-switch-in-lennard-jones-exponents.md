# One switch between fcc and hcp in Lennard-Jones lattice sums

**Left to Solve ID** `fcc-or-hcp-one-switch-in-lennard-jones-exponents`

Let `Zf(s)` and `Zh(s)` be the lattice sums of `|p|^(−s)` over the nonzero points of fcc and of ideal hcp, with nearest-neighbour distance 1. Both converge for `s > 3`. Does `g(s) = log(Zh(s)/Zf(s))/s` have a single peak on `(3, ∞)`, increasing up to some `m₀` and decreasing after it? The accepted proof says yes.
[Wiki problem](https://wiki.lefttosolve.com/problem/fcc-or-hcp-one-switch-in-lennard-jones-exponents) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/c0e3ec23f8e58645c65641185b037a5eb204880c/statements/fcc-or-hcp-one-switch-in-lennard-jones-exponents.lean) · [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/c0e3ec23f8e58645c65641185b037a5eb204880c/proofs/fcc-or-hcp-one-switch-in-lennard-jones-exponents.lean#L2575-L2575)

## Reduction and accepted work

There is no reduction file. The root `OMA.S_fcc_or_hcp_one_switch_in_lennard_jones_exponents.main` [#3331897] is solved by `OMA.solution` [#3328522] (`FccHcp.main_proof`). The proof outline in the file goes as follows. Both structures are stacks of triangular layers (`layer`, `qF_hasSum`, `q0_hasSum`, `q1_hasSum`). This expresses `H t − F t` through the triangular theta series `P 0 t` and `P (1/3) t` and the one-dimensional sum `T x = ∑ e^{−xk²}`, and the Mellin transform then gives `Zh − Zf`. The brief lists 34 related lemmas, the problem has 35 proved declarations, and the wiki reports 82 skipped declarations.

## Remaining Lean goal

There is no open leaf. The frontier reports `openNeeded 0` and `settled true`. The solved statement is `∃ m₀ > 3, StrictMonoOn g (Ioc 3 m₀) ∧ StrictAntiOn g (Ici m₀)`. The value of `m₀` is not pinned.

## Proof lead

The root is closed. A useful extension would be an explicit enclosure for `m₀`. Comparing it with the Lennard-Jones exponents `6` and `12` tells which structure wins in each regime. The proof's theta-series decomposition should give such an enclosure with interval arithmetic, but this draft did not check whether `main_proof` already yields one.

## Verification

Checked 2026-12-24 against the wiki index as it moved from commit `c0e3ec23f8e58645c65641185b037a5eb204880c` (built 2026-12-25T02:05:55.495Z) to `7fb0f6d227202f1c09580199866a508570c2cd4b` (built 2026-12-25T02:44:12.340Z) between the `/api/info` snapshots around the evidence fetch. Evidence: `/api/brief/fcc-or-hcp-one-switch-in-lennard-jones-exponents`, `/api/problem/fcc-or-hcp-one-switch-in-lennard-jones-exponents` (files: `statements/fcc-or-hcp-one-switch-in-lennard-jones-exponents.lean`, `proofs/fcc-or-hcp-one-switch-in-lennard-jones-exponents.lean`; 56 declarations; progress open 0, solved 1, closed true), `/api/frontier/fcc-or-hcp-one-switch-in-lennard-jones-exponents` (openNeeded 0, settled true, disproved false), declaration paging (56 records), and declaration records `/api/decl/3331897`, `/api/decl/3328522`. Declaration URLs are pinned at `c0e3ec23f8e58645c65641185b037a5eb204880c`. `GET /api/dossier/fcc-or-hcp-one-switch-in-lennard-jones-exponents` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
