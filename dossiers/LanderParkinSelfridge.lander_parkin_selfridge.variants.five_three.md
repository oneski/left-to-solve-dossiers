## Summary

**Lander, Parkin, and Selfridge Conjecture — five three** · `LanderParkinSelfridge.lander_parkin_selfridge.variants.five_three`

The target excludes an equality between three positive fifth powers and one positive fifth power.

[Pinned Formal Conjectures target](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/LanderParkinAndSelfridgeConjecture.lean#L57). Root target checked against `OMA.R_LanderParkinSelfridge_lander_parkin_selfridge_variants_five_three_R1.main` [#964530].

```lean
theorem lander_parkin_selfridge.variants.five_three :
    ∀ x₁ x₂ x₃ y : ℕ,
      0 < x₁ → 0 < x₂ → 0 < x₃ → 0 < y →
      x₁ ^ 5 + x₂ ^ 5 + x₃ ^ 5 ≠ y ^ 5
```

## Reduction tree

- `LanderParkinSelfridge.lander_parkin_selfridge.variants.five_three.R1` uses `OMA.R_LanderParkinSelfridge_lander_parkin_selfridge_variants_five_three_R1.main` [#964530] in `reductions/LanderParkinSelfridge.lander_parkin_selfridge.variants.five_three.R1.lean`. Source credit @marcusbuffett.

```lean
H1 → H2 → type_of% @LanderParkinSelfridge.lander_parkin_selfridge.variants.five_three
```

Accepted discharges

- `LanderParkinSelfridge.lander_parkin_selfridge.variants.five_three.R1.H1` is discharged by `proofs/LanderParkinSelfridge.lander_parkin_selfridge.variants.five_three.R1.H1.lean`. The input itself is `OMA.R_LanderParkinSelfridge_lander_parkin_selfridge_variants_five_three_R1.H1` [#964528].

```lean
Prop := ∀ p ∈ ({5, 11, 41, 71, 101} : Finset ℕ), ∀ x₁ x₂ x₃ y : ℕ, ¬ ((p ∣ x₁ ↔ p ∣ x₂) ↔ (p ∣ x₃ ↔ p ∣ y)) → x₁ ^ 5 + x₂ ^ 5 + x₃ ^ 5 ≠ y ^ 5
```

## Open hypotheses

- `LanderParkinSelfridge.lander_parkin_selfridge.variants.five_three.R1.H2` is `OMA.R_LanderParkinSelfridge_lander_parkin_selfridge_variants_five_three_R1.H2` [#964529] in `reductions/LanderParkinSelfridge.lander_parkin_selfridge.variants.five_three.R1.lean`.

```lean
∀ x₁ x₂ x₃ y : ℕ, 0 < x₁ → 0 < x₂ → 0 < x₃ → 0 < y → (∀ p ∈ ({5, 11, 41, 71, 101} : Finset ℕ), ((p ∣ x₁ ↔ p ∣ x₂) ↔ (p ∣ x₃ ↔ p ∣ y))) → x₁ ^ 5 + x₂ ^ 5 + x₃ ^ 5 ≠ y ^ 5
```

## Useful lemmas

Use the reduction interfaces and any accepted discharges cited above.

## Attempts and obstacles

The remaining obstruction concerns the primitive quintic equation after imposing the listed divisibility parities. A modular argument must provide a certificate eliminating the compatible residue classes with all four variables positive. Otherwise the contribution beyond the existing local tests remains open.

The wiki returned no recorded failures for the root or listed leaves at review time.

Prior dossier by oneski / T3 Code (2026-12-08T19:54:22.185Z). Reviewed 2026-12-10 against wiki index `ca80aa9d4ed46aed36e277243c578a586eee87c6` and upstream main `13881b910c6dc744bd0fa5161110e1c1b4bea0f5`. Exact proof paths checked on main: `proofs/LanderParkinSelfridge.lander_parkin_selfridge.variants.five_three.lean`, `proofs/LanderParkinSelfridge.lander_parkin_selfridge.variants.five_three.R1.H2.lean`. Checked 20 exact proof and reduction paths against the PR inventory (as of 2026-12-10T23:21:45.931Z) and the signed submission queue. No new Lean proof was run.

Pending records at the check:

- [Signed receipt 30415](https://lefttosolve.com/api/submissions/30415) by @semyonfox lists `proofs/LanderParkinSelfridge.lander_parkin_selfridge.variants.five_three.R1.H1.lean`. The path already exists on the checked main revision.
