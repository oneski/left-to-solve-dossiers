# Uniqueness of physical solutions in default contagion models with zero initial jump

**Left to Solve ID** `finance-default-contagion-initial-jumps`

For a standard Brownian motion and nonnegative, bounded, integrable initial data `g` on `(0, ∞)` with zero initial jump, the McKean–Vlasov default-contagion (supercooled Stefan) problem has at most one physical solution. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/finance-default-contagion-initial-jumps.lean#L51-L62) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/finance-default-contagion-initial-jumps)

## Reduction and accepted work

The wiki marks this problem settled. The accepted proof [#3265111] `OMA.solution` in [`proofs/finance-default-contagion-initial-jumps.lean`](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/proofs/finance-default-contagion-initial-jumps.lean#L1907-L1933) has status `proved` and proves exactly the root statement [#3268486] `OMA.S_finance_default_contagion_initial_jumps.main` (signature `type_of% @OMA.S_finance_default_contagion_initial_jumps.main`).

Lemmas include `FC.exists_min` [#3265110], `FC.front_eq` [#3265103] and `FC.grid_bound` [#3265101].

## Remaining Lean goal

No open leaf: the frontier reports `openNeeded = 0` and `settled = true`. For reference, the root statement [#3268486] reads:

```lean
∀ (Ω : Type) [MeasurableSpace Ω] (P : Measure Ω) (B : ℝ≥0 → Ω → ℝ), IsBrownianReal B P → ∀ g : ℝ → ℝ, (∀ x ∈ Ioi (0 : ℝ), 0 ≤ g x) → (∃ C : ℝ, ∀ x ∈ Ioi (0 : ℝ), g x ≤ C) → AEMeasurable g (volume.restrict (Ioi (0 : ℝ))) → IntegrableOn g (Ioi 0) → initialJump g = 0 → ∀ Λ₁ Λ₂ : ℝ≥0 → ℝ≥0, IsPhysicalSolution P B g Λ₁ → IsPhysicalSolution P B g Λ₂ → Λ₁ = Λ₂
```

## Proof lead

Settled by [#3265111]; no goal remains. This matches the Delarue–Nadtochiy–Shkolnikov uniqueness theory for the supercooled Stefan problem. Check `IsPhysicalSolution` (minimal jump condition) before citing.

## Verification

Checked 2026-12-25 against wiki index `7fb0f6d227202f1c09580199866a508570c2cd4b` (upstream `9097e2f90e66d2f6244209cb1c07f7120d17ec53`), using the wiki brief and frontier endpoints. The brief's `existing` field was null, so the wiki held no dossier. The accepted proof path checked is `proofs/finance-default-contagion-initial-jumps.lean` at the pinned index commit. The failure-history endpoint requires an admin token and was not read. No new mathematics is proposed; the follow-up suggestions were not Lean-checked. Pending submissions and desk availability were not checked.
