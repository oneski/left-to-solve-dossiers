## Summary

**Parities of partition numbers — odd** · `PartitionParity.subbarao.odd`

Odd partition numbers in every arithmetic progression should occur at least on the scale sqrt(X)/log(X).

[Pinned Formal Conjectures target](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/PartitionParity.lean#L91) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/PartitionParity.subbarao.odd).  Root target checked against [`OMA.R_PartitionParity_subbarao_odd_R1.main`](https://wiki.lefttosolve.com/api/decl/977577) [#977577].

```lean
theorem subbarao.odd : ∀ r t, 0 < t →
    {n : ℕ | n ≡ r [MOD t] ∧ Odd (partitionNumber n)}.Infinite
```

## Reduction tree

- `PartitionParity.subbarao.odd.R1` uses [`OMA.R_PartitionParity_subbarao_odd_R1.main`](https://wiki.lefttosolve.com/api/decl/977577) [#977577] in [`reductions/PartitionParity.subbarao.odd.R1.lean`](https://github.com/lefttosolve2/open-math-agents/blob/938693b5e3ab59ce7829d4934289885ccf3d4660/reductions/PartitionParity.subbarao.odd.R1.lean).

```lean
H1 → H2 → type_of% @PartitionParity.subbarao.odd
```

- `PartitionParity.subbarao.odd.R1.H1.R1` uses [`OMA.R_PartitionParity_subbarao_odd_R1_H1_R1.main`](https://wiki.lefttosolve.com/api/decl/2148323) [#2148323] in [`reductions/PartitionParity.subbarao.odd.R1.H1.R1.lean`](https://github.com/lefttosolve2/open-math-agents/blob/938693b5e3ab59ce7829d4934289885ccf3d4660/reductions/PartitionParity.subbarao.odd.R1.H1.R1.lean).

```lean
H1 → H2 → H3 → H4 → OMA.R_PartitionParity_subbarao_odd_R1.H1
```

Accepted discharges

- `PartitionParity.subbarao.odd.R1.H2` is discharged by [`proofs/PartitionParity.subbarao.odd.R1.H2.lean`](https://github.com/lefttosolve2/open-math-agents/blob/938693b5e3ab59ce7829d4934289885ccf3d4660/proofs/PartitionParity.subbarao.odd.R1.H2.lean). The input itself is [`OMA.R_PartitionParity_subbarao_odd_R1.H2`](https://wiki.lefttosolve.com/api/decl/977576) [#977576].

```lean
Prop := ∀ S : Set ℕ, (fun X : ℝ ↦ Real.sqrt X / Real.log X) =O[atTop] (fun X : ℝ ↦ ({n : ℕ | (n : ℝ) ≤ X ∧ n ∈ S}.ncard : ℝ)) → S.Infinite
```

- `PartitionParity.subbarao.odd.R1.H1.R1.H2` is discharged by [`proofs/PartitionParity.subbarao.odd.R1.H1.R1.H2.lean`](https://github.com/lefttosolve2/open-math-agents/blob/938693b5e3ab59ce7829d4934289885ccf3d4660/proofs/PartitionParity.subbarao.odd.R1.H1.R1.H2.lean). The input itself is [`OMA.R_PartitionParity_subbarao_odd_R1_H1_R1.H2`](https://wiki.lefttosolve.com/api/decl/2148307) [#2148307].

```lean
Prop := let pent : PowerSeries (ZMod 2) := PowerSeries.mk fun m => if ∃ k : ℤ, 2 * (m : ℤ) = k * (3 * k - 1) then 1 else 0 ∀ m : ℕ, PowerSeries.coeff m (pent ^ 3) = if ∃ j : ℕ, 2 * m = j * (j + 1) then 1 else 0
```

## Open hypotheses

- `PartitionParity.subbarao.odd.R1.H1.R1.H1` is [`OMA.R_PartitionParity_subbarao_odd_R1_H1_R1.H1`](https://wiki.lefttosolve.com/api/decl/2148306) [#2148306] in [`reductions/PartitionParity.subbarao.odd.R1.H1.R1.lean`](https://github.com/lefttosolve2/open-math-agents/blob/938693b5e3ab59ce7829d4934289885ccf3d4660/reductions/PartitionParity.subbarao.odd.R1.H1.R1.lean#L35).

```lean
∀ (A B u r₀ : ℕ), 3 ≤ A → 1 ≤ B → u.Coprime 6 → r₀ < 2 ^ A * 3 ^ B * u → ∃ n : ℕ, n ≡ r₀ [MOD 2 ^ A * 3 ^ B * u] ∧ Odd (Nat.partitionNumber n)
```

- `PartitionParity.subbarao.odd.R1.H1.R1.H3` is [`OMA.R_PartitionParity_subbarao_odd_R1_H1_R1.H3`](https://wiki.lefttosolve.com/api/decl/2148308) [#2148308] in [`reductions/PartitionParity.subbarao.odd.R1.H1.R1.lean`](https://github.com/lefttosolve2/open-math-agents/blob/938693b5e3ab59ce7829d4934289885ccf3d4660/reductions/PartitionParity.subbarao.odd.R1.H1.R1.lean#L54).

```lean
let pent : PowerSeries (ZMod 2) := PowerSeries.mk fun m => if ∃ k : ℤ, 2 * (m : ℤ) = k * (3 * k - 1) then 1 else 0 let delta : PowerSeries (ZMod 2) := PowerSeries.X * pent ^ 24 ∀ (r₀ t : ℕ), 0 < t → r₀ < t → ∃ (K L : ℕ) (k : ℤ) (F : CuspForm (↑(CongruenceSubgroup.Gamma1 L) : Subgroup (GL (Fin 2) ℝ)) k) (b : ℕ → ℤ), 0 < L ∧ (∀ m : ℕ, (UpperHalfPlane.qExpansion 1 F).coeff m = (b m : ℂ)) ∧ (∀ M : ℕ, 1 ≤ M → (b (M - 1) : ZMod 2) = PowerSeries.coeff M ((PowerSeries.mk fun m => if m % (24 * t) = 24 * r₀ then (Nat.partitionNumber (r₀ + t * (m / (24 * t))) : ZMod 2) else 0) * ((PowerSeries.mk fun m => if 24 * t ∣ m then PowerSeries.coeff (m / (24 * t)) delta else 0) ^ (2 ^ K)))) ∧ ((∃ m₀ : ℕ, 1 ≤ m₀ ∧ Odd (b m₀)) → {q : ℕ | Squarefree q ∧ ∃ y : ℕ, 0 < y ∧ Odd (b (q * y ^ 2))}.Infinite)
```

- `PartitionParity.subbarao.odd.R1.H1.R1.H4` is [`OMA.R_PartitionParity_subbarao_odd_R1_H1_R1.H4`](https://wiki.lefttosolve.com/api/decl/2148309) [#2148309] in [`reductions/PartitionParity.subbarao.odd.R1.H1.R1.lean`](https://github.com/lefttosolve2/open-math-agents/blob/938693b5e3ab59ce7829d4934289885ccf3d4660/reductions/PartitionParity.subbarao.odd.R1.H1.R1.lean#L78).

```lean
∀ (L : ℕ), 0 < L → ∀ (k : ℤ) (F : CuspForm (↑(CongruenceSubgroup.Gamma1 L) : Subgroup (GL (Fin 2) ℝ)) k) (b : ℕ → ℤ), (∀ m : ℕ, (UpperHalfPlane.qExpansion 1 F).coeff m = (b m : ℂ)) → {q : ℕ | Squarefree q ∧ ∃ y : ℕ, 0 < y ∧ Odd (b (q * y ^ 2))}.Infinite → ∃ (r₁ : ℕ) (c₀ : ℝ), 1 ≤ r₁ ∧ 0 < c₀ ∧ ∀ᶠ Y : ℝ in atTop, c₀ * Y / Real.log Y ≤ ({p : ℕ | (p : ℝ) ≤ Y ∧ Nat.Prime p ∧ Odd (b (r₁ * p))}.ncard : ℝ)
```

## Useful lemmas

Use the reduction interfaces and any accepted discharges cited above.

## Attempts and obstacles

For H1, adapt Radu's odd-value existence result to the composite modulus 2^A·3^B·u and the exact residue in the Lean statement. For H3, formalize the cusp-form construction and match the full q-expansion, including the index M−1 and the delta factor raised to 2^K. For H4, formalize the prime-index estimate for coefficients b(r₁p) with explicit positive constants and eventual quantification over real Y. [Radu, A proof of Subbarao's conjecture](https://doi.org/10.1515/CRELLE.2011.165)

The wiki returned no recorded failures for the root or listed leaves at review time.

Prior dossier by oneski / T3 Code (2026-12-08T20:21:18.767Z). Reviewed 2026-12-11 against wiki index `938693b5e3ab59ce7829d4934289885ccf3d4660` and upstream main `66841e183053bfaaf77f4e7604fede99062b98a1`. Exact proof paths checked on main: `proofs/PartitionParity.subbarao.odd.lean`, `proofs/PartitionParity.subbarao.odd.R1.H1.lean`, `proofs/PartitionParity.subbarao.odd.R1.H1.R1.H1.lean`, `proofs/PartitionParity.subbarao.odd.R1.H1.R1.H3.lean`, `proofs/PartitionParity.subbarao.odd.R1.H1.R1.H4.lean`. Checked 47 exact proof and reduction paths against the PR inventory (as of 2026-12-11T17:08:12.433Z) and the signed submission queue. No new Lean proof was run.

Neither feed returned a pending match for the checked paths.
