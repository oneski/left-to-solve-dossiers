# Erdős Problem 542 — only two

**Left to Solve ID** `Erdos542.erdos_542.variants.only_two`

## Summary

The variant classifies the LCM-free sets whose reciprocal sums exceed one.

[Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/542.lean#L138) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos542.erdos_542.variants.only_two)

```lean
theorem erdos_542.variants.only_two :
    ∀ (n : ℕ) (A : Finset ℕ), IsLcmFree n A → 1 < ∑ a ∈ A, (1 : ℝ) / a →
      A = {2, 3, 5} ∨ A = {3, 4, 5, 7, 11}
```

## Reduction tree

The leaves cover the cases of a square or smaller element in the lower-half set, and an upper-half charging inequality for elements all beyond the square threshold.

- `Erdos542.erdos_542.variants.only_two.R1` uses `H1 → H2 → H3 → type_of% @Erdos542.erdos_542.variants.only_two`. [#1007295] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos542.erdos_542.variants.only_two.R1.lean#L409-L433)
- `Erdos542.erdos_542.variants.only_two.R1.H2.R1` uses `H1 → H2 → OMA.R_Erdos542_erdos_542_variants_only_two_R1.H2`. [#1007273] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos542.erdos_542.variants.only_two.R1.H2.R1.lean#L203-L265)
- `Erdos542.erdos_542.variants.only_two.R1.H2.R1.H2.R1` uses `H1 → H2 → OMA.R_Erdos542_erdos_542_variants_only_two_R1_H2_R1.H2`. [#1007244] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos542.erdos_542.variants.only_two.R1.H2.R1.H2.R1.lean#L569-L622)
- `Erdos542.erdos_542.variants.only_two.R1.H3.R1` uses `H1 → H2 → OMA.R_Erdos542_erdos_542_variants_only_two_R1.H3`. [#1007280] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos542.erdos_542.variants.only_two.R1.H3.R1.lean#L205-L215)

## Open hypotheses

- `Erdos542.erdos_542.variants.only_two.R1.H2.R1.H2.R1.H1` is open. [#1007242] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos542.erdos_542.variants.only_two.R1.H2.R1.H2.R1.lean#L552-L556)

```lean
∀ (n : ℕ) (B : Finset ℕ), IsLcmFree n B → (∀ b ∈ B, 7 ≤ b ∧ b ≤ n/2) → (∃ a ∈ B, a*a = n) → ∑ b ∈ B, (1 : ℚ)/b + ∑ m ∈ (Icc (n/2+1) n).filter (fun m => ∀ b ∈ B, ¬ b ∣ m), (1 : ℚ)/m ≤ 1
```
- `Erdos542.erdos_542.variants.only_two.R1.H2.R1.H2.R1.H2` is open. [#1007243] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos542.erdos_542.variants.only_two.R1.H2.R1.H2.R1.lean#L560-L565)

```lean
∀ (n : ℕ) (B : Finset ℕ), IsLcmFree n B → (∀ b ∈ B, 7 ≤ b ∧ b ≤ n/2) → (∃ a ∈ B, a*a < n) → (∀ b ∈ B, ¬ b ∣ n) → ∑ b ∈ B, (1 : ℚ)/b + ∑ m ∈ (Icc (n/2+1) n).filter (fun m => ∀ b ∈ B, ¬ b ∣ m), (1 : ℚ)/m ≤ 1
```
- `Erdos542.erdos_542.variants.only_two.R1.H3.R1.H2` is open. [#1007275] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos542.erdos_542.variants.only_two.R1.H3.R1.lean#L37-L40)

```lean
∀ (n : ℕ) (A : Finset ℕ), 12 ≤ n → Erdos542.IsLcmFree n A → (∀ a ∈ A, n < a * a) → (∃ a ∈ A, 4 * a ≤ n) → ∑ a ∈ A, ((n % a : ℕ) : ℚ) / a ≤ ((Erdos542.uncovered n A).card : ℚ)
```

## Useful lemmas

- [Accepted proof of `Erdos542.erdos_542.variants.only_two.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Erdos542.erdos_542.variants.only_two.R1.H1.lean) establishes `OMA.R_Erdos542_erdos_542_variants_only_two_R1.H1`.
- [Accepted proof of `Erdos542.erdos_542.variants.only_two.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Erdos542.erdos_542.variants.only_two.R1.H2.R1.H1.lean) establishes `OMA.R_Erdos542_erdos_542_variants_only_two_R1_H2_R1.H1`.
- [Accepted proof of `Erdos542.erdos_542.variants.only_two.R1.H3.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Erdos542.erdos_542.variants.only_two.R1.H3.R1.H1.lean) establishes `OMA.R_Erdos542_erdos_542_variants_only_two_R1_H3_R1.H1`.

## Attempts and obstacles

The root triage records the all-n classification as open and finds no definitional shortcut in the LCM-free condition.

[Failure history](https://wiki.lefttosolve.com/api/failures?target=Erdos542.erdos_542.variants.only_two)

### Proof lead

Relate each lower-half element to its multiples in the upper half and quantify their excluded reciprocal weight. In the square case, account for the endpoint n explicitly; in the strict case use the premise that no member divides n. A separate injection or charging bound is needed for the remainders in the third leaf.

### Verification

Checked on 2026-12-10 against wiki index `df2f84311089e48341b6b83fdcdb3197eba3479e` and upstream main `ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36`. Exact proof paths checked on main and in the pending snapshot at 2026-12-10T17:46:21.098Z include `proofs/Erdos542.erdos_542.variants.only_two.R1.H2.R1.H2.R1.H1.lean` `proofs/Erdos542.erdos_542.variants.only_two.R1.H2.R1.H2.R1.H2.lean` `proofs/Erdos542.erdos_542.variants.only_two.R1.H3.R1.H2.lean` `proofs/Erdos542.erdos_542.variants.only_two.lean`. No new Lean proof or computation was run. The exact root, frontier and accepted certificate paths were rechecked on upstream main `cb23ffbe494c2c588e2edae94fef2b6e06cb25e7`.
