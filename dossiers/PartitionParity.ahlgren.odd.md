# Parities of partition numbers — odd

**Left to Solve ID** `PartitionParity.ahlgren.odd`

For every arithmetic progression `r (mod t)`, the number of `n ≤ X` with `n ≡ r (mod t)` and `p(n)` odd is `≫ √X / log X`. Ahlgren proved this for every progression containing at least one `n` with `p(n)` odd; by Radu's theorem every progression does.

Root statement:

```lean
theorem ahlgren.odd : ∀ r t, 0 < t →
    (fun X : ℝ ↦ √X / X.log) =O[atTop]
      fun X : ℝ ↦ ({n : ℕ | n ≤ X ∧ n ≡ r [MOD t] ∧ Odd (partitionNumber n)}.ncard : ℝ)
```

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/statements/PartitionParity.ahlgren.odd.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/PartitionParity.ahlgren.odd)

## Reduction and accepted work

Cheapest indexed route from the root to the open leaves. Each reduction theorem derives its target from its hypotheses and does not prove the root by itself.

- `PartitionParity.ahlgren.odd.R1` · `OMA.R_PartitionParity_ahlgren_odd_R1.main` status `proved` in `reductions/PartitionParity.ahlgren.odd.R1.lean`. It contributes the implication from its hypotheses to the parent target. Signature: `H1 → H2 → type_of% @PartitionParity.ahlgren.odd`. [#978260]
- `PartitionParity.ahlgren.odd.R1.H1.R1` · `OMA.R_PartitionParity_ahlgren_odd_R1_H1_R1.main` status `proved` in `reductions/PartitionParity.ahlgren.odd.R1.H1.R1.lean`. It contributes the implication from its hypotheses to the parent target. Signature: `H1 → H2 → H3 → OMA.R_PartitionParity_ahlgren_odd_R1.H1`. [#978241]
- `PartitionParity.ahlgren.odd.R1.H2.R1` · `OMA.R_PartitionParity_ahlgren_odd_R1_H2_R1.main` status `proved` in `reductions/PartitionParity.ahlgren.odd.R1.H2.R1.lean`. It contributes the implication from its hypotheses to the parent target. Signature: `H1 → H2 → H3 → OMA.R_PartitionParity_ahlgren_odd_R1.H2`. [#978255]

Proved lemmas on or beside this route are checked Lean facts. They do not close an open leaf.

- `OMA.R_PartitionParity_ahlgren_odd_R1.exists_odd_of_odd_sum` in `reductions/PartitionParity.ahlgren.odd.R1.lean` status `proved`. `{α : Type*} (s : Finset α) (f : α → ℕ) (hodd : Odd (∑ x ∈ s, f x)) : ∃ x ∈ s, Odd (f x)` [#978256]
- `OMA.R_PartitionParity_ahlgren_odd_R1.thetaConv_card_le_odd_mul_sqrt` in `reductions/PartitionParity.ahlgren.odd.R1.lean` status `proved`. `(r t d : ℕ) (hd : 0 < d) (htd : t ∣ d) (X : ℝ) (hX : 1 ≤ X) : ({n : ℕ | (n : ℝ) ≤ X ∧ n ≡ r [MOD t] ∧ Odd (∑ i ∈ (Finset.range (n + 1)).filter (fun i => d * (2 * i + 1) ^ 2 ≤ n), partitionNumber (n -…` [#978257]
- `OMA.R_PartitionParity_ahlgren_odd_R1_H1_R1.factor_two_three_coprime6` in `reductions/PartitionParity.ahlgren.odd.R1.H1.R1.lean` status `proved`. `∀ t : ℕ, 0 < t → ∃ a b u : ℕ, t = 2 ^ a * 3 ^ b * u ∧ u.Coprime 6` [#978232]
- `OMA.R_PartitionParity_ahlgren_odd_R1_H1_R1.zmod2_add_self` in `reductions/PartitionParity.ahlgren.odd.R1.H1.R1.lean` status `proved`. `(x : ZMod 2) : x + x = 0` [#978233]

## Remaining Lean goal

Open leaves on the cheapest frontier path (4). Frontier openNeeded=4, ready=0, reduced=True, settled=False, progress={'open': 6, 'solved': 2, 'closed': False}. `ready` is the wiki reuse flag, not a checked proof.

- `PartitionParity.ahlgren.odd.R1.H1.R1.H2` · `OMA.R_PartitionParity_ahlgren_odd_R1_H1_R1.H2` · [#978230] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/PartitionParity.ahlgren.odd.R1.H1.R1.lean#L39-L41)
  File `reductions/PartitionParity.ahlgren.odd.R1.H1.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ (A B r₀ : ℕ), 3 ≤ A → 1 ≤ B → r₀ < 2 ^ A * 3 ^ B → ∃ n : ℕ, n ≡ r₀ [MOD 2 ^ A * 3 ^ B] ∧ Odd (Nat.partitionNumber n)
```

- `PartitionParity.ahlgren.odd.R1.H1.R1.H3` · `OMA.R_PartitionParity_ahlgren_odd_R1_H1_R1.H3` · [#978231] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/PartitionParity.ahlgren.odd.R1.H1.R1.lean#L48-L69)
  File `reductions/PartitionParity.ahlgren.odd.R1.H1.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated; full text is on the pinned declaration): `let pent : PowerSeries (ZMod 2) := PowerSeries.mk fun m => if ∃ k : ℤ, 2 * (m : ℤ) = k * (3 * k - 1) then 1 else 0 let delta : PowerSeries (ZMod 2) := PowerSeries.X * pent ^ 24 ∀ (A B u r₀ : ℕ), 3 ≤ A → 1 ≤ B → 1 < u → u.Coprime 6 → let M := 2 ^ A * 3 ^ B * u r₀ < M → ∃ (K L : ℕ) (k : ℤ) (F : CuspForm (↑(CongruenceSub…`

- `PartitionParity.ahlgren.odd.R1.H2.R1.H2` · `OMA.R_PartitionParity_ahlgren_odd_R1_H2_R1.H2` · [#978243] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/PartitionParity.ahlgren.odd.R1.H2.R1.lean#L46-L66)
  File `reductions/PartitionParity.ahlgren.odd.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated; full text is on the pinned declaration): `let pent : PowerSeries (ZMod 2) := PowerSeries.mk fun m => if ∃ k : ℤ, 2 * (m : ℤ) = k * (3 * k - 1) then 1 else 0 let delta : PowerSeries (ZMod 2) := PowerSeries.X * pent ^ 24 ∀ (r₀ t : ℕ), 0 < t → r₀ < t → ∃ (K L : ℕ) (k : ℤ) (F : CuspForm (↑(CongruenceSubgroup.Gamma1 L) : Subgroup (GL (Fin 2) ℝ)) k) (b : ℕ → ℤ), 0…`

- `PartitionParity.ahlgren.odd.R1.H2.R1.H3` · `OMA.R_PartitionParity_ahlgren_odd_R1_H2_R1.H3` · [#978244] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/PartitionParity.ahlgren.odd.R1.H2.R1.lean#L73-L81)
  File `reductions/PartitionParity.ahlgren.odd.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ (L : ℕ), 0 < L → ∀ (k : ℤ) (F : CuspForm (↑(CongruenceSubgroup.Gamma1 L) : Subgroup (GL (Fin 2) ℝ)) k) (b : ℕ → ℤ), (∀ m : ℕ, (UpperHalfPlane.qExpansion 1 F).coeff m = (b m : ℂ)) → {q : ℕ | Squarefree q ∧ ∃ y : ℕ, 0 < y ∧ Odd (b (q * y ^ 2))}.Infinite → ∃ (r₁ : ℕ) (c₀ : ℝ), 1 ≤ r₁ ∧ 0 < c₀ ∧ ∀ᶠ Y : ℝ in atTop, c₀ * Y / Real.log Y ≤ ({p : ℕ | (p : ℝ) ≤ Y ∧ Nat.Prime p ∧ Odd (b (r₁ * p))}.ncard : ℝ)
```

## Proof lead

Address `PartitionParity.ahlgren.odd.R1.H1.R1.H2` (`OMA.R_PartitionParity_ahlgren_odd_R1_H1_R1.H2`) first. The exact goal is the Lean statement quoted for this leaf in Remaining Lean goal. Prove that statement without changing a binder, a bound, or a definition named in it. The other open leaves on this cheapest route (`PartitionParity.ahlgren.odd.R1.H1.R1.H3`, `PartitionParity.ahlgren.odd.R1.H2.R1.H2`, `PartitionParity.ahlgren.odd.R1.H2.R1.H3`) are separate goals and stay open. After each open leaf is proved, the already proved reduction theorems on `PartitionParity.ahlgren.odd.R1`, `PartitionParity.ahlgren.odd.R1.H1.R1`, `PartitionParity.ahlgren.odd.R1.H2.R1` discharge their targets from those hypotheses. They do not prove the root by themselves. `PartitionParity.ahlgren.odd.R1.H1.R1.H2` has ready=false. No reuse proof was compared, and `oma.sh check` was not run. This lead is conditional on the indexed frontier and was not Lean-checked.

The failure index for target `PartitionParity.ahlgren.odd` returned no reports.

`PartitionParity.ahlgren.odd.R1.H1.R1.H2` has ready=false, so no suggested reuse proof was available to compare.
`PartitionParity.ahlgren.odd.R1.H1.R1.H3` has ready=false, so no suggested reuse proof was available to compare.
`PartitionParity.ahlgren.odd.R1.H2.R1.H2` has ready=false, so no suggested reuse proof was available to compare.
`PartitionParity.ahlgren.odd.R1.H2.R1.H3` has ready=false, so no suggested reuse proof was available to compare.

## Verification

Checked 2026-12-09 against wiki index `6b0658b70e2ecb29d81e8b29ceff156f30b508ba`. Upstream revision recorded by `/api/info` is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. A full upstream checkout was not used. Root proof path `proofs/PartitionParity.ahlgren.odd.lean` was checked on the wiki file list (5 of 5 files returned) and by HTTP status against raw GitHub at that upstream revision: HTTP 404. Leaf proof paths checked: proofs/PartitionParity.ahlgren.odd.R1.H1.R1.H2.lean, proofs/PartitionParity.ahlgren.odd.R1.H1.R1.H3.lean, proofs/PartitionParity.ahlgren.odd.R1.H2.R1.H2.lean, proofs/PartitionParity.ahlgren.odd.R1.H2.R1.H3.lean. Present in the wiki file list: none. GitHub statuses: proofs/PartitionParity.ahlgren.odd.R1.H1.R1.H2.lean HTTP 404; proofs/PartitionParity.ahlgren.odd.R1.H1.R1.H3.lean HTTP 404; proofs/PartitionParity.ahlgren.odd.R1.H2.R1.H2.lean HTTP 404; proofs/PartitionParity.ahlgren.odd.R1.H2.R1.H3.lean HTTP 404.
The dossier endpoint returned no public dossier. Declaration paging covered the fetched pages. Pending submissions and desk availability were not checked. The proof lead was not Lean-checked and `oma.sh check` was not run.
[Wiki record](https://wiki.lefttosolve.com/api/problem/PartitionParity.ahlgren.odd)
