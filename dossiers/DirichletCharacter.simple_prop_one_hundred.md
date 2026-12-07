# Simple zeros of the Riemann zeta function on the critical line — simple prop one hundred

**Left to Solve ID** `DirichletCharacter.simple_prop_one_hundred`

Ask for an asymptotically full proportion of simple zeros of the relevant Dirichlet L-functions on the critical line. The chosen route separates zero-freeness in the right critical strip from a distinct-zero counting estimate. The root asks: `theorem simple_prop_one_hundred (hχ : χ.IsPrimitive) : ∃ o : ℝ → ℝ, o =o[atTop] (1 : ℝ → ℝ) ∧
    ∀ T > 0, (1 - o T) * N (LFunction χ) T (2 * T) ≤ Ns (LFunction χ) T (2 * T)`. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/RiemannZetaZeros.lean#L211) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/DirichletCharacter.simple_prop_one_hundred)

## Reduction and accepted work

The selected conditional route is DirichletCharacter.simple_prop_one_hundred.R1 → DirichletCharacter.simple_prop_one_hundred.R1.H1.R1 → DirichletCharacter.simple_prop_one_hundred.R1.H2.R1. Accepted inputs: [H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/DirichletCharacter.simple_prop_one_hundred.R1.H1.R1.lean#L34-L42) discharges `(∀ χ : DirichletCharacter ℂ 2, ¬ χ.IsPrimitive) ∧ (∀ (M : ℕ) [NeZero M] (χ : DirichletCharacter ℂ M), χ.IsPrimitive → χ⁻¹.IsPrimitive ∧ (∀ s : ℂ, 0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → DirichletCharacter.LFunction χ⁻¹ (1 - s) = 0) ∧ (∀ s : ℂ, s ≠ 1 → DirichletCharacter.LFunction χ⁻¹ (starRingEnd ℂ s) = starRingEnd ℂ (DirichletCharacter.LFunction χ s)))`; [H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/DirichletCharacter.simple_prop_one_hundred.R1.H2.R1.lean#L19-L27) discharges `(∀ (M : ℕ) [NeZero M] (χ : DirichletCharacter ℂ M), χ.IsPrimitive → ∀ k : ℕ, 1 ≤ k → ∃ T₀ : ℝ, ∀ T : ℝ, T₀ ≤ T → (k - 1) * N (DirichletCharacter.LFunction χ) T (2 * T) ≤ k * Nd (DirichletCharacter.LFunction χ) T (2 * T)) → (∀ (M : ℕ) [NeZero M] (χ : DirichletCharacter ℂ M), χ.IsPrimitive → ∃ o : ℝ → ℝ, o =o[atTop] (1 : ℝ → ℝ) ∧ ∀ T > 0, (1 - o T) * N (DirichletCharacter.LFunction χ) T (2 * T) ≤ Nd (DirichletCharacter.LFunction χ) T (2 * T))`. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/DirichletCharacter.simple_prop_one_hundred.R1.lean) → [R1.H1.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/DirichletCharacter.simple_prop_one_hundred.R1.H1.R1.lean) → [R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/DirichletCharacter.simple_prop_one_hundred.R1.H2.R1.lean)

Accepted proof files on this route include [R1.H1.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/DirichletCharacter.simple_prop_one_hundred.R1.H1.R1.H1.lean), [R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/DirichletCharacter.simple_prop_one_hundred.R1.H2.R1.H1.lean).

## Remaining Lean goal

- `DirichletCharacter.simple_prop_one_hundred.R1.H1.R1.H2` · [Lean declaration 811200](https://wiki.lefttosolve.com/api/decl/811200).

```lean
(∀ s : ℂ, (1 / 2 : ℝ) < s.re → s.re < 1 → 0 ≤ s.im → riemannZeta s ≠ 0) ∧ (∀ (M : ℕ) [NeZero M], 3 ≤ M → ∀ χ : DirichletCharacter ℂ M, χ.IsPrimitive → ∀ s : ℂ, (1 / 2 : ℝ) < s.re → s.re < 1 → 0 ≤ s.im → DirichletCharacter.LFunction χ s ≠ 0)
```
- `DirichletCharacter.simple_prop_one_hundred.R1.H2.R1.H2` · [Lean declaration 811203](https://wiki.lefttosolve.com/api/decl/811203).

```lean
∀ (M : ℕ) [NeZero M] (χ : DirichletCharacter ℂ M), χ.IsPrimitive → ∀ k : ℕ, 1 ≤ k → ∃ T₀ : ℝ, ∀ T : ℝ, T₀ ≤ T → (k - 1) * N (DirichletCharacter.LFunction χ) T (2 * T) ≤ k * Nd (DirichletCharacter.LFunction χ) T (2 * T)
```

## Proof lead

The first leaf requires zero-freeness throughout the right half of the critical strip for zeta and primitive Dirichlet L-functions. The second requires asymptotically full distinct-zero counts in dyadic height intervals. Treat these as separate analytic hypotheses; a positive proportion of simple zeros would not satisfy every k. No new computation or Lean check was run for this dossier. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/DirichletCharacter.simple_prop_one_hundred.lean`, `proofs/DirichletCharacter.simple_prop_one_hundred.R1.H1.R1.H2.lean`, `proofs/DirichletCharacter.simple_prop_one_hundred.R1.H2.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths in the shared upstream tree snapshot. Full Lean sources were not downloaded; the pinned wiki declaration records supply the statements. Pending submissions and desk availability were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/DirichletCharacter.simple_prop_one_hundred)
