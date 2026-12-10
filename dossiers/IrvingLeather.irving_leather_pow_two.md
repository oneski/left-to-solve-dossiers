## Summary

**The Irving–Leather conjecture on stable matchings — irving leather pow two** · `IrvingLeather.irving_leather_pow_two`

The Irving–Leather construction is conjectured to attain the maximum number of stable matchings at every power-of-two size.

```lean
theorem irving_leather_pow_two (k : ℕ) :
    maxStableMatchings (2 ^ k) = irvingLeatherCount k
```

[#963870]

## Reduction tree

The displayed composition theorems derive each parent from the hypotheses in their signatures.

`OMA.R_IrvingLeather_irving_leather_pow_two_R1.main` [#963870]

```lean
H1 → H2 → H3 → type_of% @IrvingLeather.irving_leather_pow_two
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/296c4a02c3c1fdd737ce2b6fdc14e366bb78d152/reductions/IrvingLeather.irving_leather_pow_two.R1.lean#L100-L116)

`OMA.R_IrvingLeather_irving_leather_pow_two_R1_H3_R1.main` [#963859]

```lean
H1 → H2 → OMA.R_IrvingLeather_irving_leather_pow_two_R1.H3
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/296c4a02c3c1fdd737ce2b6fdc14e366bb78d152/reductions/IrvingLeather.irving_leather_pow_two.R1.H3.R1.lean#L485-L493)

The index marks `OMA.R_IrvingLeather_irving_leather_pow_two_R1.H1` as a discharged input. [#963861] [Exact accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/296c4a02c3c1fdd737ce2b6fdc14e366bb78d152/proofs/IrvingLeather.irving_leather_pow_two.R1.H1.lean).

The index marks `OMA.R_IrvingLeather_irving_leather_pow_two_R1.H2` as a discharged input. [#963862] [Exact accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/296c4a02c3c1fdd737ce2b6fdc14e366bb78d152/proofs/IrvingLeather.irving_leather_pow_two.R1.H2.lean).

## Open hypotheses

### `IrvingLeather.irving_leather_pow_two.R1.H3.R1.H1`

`OMA.R_IrvingLeather_irving_leather_pow_two_R1_H3_R1.H1` [#963857]

```lean
Prop := ∀ (T : ℕ) (start duration : Fin 8 → Fin 8 → ℕ), T ≤ 64 → (∀ m w, start m w + duration m w ≤ T) → (∀ t < T, (∀ m, ∃! w, start m w ≤ t ∧ t < start m w + duration m w) ∧ (∀ w, ∃! m, start m w ≤ t ∧ t < start m w + duration m w)) → {a : Matching 8 | (∀ m, 0 < duration m (a m)) ∧ ∀ m w, 0 < duration m w → start m w < start m (a m) → start m w ≤ start (a.symm w) w}.ncard ≤ 268
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/296c4a02c3c1fdd737ce2b6fdc14e366bb78d152/reductions/IrvingLeather.irving_leather_pow_two.R1.H3.R1.lean#L462-L470)

### `IrvingLeather.irving_leather_pow_two.R1.H3.R1.H2`

`OMA.R_IrvingLeather_irving_leather_pow_two_R1_H3_R1.H2` [#963858]

```lean
Prop := ∀ k : ℕ, 4 ≤ k → ∀ (T : ℕ) (start duration : Fin (2 ^ k) → Fin (2 ^ k) → ℕ), T ≤ (2 ^ k) * (2 ^ k) → (∀ m w, start m w + duration m w ≤ T) → (∀ t < T, (∀ m, ∃! w, start m w ≤ t ∧ t < start m w + duration m w) ∧ (∀ w, ∃! m, start m w ≤ t ∧ t < start m w + duration m w)) → {a : Matching (2 ^ k) | (∀ m, 0 < duration m (a m)) ∧ ∀ m w, 0 < duration m w → start m w < start m (a m) → start m w ≤ start (a.symm w) w}.ncard ≤ IrvingLeather.irvingLeatherCount k
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/296c4a02c3c1fdd737ce2b6fdc14e366bb78d152/reductions/IrvingLeather.irving_leather_pow_two.R1.H3.R1.lean#L473-L483)

## Useful lemmas

`M4.walk` [#236822]

```lean
(h : chk0 = true) (p : Profile 4) (hm0 : p.manRank 0 = 1) (hw12 : p.womanRank 0 1 < p.womanRank 0 2) (hw23 : p.womanRank 0 2 < p.womanRank 0 3) : numStableMatchings p ≤ 10
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/296c4a02c3c1fdd737ce2b6fdc14e366bb78d152/proofs/IrvingLeather.irving_leather_pow_two.R1.H2.lean#L608-L700)

`OMA.R_IrvingLeather_irving_leather_pow_two_R1.le_num` [#963864]

```lean
{n N : ℕ} (p : Profile n) (F : Fin N → Matching n) (hF : ∀ i, IsStable p (F i)) (hinj : Function.Injective F) : N ≤ numStableMatchings p
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/296c4a02c3c1fdd737ce2b6fdc14e366bb78d152/reductions/IrvingLeather.irving_leather_pow_two.R1.lean#L40-L49)

`OMA.R_IrvingLeather_irving_leather_pow_two_R1.lower_four` [#963868]

```lean
∃ p : Profile 4, 10 ≤ numStableMatchings p
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/296c4a02c3c1fdd737ce2b6fdc14e366bb78d152/reductions/IrvingLeather.irving_leather_pow_two.R1.lean#L78-L94)

## Attempts and obstacles

The failure endpoints returned no recorded attempts for the root or the listed leaves.

Verified 2026-12-10 against wiki index `296c4a02c3c1fdd737ce2b6fdc14e366bb78d152` and upstream `296c4a02c3c1fdd737ce2b6fdc14e366bb78d152`. Reviewed the preceding dossier attributed to oneski / T3 Code. Exact upstream paths present: `proofs/IrvingLeather.irving_leather_pow_two.R1.H1.lean`, `proofs/IrvingLeather.irving_leather_pow_two.R1.H2.lean`, `reductions/IrvingLeather.irving_leather_pow_two.R1.H3.R1.lean`, `reductions/IrvingLeather.irving_leather_pow_two.R1.lean`. Exact upstream paths absent: `proofs/IrvingLeather.irving_leather_pow_two.R1.H3.R1.H1.lean`, `proofs/IrvingLeather.irving_leather_pow_two.R1.H3.R1.H2.lean`, `proofs/IrvingLeather.irving_leather_pow_two.lean`. The upstream earliest-pending view returned no entries for the checked paths. The Lean evidence is the linked hash-pinned declaration records. No Lean check or desk claim was run.
