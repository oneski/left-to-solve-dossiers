## Summary

**Left to Solve ID** `PartitionParity.ono_swaminathan.odd_bound`. For squarefree D>1 congruent to 23 modulo 24, the root asks for an odd partition value at an index determined by a multiplier coprime to 6 and bounded by 12h+2, where h is the quadratic field class number. [#1042683]

```lean
theorem ono_swaminathan.odd_bound (D : ℕ) (hD : 1 < D) (hsq : Squarefree D) (h23 : D % 24 = 23) :
    haveI : Fact (Irreducible (X ^ 2 + C (D : ℚ))) :=
      ⟨irreducible_X_sq_add_C_of_pos (Nat.cast_pos.2 (by lia))⟩
    ∃ m : ℕ, m.Coprime 6 ∧
      m ≤ 12 * NumberField.classNumber (AdjoinRoot (X ^ 2 + C (D : ℚ))) + 2 ∧
      Odd (partitionNumber ((D * m ^ 2 + 1) / 24))
```

## Reduction tree

- `PartitionParity.ono_swaminathan.odd_bound.R1` derives the root from `H1` [#1042681] and `H2` [#1042682]. [#1042683]
- `PartitionParity.ono_swaminathan.odd_bound.R1.H1.R1` derives `PartitionParity.ono_swaminathan.odd_bound.R1.H1` from `H1` [#1042658] and `H2` [#1042659]. [#1042675]
- `PartitionParity.ono_swaminathan.odd_bound.R1.H2.R1` derives `PartitionParity.ono_swaminathan.odd_bound.R1.H2` from `H1` [#1042676] and `H2` [#1042677]. [#1042679]
- The accepted `OMA.solution` for `PartitionParity.ono_swaminathan.odd_bound.R1.H2.R1.H2` in `proofs/PartitionParity.ono_swaminathan.odd_bound.R1.H2.R1.H2.lean` has type `OMA.R_PartitionParity_ono_swaminathan_odd_bound_R1_H2_R1.H2`. [#1042677] [#275181]

## Open hypotheses

- `PartitionParity.ono_swaminathan.odd_bound.R1.H1.R1.H1` [#1042658]

```lean
∀ (D : ℕ), 1 < D → Squarefree D → D % 24 = 23 → let w : ℤ := ((D + 1) / 4 : ℕ) let C (j : ℕ) : ℤ := ∑ m ∈ j.divisors, if m.Coprime 6 then (m : ℤ) * jacobiSym ((j / m : ℕ) : ℤ) D * (Nat.partitionNumber ((D * m ^ 2 + 1) / 24) : ℤ) else 0 ∃ A B : PowerSeries ℤ, PowerSeries.constantCoeff A = 1 ∧ PowerSeries.constantCoeff B = 0 ∧ (∀ n : ℕ, 1 ≤ n → (n : ℤ) * PowerSeries.coeff n A = ∑ j ∈ Finset.Icc 1 n, (-PowerSeries.coeff (n - j) A - 2 * w * PowerSeries.coeff (n - j) B) * C j) ∧ (∀ n : ℕ, 1 ≤ n → (n : ℤ) * PowerSeries.coeff n B = ∑ j ∈ Finset.Icc 1 n, (2 * PowerSeries.coeff (n - j) A + PowerSeries.coeff (n - j) B) * C j)
```

- `PartitionParity.ono_swaminathan.odd_bound.R1.H1.R1.H2` [#1042659]

```lean
∀ (D : ℕ), 1 < D → Squarefree D → D % 24 = 23 → Even (Nat.partitionNumber ((D + 1) / 24)) → let w : ℤ := ((D + 1) / 4 : ℕ) let C (j : ℕ) : ℤ := ∑ m ∈ j.divisors, if m.Coprime 6 then (m : ℤ) * jacobiSym ((j / m : ℕ) : ℤ) D * (Nat.partitionNumber ((D * m ^ 2 + 1) / 24) : ℤ) else 0 ∀ A B : PowerSeries ℤ, PowerSeries.constantCoeff A = 1 → PowerSeries.constantCoeff B = 0 → (∀ n : ℕ, 1 ≤ n → (n : ℤ) * PowerSeries.coeff n A = ∑ j ∈ Finset.Icc 1 n, (-PowerSeries.coeff (n - j) A - 2 * w * PowerSeries.coeff (n - j) B) * C j) → (∀ n : ℕ, 1 ≤ n → (n : ℤ) * PowerSeries.coeff n B = ∑ j ∈ Finset.Icc 1 n, (2 * PowerSeries.coeff (n - j) A + PowerSeries.coeff (n - j) B) * C j) → ¬ ((∃ g₁ : PowerSeries (ZMod 2), PowerSeries.map (Int.castRingHom (ZMod 2)) A = g₁ ^ 2) ∧ (∃ g₂ : PowerSeries (ZMod 2), PowerSeries.map (Int.castRingHom (ZMod 2)) B = g₂ ^ 2))
```

- `PartitionParity.ono_swaminathan.odd_bound.R1.H2.R1.H1` [#1042676]

```lean
∀ D : ℕ, 1 < D → Squarefree D → D % 24 = 23 → ∀ [Fact (Irreducible (Polynomial.X^2 + Polynomial.C (D : ℚ)))], let h := classNumber (AdjoinRoot (Polynomial.X^2 + Polynomial.C (D : ℚ))) let δ : (ZMod 2)⟦X⟧ := X * (pentagonalSeries (ZMod 2))^24 let F : (ZMod 2)⟦X⟧ := mk fun n ↦ ∑ m ∈ n.divisors, if m.Coprime 6 ∧ (n/m).Coprime D then (partitionNumber ((D*m^2+1)/24) : ZMod 2) else 0 ∃ (P : Polynomial (ZMod 2)) (g : ModularForm (CongruenceSubgroup.Gamma0 6 : Subgroup (GL (Fin 2) ℝ)) ((12*h+2 : ℕ) : ℤ)) (b : ℕ → ℤ), P.Monic ∧ P.natDegree = h ∧ (∀ n, (UpperHalfPlane.qExpansion 1 g).coeff n = (b n : ℂ)) ∧ (∑ i ∈ range (h+1), C (P.coeff i) * δ^(h-i)) * F = mk (fun n ↦ (b n : ZMod 2))
```

## Useful lemmas

For the first series leaf, construct the coupled integer series from their coefficient recursion and prove the divisibility needed at each recursion step. For the second leaf, use the even initial partition value to show the required parity or nonvanishing conclusion from those recursions. For the modular-form leaf, construct P and the level-six form g with its integral coefficient sequence so that the displayed mod-two product identity holds. The accepted vanishing criterion applies only after that identity has been built. This is a proposed proof route. [#1042658] [#1042659] [#1042676]

## Attempts and obstacles

The exact root and listed leaves had no recorded failure reports at review. [#1042658] [#1042659] [#1042676]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/PartitionParity.ono_swaminathan.odd_bound.lean`, `proofs/PartitionParity.ono_swaminathan.odd_bound.R1.H1.R1.H1.lean`, `proofs/PartitionParity.ono_swaminathan.odd_bound.R1.H1.R1.H2.lean`, `proofs/PartitionParity.ono_swaminathan.odd_bound.R1.H2.R1.H1.lean`. No independent Lean build was run. The catalog root is in `FormalConjectures/Paper/PartitionParity.lean` at Formal Conjectures revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53` (blob `1afb0a0c1c5994cdc083c235bc64e928866c763d`).
