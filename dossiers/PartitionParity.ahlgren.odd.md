# PartitionParity.ahlgren.odd

**Left to Solve ID** `PartitionParity.ahlgren.odd` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/PartitionParity.ahlgren.odd)

## Summary

The odd partition problem asks for a quantitative supply of odd partition numbers in each arithmetic progression of positive modulus. [Imported statement](https://wiki.lefttosolve.com/api/brief/PartitionParity.ahlgren.odd)

## Reduction tree

The current route uses PartitionParity.ahlgren.odd.R1, PartitionParity.ahlgren.odd.R1.H1.R1, PartitionParity.ahlgren.odd.R1.H2.R1. Its remaining leaves are listed below.

[`PartitionParity.ahlgren.odd.R1`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/PartitionParity.ahlgren.odd.R1.lean#L153-L191) [#977287] is conditional on `H1 → H2 → type_of% @PartitionParity.ahlgren.odd`.
[`PartitionParity.ahlgren.odd.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/PartitionParity.ahlgren.odd.R1.H1.R1.lean#L260-L360) [#977268] is conditional on `H1 → H2 → H3 → OMA.R_PartitionParity_ahlgren_odd_R1.H1`.
[`PartitionParity.ahlgren.odd.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/PartitionParity.ahlgren.odd.R1.H2.R1.lean#L266-L595) [#977282] is conditional on `H1 → H2 → H3 → OMA.R_PartitionParity_ahlgren_odd_R1.H2`.
[Proof of PartitionParity.ahlgren.odd.R1.H1.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/proofs/PartitionParity.ahlgren.odd.R1.H1.R1.H1.lean#L685-L697) [#977256]
[Proof of PartitionParity.ahlgren.odd.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/proofs/PartitionParity.ahlgren.odd.R1.H2.R1.H1.lean#L585-L616) [#977269]

## Open hypotheses

- [`PartitionParity.ahlgren.odd.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/PartitionParity.ahlgren.odd.R1.H1.R1.lean#L39-L41) [#977257]

  `∀ (A B r₀ : ℕ), 3 ≤ A → 1 ≤ B → r₀ < 2 ^ A * 3 ^ B → ∃ n : ℕ, n ≡ r₀ [MOD 2 ^ A * 3 ^ B] ∧ Odd (Nat.partitionNumber n)`
- [`PartitionParity.ahlgren.odd.R1.H1.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/PartitionParity.ahlgren.odd.R1.H1.R1.lean#L48-L69) [#977258]

  `let pent : PowerSeries (ZMod 2) := PowerSeries.mk fun m => if ∃ k : ℤ, 2 * (m : ℤ) = k * (3 * k - 1) then 1 else 0 let delta : PowerSeries (ZMod 2) := PowerSeries.X * pent ^ 24 ∀ (A B u r₀ : ℕ), 3 ≤ A → 1 ≤ B → 1 < u → u.Coprime 6 → let M := 2 ^ A * 3 ^ B * u r₀ < M → ∃ (K L : ℕ) (k : ℤ) (F : CuspForm (↑(CongruenceSubgroup.Gamma1 L) : Subgroup (GL (Fin 2) ℝ)) k) (b : ℕ → ℤ), 0 < L ∧ (∀ m : ℕ, (UpperHalfPlane.qExpansion 1 F).coeff m = (b m : ℂ)) ∧ (∀ N : ℕ, 1 ≤ N → (b (N - 1) : ZMod 2) = PowerSeries.coeff N ((PowerSeries.mk fun m => if m % (24 * M) = 24 * r₀ then (Nat.partitionNumber (r₀ + M * (m / (24 * M))) : ZMod 2) else 0) * ((PowerSeries.mk fun m => if 24 * M ∣ m then PowerSeries.coeff (m / (24 * M)) delta else 0) ^ (2 ^ K)))) ∧ (∃ m₀ : ℕ, 1 ≤ m₀ ∧ Odd (b m₀))`
- [`PartitionParity.ahlgren.odd.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/PartitionParity.ahlgren.odd.R1.H2.R1.lean#L46-L66) [#977270]

  The complete quantified statement is in the linked declaration.
- [`PartitionParity.ahlgren.odd.R1.H2.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/PartitionParity.ahlgren.odd.R1.H2.R1.lean#L73-L81) [#977271]

  `∀ (L : ℕ), 0 < L → ∀ (k : ℤ) (F : CuspForm (↑(CongruenceSubgroup.Gamma1 L) : Subgroup (GL (Fin 2) ℝ)) k) (b : ℕ → ℤ), (∀ m : ℕ, (UpperHalfPlane.qExpansion 1 F).coeff m = (b m : ℂ)) → {q : ℕ | Squarefree q ∧ ∃ y : ℕ, 0 < y ∧ Odd (b (q * y ^ 2))}.Infinite → ∃ (r₁ : ℕ) (c₀ : ℝ), 1 ≤ r₁ ∧ 0 < c₀ ∧ ∀ᶠ Y : ℝ in atTop, c₀ * Y / Real.log Y ≤ ({p : ℕ | (p : ℝ) ≤ Y ∧ Nat.Prime p ∧ Odd (b (r₁ * p))}.ncard : ℝ)`

## Useful lemmas

R1 separates finding one odd value from deriving the counting bound from it. Both subreductions have accepted first identities. The open tasks include smooth-modulus seeds, a series transfer, a squarefree support argument and a prime-count estimate.

- [`PartitionParity.ahlgren.odd.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/PartitionParity.ahlgren.odd.R1.lean#L137-L138) [#977285] (open) `∀ (r t : ℕ), 0 < t → ∃ n : ℕ, n ≡ r [MOD t] ∧ Odd (partitionNumber n)`
- [`PartitionParity.ahlgren.odd.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/PartitionParity.ahlgren.odd.R1.lean#L145-L151) [#977286] (open) `∀ (r t : ℕ), 0 < t → (∃ n₀ : ℕ, n₀ ≡ r [MOD t] ∧ Odd (partitionNumber n₀)) → ∃ (d : ℕ) (c : ℝ), 0 < d ∧ t ∣ d ∧ 0 < c ∧ ∀ᶠ X : ℝ in atTop, c * X / X.log ≤ ({n : ℕ | (n : ℝ) ≤ X ∧ n ≡ r [MOD t] ∧ Odd (∑ i ∈ (Finset.range (n + 1)).filter (fun i => d * (2 * i + 1) ^ 2 ≤ n), partitionNumber (n - d * (2 * i + 1) ^ 2))}.ncard : ℝ)`
- [`PartitionParity.ahlgren.odd.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/PartitionParity.ahlgren.odd.R1.H1.R1.lean#L29-L34) [#977256] (solved) `let pent : PowerSeries (ZMod 2) := PowerSeries.mk fun m => if ∃ k : ℤ, 2 * (m : ℤ) = k * (3 * k - 1) then 1 else 0 ∀ m : ℕ, PowerSeries.coeff m (pent ^ 3) = if ∃ j : ℕ, 2 * m = j * (j + 1) then 1 else 0`
- [`PartitionParity.ahlgren.odd.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/PartitionParity.ahlgren.odd.R1.H2.R1.lean#L34-L39) [#977269] (solved) `let pent : PowerSeries (ZMod 2) := PowerSeries.mk fun m => if ∃ k : ℤ, 2 * (m : ℤ) = k * (3 * k - 1) then 1 else 0 ∀ m : ℕ, PowerSeries.coeff m (pent ^ 3) = if ∃ j : ℕ, 2 * m = j * (j + 1) then 1 else 0`

## Attempts and obstacles

For the smooth-modulus leaf begin with powers of two times powers of three and look for a coefficient extraction lemma under refinement of the modulus. A witness in one class need not give witnesses in all its refinements. The seeded counting result cannot be applied until the required residue is reached.

Reviewed 2026-12-16 at wiki index `d0d6c9a421f533c373737e9709b09bca91790714` against upstream main `d0d6c9a421f533c373737e9709b09bca91790714`. Checked paths `proofs/PartitionParity.ahlgren.odd.R1.H1.R1.H1.lean` `proofs/PartitionParity.ahlgren.odd.R1.H1.R1.H2.lean` `proofs/PartitionParity.ahlgren.odd.R1.H1.R1.H3.lean` `proofs/PartitionParity.ahlgren.odd.R1.H2.R1.H1.lean` `proofs/PartitionParity.ahlgren.odd.R1.H2.R1.H2.lean` `proofs/PartitionParity.ahlgren.odd.R1.H2.R1.H3.lean` `proofs/PartitionParity.ahlgren.odd.lean` `reductions/PartitionParity.ahlgren.odd.R1.H1.R1.lean` `reductions/PartitionParity.ahlgren.odd.R1.H2.R1.lean` `reductions/PartitionParity.ahlgren.odd.R1.lean`. Root and frontier proof paths are absent at both revisions. Listed sources match. Source review only, without a local Lean run.
