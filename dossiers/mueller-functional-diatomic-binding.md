# Do two neutral atoms always bind in Müller density-matrix theory?

**Left to Solve ID** `mueller-functional-diatomic-binding`

The source is Frank, Lieb, Seiringer and Siedentop (arXiv:0705.1587). For the Müller (Buijse–Baerends) functional `E_V(γ)` on one-particle density matrices with spin, the conjecture is that two neutral atoms of charges `Z₁, Z₂` always bind. That is, at some distance `R > 0`, the molecular ground energy with `N = Z₁ + Z₂` electrons, plus the nuclear repulsion `Z₁Z₂/R`, is strictly below the best split `min (E_{Z₁}(N₁) + E_{Z₂}(N₂))` over real `N₁ + N₂ = N`.
[Wiki problem](https://wiki.lefttosolve.com/problem/mueller-functional-diatomic-binding) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/mueller-functional-diatomic-binding.lean)

## Reduction and accepted work

There is no reduction file and no proof file. The root `OMA.S_mueller_functional_diatomic_binding.main` [#3417713] is open, with 15 definitions. States are encoded by the integral kernel `K` of `γ^{1/2}` (`IsState K N`). The definitions also include the Coulomb terms, `groundEnergy`, `moleculePotential` and `splitEnergy`.

## Remaining Lean goal

The open leaf is `mueller-functional-diatomic-binding`, declaration [#3417713]:

```lean
∀ Z₁ Z₂ : ℕ, 1 ≤ Z₁ → 1 ≤ Z₂ → ∃ R : ℝ, 0 < R ∧
  groundEnergy (moleculePotential Z₁ Z₂ R) (Z₁ + Z₂) + (Z₁ : ℝ) * Z₂ / R < splitEnergy Z₁ Z₂ (Z₁ + Z₂)
```

The split minimum is over real electron numbers, so a fractional charge transfer between the atoms is allowed on the right-hand side.

## Proof lead

The source paper proves several properties of the Müller functional, including convexity in `γ`, as recalled here. Convexity makes the ground-state problem better behaved than Hartree–Fock. A trial-state argument is the natural route to binding: take the optimizers of the two atoms, translate them to distance `R`, form `γ = γ₁ + γ₂` (allowed if `γ ≤ 1` is kept, which needs near-orthogonality), and show that the interaction energy is negative at large `R`. That requires the exchange term of the cross part to beat the multipole terms, as in van der Waals-type estimates, and it is unverified. Charge transfer to real `N₁, N₂` makes the right-hand side smaller and the task harder. Mathlib has no unbounded-operator trace theory, so the formal route is long. First establish that the pinned `IsState` matches the source's conditions.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (nearest `/api/info` snapshot, built 2026-12-25T02:44:12.340Z). Evidence: `/api/brief/mueller-functional-diatomic-binding`, `/api/problem/mueller-functional-diatomic-binding` (files: `statements/mueller-functional-diatomic-binding.lean`; 16 declarations; progress open 1, solved 0, closed false), `/api/frontier/mueller-functional-diatomic-binding` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3417713`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/mueller-functional-diatomic-binding` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
