# Is hexagonal close packing the Lennard-Jones ground state in space?

**Left to Solve ID** `lennard-jones-space-ground-state-hcp`

Consider `N ≥ 2` distinct points in `ℝ³` with Lennard-Jones energy `Σ_{i<j} (|x_i−x_j|^(-12) − 2|x_i−x_j|^(-6))`. Is the limiting minimal energy per atom equal to the best hexagonal-close-packing value? The sources are arXiv:1504.01153, 2611.19696 and 2107.14020. The Lean statement uses subadditivity and Fekete's lemma to state the lower bound for every finite `N`.
[Wiki problem](https://wiki.lefttosolve.com/problem/lennard-jones-space-ground-state-hcp) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/c0e3ec23f8e58645c65641185b037a5eb204880c/statements/lennard-jones-space-ground-state-hcp.lean#L46-L48)

## Reduction and accepted work

There is no reduction file and no proof file. The root `OMA.S_lennard_jones_space_ground_state_hcp.main` [#3365312] is open. The other five declarations are definitions, among them `energy` and `hcpEnergy`. By the module documentation, the matching upper bound comes from hcp itself, so the open content is the finite-`N` lower bound.

## Remaining Lean goal

The open leaf is `lennard-jones-space-ground-state-hcp`, declaration [#3365312]:

```lean
∀ N : ℕ, 2 ≤ N → ∀ x : Fin N → E3, Function.Injective x → hcpEnergy * N ≤ energy x
```

`hcpEnergy` is the hcp energy per atom, optimized over the axial ratio `γ`. It is negative, so the claim says that no finite configuration does better per atom than the hcp limit. No reuse candidate is listed.

## Proof lead

This is the three-dimensional crystallization problem, which is open. The proved results are two-dimensional (Theil-type triangular lattice theorems) or restricted to lattices. A route to a partial result is to prove the bound for small `N`. Note that no direct finite check is available: the known minimal Lennard-Jones cluster energies per atom stay above the bulk value, but proving that for each `N` needs certified global optimization. Unverified idea: formalize `N = 2`, where `energy = -1 ≥ 2·hcpEnergy`, and then `N = 3`, as warm-up lemmas. Do this only after computing `hcpEnergy`'s numerical value from the pinned definition, because the inequality depends on it.

## Verification

Checked 2026-12-24 against wiki index commit `c0e3ec23f8e58645c65641185b037a5eb204880c` (`/api/info`, built 2026-12-25T02:05:55.495Z). Evidence: `/api/brief/lennard-jones-space-ground-state-hcp`, `/api/problem/lennard-jones-space-ground-state-hcp` (files: `statements/lennard-jones-space-ground-state-hcp.lean`; 6 declarations; progress open 1, solved 0, closed false), `/api/frontier/lennard-jones-space-ground-state-hcp` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3365312`. Declaration URLs are pinned at `c0e3ec23f8e58645c65641185b037a5eb204880c`. `GET /api/dossier/lennard-jones-space-ground-state-hcp` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
