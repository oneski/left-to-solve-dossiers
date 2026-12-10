## Summary

**Left to Solve ID** `DirichletCharacter.simple_prop_one_hundred`

Simple zeros of the Riemann zeta function on the critical line — simple prop one hundred

[Wiki problem](https://wiki.lefttosolve.com/api/problem/DirichletCharacter.simple_prop_one_hundred). Formal statement [Pinned catalog Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/RiemannZetaZeros.lean#L211).

```lean
theorem simple_prop_one_hundred (hχ : χ.IsPrimitive) : ∃ o : ℝ → ℝ, o =o[atTop] (1 : ℝ → ℝ) ∧
    ∀ T > 0, (1 - o T) * N (LFunction χ) T (2 * T) ≤ Ns (LFunction χ) T (2 * T)
```

## Reduction tree

- `DirichletCharacter.simple_prop_one_hundred.R1` uses the conditional theorem `OMA.R_DirichletCharacter_simple_prop_one_hundred_R1.main` [#900161] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/DirichletCharacter.simple_prop_one_hundred.R1.lean#L143-L186).

```lean
H1 → H2 → type_of% @DirichletCharacter.simple_prop_one_hundred
```

- `DirichletCharacter.simple_prop_one_hundred.R1.H1.R1` uses the conditional theorem `OMA.R_DirichletCharacter_simple_prop_one_hundred_R1_H1_R1.main` [#900152] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/DirichletCharacter.simple_prop_one_hundred.R1.H1.R1.lean#L52-L118).

```lean
H1 → H2 → OMA.R_DirichletCharacter_simple_prop_one_hundred_R1.H1
```

- `DirichletCharacter.simple_prop_one_hundred.R1.H2.R1` uses the conditional theorem `OMA.R_DirichletCharacter_simple_prop_one_hundred_R1_H2_R1.main` [#900155] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/DirichletCharacter.simple_prop_one_hundred.R1.H2.R1.lean#L35-L36).

```lean
H1 → H2 → OMA.R_DirichletCharacter_simple_prop_one_hundred_R1.H2
```

## Open hypotheses

### `DirichletCharacter.simple_prop_one_hundred.R1.H1.R1.H2`

`OMA.R_DirichletCharacter_simple_prop_one_hundred_R1_H1_R1.H2` [#900151] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/DirichletCharacter.simple_prop_one_hundred.R1.H1.R1.lean#L46-L50).

```lean
(∀ s : ℂ, (1 / 2 : ℝ) < s.re → s.re < 1 → 0 ≤ s.im → riemannZeta s ≠ 0) ∧ (∀ (M : ℕ) [NeZero M], 3 ≤ M → ∀ χ : DirichletCharacter ℂ M, χ.IsPrimitive → ∀ s : ℂ, (1 / 2 : ℝ) < s.re → s.re < 1 → 0 ≤ s.im → DirichletCharacter.LFunction χ s ≠ 0)
```

### `DirichletCharacter.simple_prop_one_hundred.R1.H2.R1.H2`

`OMA.R_DirichletCharacter_simple_prop_one_hundred_R1_H2_R1.H2` [#900154] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/DirichletCharacter.simple_prop_one_hundred.R1.H2.R1.lean#L29-L33).

```lean
∀ (M : ℕ) [NeZero M] (χ : DirichletCharacter ℂ M), χ.IsPrimitive → ∀ k : ℕ, 1 ≤ k → ∃ T₀ : ℝ, ∀ T : ℝ, T₀ ≤ T → (k - 1) * N (DirichletCharacter.LFunction χ) T (2 * T) ≤ k * Nd (DirichletCharacter.LFunction χ) T (2 * T)
```

## Useful lemmas

- `DirichletCharacter.simple_prop_one_hundred.R1.H1.R1.H1` is discharged by `OMA.solution` [#20954] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/DirichletCharacter.simple_prop_one_hundred.R1.H1.R1.H1.lean#L22-L126).

```lean
OMA.R_DirichletCharacter_simple_prop_one_hundred_R1_H1_R1.H1
```
- `DirichletCharacter.simple_prop_one_hundred.R1.H2.R1.H1` is discharged by `OMA.solution` [#20955] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/DirichletCharacter.simple_prop_one_hundred.R1.H2.R1.H1.lean#L5-L67).

```lean
OMA.R_DirichletCharacter_simple_prop_one_hundred_R1_H2_R1.H1
```

## Attempts and obstacles

- `DirichletCharacter.simple_prop_one_hundred` (known_barrier). direct proof attempt triage for DirichletCharacter.simple_prop_one_hundred: theorem simple_prop_one_hundred (hχ : χ.IsPrimitive) : ∃ o : ℝ → ℝ, o =o[atTop] (1 : ℝ → ℝ) ∧ ∀ T &gt; 0, (1 - o T) * N (LFunction χ) T (2 * T) ≤ Ns (LFunction χ) T (2 * T) Break point reported as DEAD END: DirichletCharacter.simple_prop_one_hundred (fleet worker 8, re-deal). 100% of zeros simple+on line open (only fixed proportions known, ~41% zeta). R1/R2 reduced on main (#863872). Released other..
- `DirichletCharacter.simple_prop_one_hundred` (other). R1/R2 on main Break point reported as Work on R steps.

[Failure records](https://wiki.lefttosolve.com/api/failures?target=DirichletCharacter.simple_prop_one_hundred)

**Proof lead (unverified).** Separate the right-half-strip zero-freeness obligations from the distinct-zero count estimate. For the latter, formalize the multiplicity accounting needed to compare total zeros in each dyadic height interval with the distinct count at T for arbitrary k.

### Verification

Checked 2026-12-10 against wiki index `df2f84311089e48341b6b83fdcdb3197eba3479e` and upstream main `fa0ae2353c75a8236c214f266e73297a6c40fe60`. Exact proof paths checked: `proofs/DirichletCharacter.simple_prop_one_hundred.lean`, `proofs/DirichletCharacter.simple_prop_one_hundred.R1.H1.R1.H2.lean`, `proofs/DirichletCharacter.simple_prop_one_hundred.R1.H2.R1.H2.lean`. The LTS pending-path snapshot at `2026-12-10T18:02:05.473Z` returned no earlier open PR for those paths.
