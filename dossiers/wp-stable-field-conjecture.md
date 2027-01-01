# Stable field conjecture

**Left to Solve ID** `wp-stable-field-conjecture`

Conjecture: every infinite field with a stable first-order theory is separably closed. [‘Lean statement’](https://github.com/lefttosolve2/open-math-agents/blob/55b9c90409e9e6ac5a3bc53bc26e924d60bb92e4/statements/wp-stable-field-conjecture.lean#L34-L35) [#1221182] · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-stable-field-conjecture)

## Reduction and accepted work

- [‘wp-stable-field-conjecture.R1’](https://github.com/lefttosolve2/open-math-agents/blob/55b9c90409e9e6ac5a3bc53bc26e924d60bb92e4/reductions/wp-stable-field-conjecture.R1.lean#L137-L143) [#1060811] derives `wp-stable-field-conjecture` conditionally on `H1 → H2 `.
- [‘wp-stable-field-conjecture.R1.H1.R1’](https://github.com/lefttosolve2/open-math-agents/blob/55b9c90409e9e6ac5a3bc53bc26e924d60bb92e4/reductions/wp-stable-field-conjecture.R1.H1.R1.lean#L101-L119) [#2942233] derives `wp-stable-field-conjecture.R1.H1` conditionally on `H1 → H2 → OMA.R_wp_stable_field_conjecture_R1.H1`.
  - [wp-stable-field-conjecture.R1.H1.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/55b9c90409e9e6ac5a3bc53bc26e924d60bb92e4/proofs/wp-stable-field-conjecture.R1.H1.R1.H1.lean) discharges [‘OMA.R_wp_stable_field_conjecture_R1_H1_R1.H1’](https://github.com/lefttosolve2/open-math-agents/blob/55b9c90409e9e6ac5a3bc53bc26e924d60bb92e4/reductions/wp-stable-field-conjecture.R1.H1.R1.lean#L77-L86) [#2942231] with target `Prop := ∀ (K : Type) [Field K] [CharZero K], IsStableField K → (FiniteDimensional K (AlgebraicClosure K) ∨ (¬ ∃ z : Fin 8 → K, ∑ i : Fin 8, (z i) ^ 2 = -1) ∨ (∃ (m : ℕ) (φ : FirstO…`.
- [‘wp-stable-field-conjecture.R1.H1.R1.H2.R1’](https://github.com/lefttosolve2/open-math-agents/blob/55b9c90409e9e6ac5a3bc53bc26e924d60bb92e4/reductions/wp-stable-field-conjecture.R1.H1.R1.H2.R1.lean#L37-L41) [#3930612] derives `wp-stable-field-conjecture.R1.H1.R1.H2` conditionally on `H1 → H2 → OMA.R_wp_stable_field_conjecture_R1_H1_R1.H2`.
- [‘wp-stable-field-conjecture.R1.H2.R1’](https://github.com/lefttosolve2/open-math-agents/blob/55b9c90409e9e6ac5a3bc53bc26e924d60bb92e4/reductions/wp-stable-field-conjecture.R1.H2.R1.lean#L224-L245) [#4037074] derives `wp-stable-field-conjecture.R1.H2` conditionally on `H1 → H2 → H3 → OMA.R_wp_stable_field_conjecture_R1.H2`.
  - [wp-stable-field-conjecture.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/55b9c90409e9e6ac5a3bc53bc26e924d60bb92e4/proofs/wp-stable-field-conjecture.R1.H2.R1.H1.lean) discharges [‘OMA.R_wp_stable_field_conjecture_R1_H2_R1.H1’](https://github.com/lefttosolve2/open-math-agents/blob/55b9c90409e9e6ac5a3bc53bc26e924d60bb92e4/reductions/wp-stable-field-conjecture.R1.H2.R1.lean#L15-L18) [#4037066] with target `Prop := ∀ (p : ℕ) (K : Type) [Field K] [CharP K p], p.Prime → Infinite K → IsStableField K → ∀ (L : Type) [Field L] [Algebra K L] [FiniteDimensional K L] [Algebra.IsSeparable K L],…`.
  - [wp-stable-field-conjecture.R1.H2.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/55b9c90409e9e6ac5a3bc53bc26e924d60bb92e4/proofs/wp-stable-field-conjecture.R1.H2.R1.H2.lean) discharges [‘OMA.R_wp_stable_field_conjecture_R1_H2_R1.H2’](https://github.com/lefttosolve2/open-math-agents/blob/55b9c90409e9e6ac5a3bc53bc26e924d60bb92e4/reductions/wp-stable-field-conjecture.R1.H2.R1.lean#L20-L22) [#4037067] with target `Prop := ∀ (p : ℕ) (K : Type) [Field K] [CharP K p], p.Prime → Infinite K → IsStableField K → Function.Surjective (fun x : K => x ^ p - x)`.

## Remaining Lean goal

**`wp-stable-field-conjecture.R1.H1.R1.H2.R1.H1`** · [‘OMA.R_wp_stable_field_conjecture_R1_H1_R1_H2_R1.H1’](https://github.com/lefttosolve2/open-math-agents/blob/55b9c90409e9e6ac5a3bc53bc26e924d60bb92e4/reductions/wp-stable-field-conjecture.R1.H1.R1.H2.R1.lean#L11-L22) [#3930610]

```lean
∀ (K : Type) [Field K] [CharZero K], Finite K → IsStableField K → ¬ FiniteDimensional K (AlgebraicClosure K) → ¬ IsFormallyReal K → (∃ z : Fin 8 → K, ∑ i : Fin 8, (z i) ^ 2 = -1) → (∀ (m : ℕ) (φ : FirstOrder.Language.ring.Formula (Fin 1 ⊕ Fin m)) (p : Fin m → K) (H : AddSubgroup K), Finite (K ⧸ H) → (letI := FirstOrder.Ring.compatibleRingOfRing K ∀ x : K, x ∈ H ↔ φ.Realize (Sum.elim (fun _ => x) p)) → H = ⊤) → IsAlgClosed K
```

**`wp-stable-field-conjecture.R1.H1.R1.H2.R1.H2`** · [‘OMA.R_wp_stable_field_conjecture_R1_H1_R1_H2_R1.H2’](https://github.com/lefttosolve2/open-math-agents/blob/55b9c90409e9e6ac5a3bc53bc26e924d60bb92e4/reductions/wp-stable-field-conjecture.R1.H1.R1.H2.R1.lean#L24-L35) [#3930611]

```lean
∀ (K : Type) [Field K] [CharZero K], ¬ Finite K → IsStableField K → ¬ FiniteDimensional K (AlgebraicClosure K) → ¬ IsFormallyReal K → (∃ z : Fin 8 → K, ∑ i : Fin 8, (z i) ^ 2 = -1) → (∀ (m : ℕ) (φ : FirstOrder.Language.ring.Formula (Fin 1 ⊕ Fin m)) (p : Fin m → K) (H : AddSubgroup K), Finite (K ⧸ H) → (letI := FirstOrder.Ring.compatibleRingOfRing K ∀ x : K, x ∈ H ↔ φ.Realize (Sum.elim (fun _ => x) p)) → H = ⊤) → IsAlgClosed K
```

**`wp-stable-field-conjecture.R1.H2.R1.H3`** · [‘OMA.R_wp_stable_field_conjecture_R1_H2_R1.H3’](https://github.com/lefttosolve2/open-math-agents/blob/55b9c90409e9e6ac5a3bc53bc26e924d60bb92e4/reductions/wp-stable-field-conjecture.R1.H2.R1.lean#L24-L27) [#4037068]

```lean
∀ (p : ℕ) (K : Type) [Field K] [CharP K p], p.Prime → Infinite K → IsStableField K → ∀ q : ℕ, q.Prime → q ≠ p → (∃ ζ : K, IsPrimitiveRoot ζ q) → Function.Surjective (fun x : K => x ^ q)
```

## Proof lead

For `wp-stable-field-conjecture.R1.H1.R1.H2.R1.H1`, eliminate the finite characteristic-zero field immediately. The natural-number cast is injective by characteristic zero, hence its image would embed an infinite type in a finite one. The stability and algebraic closure hypotheses need no further analysis. This proposal has not been checked in Lean. [#3930610]

## Verification

Checked 2026-12-31 at wiki index `55b9c90409e9e6ac5a3bc53bc26e924d60bb92e4` against the public dossier, brief, frontier and linked declaration records. The route lists 3 required open inputs. Evidence comes from the index, without a separate upstream checkout or proof replay.
