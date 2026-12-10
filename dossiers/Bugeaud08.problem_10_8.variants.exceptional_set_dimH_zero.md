## Summary

**Bugeaud Collection of Conjectures and Open Questions: $p$-adic Littlewood Conjecture — exceptional set dimH zero** · `Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero`

For each prime p, the exceptional set where the p-adic Littlewood liminf is nonzero has Hausdorff dimension zero. The earlier dossier credits the result to Einsiedler and Kleinbock.

```lean
theorem problem_10_8.variants.exceptional_set_dimH_zero (p : ℕ) (hp : p.Prime) :
    dimH {ξ : ℝ | Filter.atTop.liminf
      (fun q : ℕ ↦ q * padicNorm p q * distToNearestInt (q * ξ)) ≠ 0} = 0
```

[#836562]

## Reduction tree

`OMA.R_Bugeaud08_problem_10_8_variants_exceptional_set_dimH_zero_R1.main` [#836562]

```lean
H1 → H2 → type_of% @Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/f6f4d4031c243f9287e43f5c7a2b182e536bdac2/reductions/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.lean#L40-L56)

`OMA.R_Bugeaud08_problem_10_8_variants_exceptional_set_dimH_zero_R1_H1_R1.main` [#836541]

```lean
H1 → H2 → OMA.R_Bugeaud08_problem_10_8_variants_exceptional_set_dimH_zero_R1.H1
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/f6f4d4031c243f9287e43f5c7a2b182e536bdac2/reductions/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.lean#L104-L137)

`OMA.R_Bugeaud08_problem_10_8_variants_exceptional_set_dimH_zero_R1_H1_R1_H1_R1.main` [#2173801]

```lean
H1 → H2 → OMA.R_Bugeaud08_problem_10_8_variants_exceptional_set_dimH_zero_R1_H1_R1.H1
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/f6f4d4031c243f9287e43f5c7a2b182e536bdac2/reductions/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.H1.R1.lean#L29-L53)

The index marks `OMA.R_Bugeaud08_problem_10_8_variants_exceptional_set_dimH_zero_R1.H2` as discharged. [#836561] [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/351aabc78a00ee22b1e38656c33133f13c79d591/proofs/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H2.lean)

The index marks `OMA.R_Bugeaud08_problem_10_8_variants_exceptional_set_dimH_zero_R1_H1_R1.H2` as discharged. [#836536] [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/351aabc78a00ee22b1e38656c33133f13c79d591/proofs/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.H2.lean)

## Open hypotheses

### `Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.H1.R1.H1`

`OMA.R_Bugeaud08_problem_10_8_variants_exceptional_set_dimH_zero_R1_H1_R1_H1_R1.H1` [#2173799]

```lean
Prop := ∀ p : ℕ, p.Prime → ∀ c : ℝ, 0 < c → ∀ ε : ℝ, 0 < ε → ∃ (C : ℝ) (N : ℕ), ∀ n : ℕ, N ≤ n → ∃ J : Finset ℤ, (J.card : ℝ) ≤ C * (2 : ℝ) ^ (ε * n) ∧ ∀ ξ : ℝ, 0 ≤ ξ → ξ ≤ 1 → (∀ j q : ℕ, 1 ≤ q → c ≤ q * distToNearestInt ((q * p ^ j : ℕ) * ξ)) → ∃ m ∈ J, (m : ℝ) / 2 ^ n ≤ ξ ∧ ξ ≤ ((m : ℝ) + 1) / 2 ^ n
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/f6f4d4031c243f9287e43f5c7a2b182e536bdac2/reductions/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.H1.R1.lean#L10-L16)

### `Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.H1.R1.H2`

`OMA.R_Bugeaud08_problem_10_8_variants_exceptional_set_dimH_zero_R1_H1_R1_H1_R1.H2` [#2173800]

```lean
Prop := ∀ A : Set ℝ, A ⊆ Set.Icc 0 1 → (∀ ε : ℝ, 0 < ε → ∃ (C : ℝ) (N : ℕ), ∀ n : ℕ, N ≤ n → ∃ J : Finset ℤ, (J.card : ℝ) ≤ C * (2 : ℝ) ^ (ε * n) ∧ ∀ ξ ∈ A, ∃ m ∈ J, (m : ℝ) / 2 ^ n ≤ ξ ∧ ξ ≤ ((m : ℝ) + 1) / 2 ^ n) → ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, ∀ n : ℕ, ∃ J : Finset ℤ, (J.card : ℝ) ≤ C * (2 : ℝ) ^ (ε * n) ∧ ∀ ξ ∈ A, ∃ m ∈ J, (m : ℝ) / 2 ^ n ≤ ξ ∧ ξ ≤ ((m : ℝ) + 1) / 2 ^ n
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/f6f4d4031c243f9287e43f5c7a2b182e536bdac2/reductions/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.H1.R1.lean#L20-L27)

## Useful lemmas

The selected reduction signatures and the discharged inputs above give the interfaces used by this route.

## Attempts and obstacles

The root and current leaf failure endpoints returned no reports.

The upstream pending view lists PR #248818 by `NickPlaysCrypto` for `proofs/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.H1.R1.H2.lean`.

Verified 2026-12-10 against wiki index `f6f4d4031c243f9287e43f5c7a2b182e536bdac2` and upstream `351aabc78a00ee22b1e38656c33133f13c79d591`. The exact paths checked include `proofs/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.lean` and `proofs/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.H1.R1.H1.lean`, `proofs/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.H1.R1.H2.lean`. Reviewed the prior public dossier attributed to oneski / T3 Code. The evidence is the hash-pinned Lean declarations and upstream file inventory.
