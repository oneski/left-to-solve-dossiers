# Almost-everywhere positivity of minimizing densities

**Left to Solve ID** `muller-functional-minimizer-density-positive`

For distinct nuclei of positive charge and particle number up to total charge, every minimizing state should have positive density almost everywhere. [#3417741] [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/a9d43f3c4508fc0ba564b18dc12dba7e2f2249ba/statements/muller-functional-minimizer-density-positive.lean#L98-L102) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/muller-functional-minimizer-density-positive)

## Reduction and accepted work

The [frontier](https://wiki.lefttosolve.com/api/frontier/muller-functional-minimizer-density-positive) consists of the original declaration `OMA.S_muller_functional_minimizer_density_positive.main` [#3417741]. The brief lists no reduction or accepted proof.

## Remaining Lean goal

Only `muller-functional-minimizer-density-positive` remains open. Its statement is [#3417741]

```lean
∀ (m : ℕ) (z : Fin m → ℝ) (R : Fin m → E3), 1 ≤ m → (∀ k, 0 < z k) → Function.Injective R → ∀ N : ℝ, 0 < N → N ≤ ∑ k, z k → ∀ K, IsState K N → energy (coulomb z R) K = groundEnergy (coulomb z R) N → ∀ᵐ x, 0 < density K x
```

## Proof lead

Assume a positive-measure zero set and localize it to a bounded region away from the finitely many nuclei. Seek a trace-preserving perturbation moving mass into that region. The key estimate must give a strict energy decrease while retaining IsState, including at neutrality.

## Verification

Checked the brief and frontier on 2026-12-26 UTC at wiki index `a9d43f3c4508fc0ba564b18dc12dba7e2f2249ba`. The brief showed no existing dossier. Evidence is limited to indexed declarations and status. Failure history unavailable. The proposed lead is unverified in Lean.
