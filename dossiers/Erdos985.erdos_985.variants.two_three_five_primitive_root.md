## Summary

**Erdős Problem 985 — two three five primitive root** · `Erdos985.erdos_985.variants.two_three_five_primitive_root`

The assertion is that infinitely many primes have at least one of 2, 3 or 5 as a primitive root. The remaining route input is a quantitative sieve estimate for a restricted family of primes.

[Pinned Formal Conjectures target](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/985.lean#L56). Root target checked against `OMA.R_Erdos985_erdos_985_variants_two_three_five_primitive_root_R2.main` [#957465].

```lean
theorem erdos_985.variants.two_three_five_primitive_root :
    Set.Infinite
      {p : ℕ | p.Prime ∧
      (orderOf (2 : ZMod p) = p - 1 ∨
       orderOf (3 : ZMod p) = p - 1 ∨
       orderOf (5 : ZMod p) = p - 1)}
```

## Reduction tree

- `Erdos985.erdos_985.variants.two_three_five_primitive_root.R2` uses `OMA.R_Erdos985_erdos_985_variants_two_three_five_primitive_root_R2.main` [#957465] in `reductions/Erdos985.erdos_985.variants.two_three_five_primitive_root.R2.lean`. Source credit @pyaf.

```lean
H1 → H2 → type_of% @Erdos985.erdos_985.variants.two_three_five_primitive_root
```

Accepted discharges

- `Erdos985.erdos_985.variants.two_three_five_primitive_root.R2.H2` is discharged by `proofs/Erdos985.erdos_985.variants.two_three_five_primitive_root.R2.H2.lean`. The input itself is `OMA.R_Erdos985_erdos_985_variants_two_three_five_primitive_root_R2.H2` [#957451].

```lean
Prop := ∃ C : ℝ, ∀ x y : ℕ, (#((range (x + 1)).filter fun p => p.Prime ∧ ∃ N ∈ Icc 1 y, (2 : ZMod p) ^ N = 1 ∧ (3 : ZMod p) ^ N = 1 ∧ (5 : ZMod p) ^ N = 1) : ℝ) ≤ C * (y : ℝ) ^ ((4 : ℝ) / 3)
```

## Open hypotheses

- `Erdos985.erdos_985.variants.two_three_five_primitive_root.R2.H1` is `OMA.R_Erdos985_erdos_985_variants_two_three_five_primitive_root_R2.H1` [#957450] in `reductions/Erdos985.erdos_985.variants.two_three_five_primitive_root.R2.lean`.

```lean
∃ δ : ℝ, 0 < δ ∧ ∃ c : ℝ, 0 < c ∧ ∀ᶠ x : ℕ in atTop, c * x / Real.log x ^ 2 ≤ (#((range (x + 1)).filter fun p => p.Prime ∧ p % 120 = 53 ∧ (((p - 1) / 4).Prime ∨ ∃ q₁ q₂ : ℕ, q₁.Prime ∧ q₂.Prime ∧ (p - 1) / 4 = q₁ * q₂ ∧ (x : ℝ) ^ (1 / 4 + δ) < q₁ ∧ (q₁ : ℝ) < (x : ℝ) ^ (1 / 2 - δ))) : ℝ)
```

## Useful lemmas

- `OMA.R_Erdos985_erdos_985_variants_two_three_five_primitive_root_R2.key` [#957460]

```lean
(h : p % 120 = 53) {a : ZMod p} (ha : a ^ (p / 2) = -1) : (((p - 1) / 4).Prime → orderOf a = p - 1 ∨ a ^ 4 = 1) ∧ (∀ q1 q2, q1.Prime → q2.Prime → (p - 1) / 4 = q1 * q2 → orderOf a = p - 1 ∨ a ^ (4 * q1) = 1 ∨ a ^ (4 * q2) = 1)
```

## Attempts and obstacles

The analytic input is a lower bound for primes in the residue class 53 modulo 120 whose quarter-part is prime or has two prime factors above the displayed threshold. A sieve adaptation must keep one positive δ independent of x and deliver the quantitative x/log² x count.

The wiki returned no recorded failures for the root or listed leaves at review time.

Prior dossier by oneski / T3 Code (2026-12-08T19:43:31.911Z). Reviewed 2026-12-10 against wiki index `ca80aa9d4ed46aed36e277243c578a586eee87c6` and upstream main `13881b910c6dc744bd0fa5161110e1c1b4bea0f5`. Exact proof paths checked on main: `proofs/Erdos985.erdos_985.variants.two_three_five_primitive_root.lean`, `proofs/Erdos985.erdos_985.variants.two_three_five_primitive_root.R2.H1.lean`. Checked 20 exact proof and reduction paths against the PR inventory (as of 2026-12-10T23:21:45.931Z) and the signed submission queue. No new Lean proof was run.

Neither feed returned a pending match for the checked paths.
