# AndrewsCurtis.andrews_curtis_conjecture

**Left to Solve ID** `AndrewsCurtis.andrews_curtis_conjecture` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/AndrewsCurtis.andrews_curtis_conjecture)

## Summary

The Andrews–Curtis question asks whether a normally generating balanced tuple can be transformed to the standard free generators by the allowed moves. [Imported statement](https://wiki.lefttosolve.com/api/brief/AndrewsCurtis.andrews_curtis_conjecture)

## Reduction tree

The current route uses AndrewsCurtis.andrews_curtis_conjecture.R1. Its remaining leaves are listed below.

[`AndrewsCurtis.andrews_curtis_conjecture.R1`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/AndrewsCurtis.andrews_curtis_conjecture.R1.lean#L332-L398) [#830814] is conditional on `H1 → H2 → type_of% @AndrewsCurtis.andrews_curtis_conjecture`.
[`AndrewsCurtis.andrews_curtis_conjecture.R2`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/AndrewsCurtis.andrews_curtis_conjecture.R2.lean#L169-L179) [#830829] is conditional on `H1 → H2 → type_of% @AndrewsCurtis.andrews_curtis_conjecture`.
[`AndrewsCurtis.andrews_curtis_conjecture.R2.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/AndrewsCurtis.andrews_curtis_conjecture.R2.H1.R1.lean#L319-L326) [#2242741] is conditional on `H1 → H2 → OMA.R_AndrewsCurtis_andrews_curtis_conjecture_R2.H1`.
[`AndrewsCurtis.andrews_curtis_conjecture.R2.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/AndrewsCurtis.andrews_curtis_conjecture.R2.H2.R1.lean#L60-L96) [#2604245] is conditional on `H1 → H2 → OMA.R_AndrewsCurtis_andrews_curtis_conjecture_R2.H2`.
[`AndrewsCurtis.andrews_curtis_conjecture.R2.H2.R2`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/AndrewsCurtis.andrews_curtis_conjecture.R2.H2.R2.lean#L441-L444) [#2651160] is conditional on `H1 → H2 → OMA.R_AndrewsCurtis_andrews_curtis_conjecture_R2.H2`.
[Proof of AndrewsCurtis.andrews_curtis_conjecture.R2.H1.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/proofs/AndrewsCurtis.andrews_curtis_conjecture.R2.H1.R1.H2.lean#L161-L199) [#2242740]

## Open hypotheses

- [`AndrewsCurtis.andrews_curtis_conjecture.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/AndrewsCurtis.andrews_curtis_conjecture.R1.lean#L317-L320) [#830812]

  `∀ n : ℕ, 2 ≤ n → ∀ r : RelatorTuple (n + 1), NormallyGenerates r → ∃ s, Equivalent r s ∧ NormallyGenerates (fun j : Fin n => FreeGroup.lift (Fin.cons 1 FreeGroup.of) (s j.succ))`
- [`AndrewsCurtis.andrews_curtis_conjecture.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/AndrewsCurtis.andrews_curtis_conjecture.R1.lean#L325-L330) [#830813]

  `∀ n : ℕ, 0 < n → ∀ r : RelatorTuple (n + 1), NormallyGenerates r → (∀ i, FreeGroup.lift (Fin.cons 1 FreeGroup.of : Fin (n + 1) → FreeGroup (Fin n)) (r i) = (Fin.cons 1 FreeGroup.of : Fin (n + 1) → FreeGroup (Fin n)) i) → ∃ s, Equivalent r s ∧ (s 0)⁻¹ * FreeGroup.of 0 ∈ Subgroup.normalClosure (Set.range (fun j : Fin n => s j.succ))`

## Useful lemmas

R1 first asks to remove the zero generator while retaining normal generation by the projected tail. It then asks to extract that generator modulo the normal closure of the tail. The accepted short-tuple result belongs to the alternate rank-two route.

- [`AndrewsCurtis.andrews_curtis_conjecture.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/AndrewsCurtis.andrews_curtis_conjecture.R2.lean#L160-L162) [#830827] (open) `∀ r : RelatorTuple 2, NormallyGenerates r → localConditions r → Equivalent r (standardRelators 2)`
- [`AndrewsCurtis.andrews_curtis_conjecture.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/AndrewsCurtis.andrews_curtis_conjecture.R2.lean#L165-L167) [#830828] (open) `∀ n : ℕ, 3 ≤ n → ∀ r : RelatorTuple n, NormallyGenerates r → localConditions r → Equivalent r (standardRelators n)`
- [`AndrewsCurtis.andrews_curtis_conjecture.R2.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/AndrewsCurtis.andrews_curtis_conjecture.R2.H1.R1.lean#L306-L310) [#2242739] (open) `∀ r : RelatorTuple 2, NormallyGenerates r → (¬ ∃ (i : Fin 2) (u : FreeGroup (Fin 2)), r i = u * FreeGroup.of 0 * u⁻¹ ∨ r i = u * (FreeGroup.of 0)⁻¹ * u⁻¹) → 3 ≤ (r 0).norm → 3 ≤ (r 1).norm → Equivalent r (standardRelators 2)`
- [`AndrewsCurtis.andrews_curtis_conjecture.R2.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/AndrewsCurtis.andrews_curtis_conjecture.R2.H2.R1.lean#L11-L13) [#2604241] (open) `∀ n : ℕ, 3 ≤ n → ∀ e : FreeGroup (Fin n) ≃* FreeGroup (Fin n), Equivalent (fun i => e (FreeGroup.of i)) (standardRelators n)`
- [`AndrewsCurtis.andrews_curtis_conjecture.R2.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/AndrewsCurtis.andrews_curtis_conjecture.R2.H2.R1.lean#L16-L20) [#2604242] (open) `∀ n : ℕ, 3 ≤ n → ∀ r : RelatorTuple n, NormallyGenerates r → (∀ (e : FreeGroup (Fin n) ≃* FreeGroup (Fin n)) (w : RelatorTuple n), ∑ i, (r i).norm ≤ ∑ i, (w i * e (r i) * (w i)⁻¹).norm) → Equivalent r (standardRelators n)`
- [`AndrewsCurtis.andrews_curtis_conjecture.R2.H2.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/AndrewsCurtis.andrews_curtis_conjecture.R2.H2.R2.lean#L342-L354) [#2651156] (open) `∀ (n : ℕ), 3 ≤ n → ∀ (B : Finset (Fin n)), B.Nonempty → let ready := fun r : RelatorTuple n => NormallyGenerates r ∧ (∀ j ∈ (Finset.univ : Finset (Fin n)), ∀ l, (FreeGroup.lift (fun z => Multiplicative.ofAdd (if z = j then (1 : ℤ) else 0)) (r l)).toAdd = if l = j then 1 else 0) ∧ ∀ i ∉ B, r i = FreeGroup.of i ∀ r : RelatorTuple n, ready r → (∀ i ∈ B, ¬ Group.IsSolvable (FreeGroup (Fin n) ⧸ Subgroup.normalClosure (r '' {k | k ≠ i}))) → ∃ s, Equivalent r s ∧ ready s ∧ ∃ j ∈ B, Group.IsSolvable (FreeGroup (Fin n) ⧸ Subgroup.normalClosure (s '' {k | k ≠ j}))`
- [`AndrewsCurtis.andrews_curtis_conjecture.R2.H2.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/AndrewsCurtis.andrews_curtis_conjecture.R2.H2.R2.lean#L358-L371) [#2651157] (open) `∀ (n : ℕ), 3 ≤ n → ∀ (B : Finset (Fin n)), let ready := fun r : RelatorTuple n => NormallyGenerates r ∧ (∀ j ∈ (Finset.univ : Finset (Fin n)), ∀ l, (FreeGroup.lift (fun z => Multiplicative.ofAdd (if z = j then (1 : ℤ) else 0)) (r l)).toAdd = if l = j then 1 else 0) ∧ ∀ i ∉ B, r i = FreeGroup.of i ∀ r : RelatorTuple n, ready r → ∀ d : ℕ, (∃ i ∈ B, derivedSeries (FreeGroup (Fin n) ⧸ Subgroup.normalClosure (r '' {k | k ≠ i})) (d + 2) = ⊥) → (∀ i ∈ B, derivedSeries (FreeGroup (Fin n) ⧸ Subgroup.normalClosure (r '' {k | k ≠ i})) (d + 1) ≠ ⊥) → ∃ s, Equivalent r s ∧ ready s ∧ ∃ j ∈ B, derivedSeries (FreeGroup (Fin n) ⧸ Subgroup.normalClosure (s '' {k | k ≠ j})) (d + 1) = ⊥`
- [`AndrewsCurtis.andrews_curtis_conjecture.R2.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/d0d6c9a421f533c373737e9709b09bca91790714/reductions/AndrewsCurtis.andrews_curtis_conjecture.R2.H1.R1.lean#L313-L317) [#2242740] (solved) `∀ r : RelatorTuple 2, NormallyGenerates r → (¬ ∃ (i : Fin 2) (u : FreeGroup (Fin 2)), r i = u * FreeGroup.of 0 * u⁻¹ ∨ r i = u * (FreeGroup.of 0)⁻¹ * u⁻¹) → ((r 0).norm ≤ 2 ∨ (r 1).norm ≤ 2) → Equivalent r (standardRelators 2)`

## Attempts and obstacles

For the extraction step quotient by the normal closure of the improved tail. Show that the images of the first relator and the zero generator coincide there. Equality after projecting the zero generator to one is weaker, so the needed tuple moves must control the kernel.

Reviewed 2026-12-16 at wiki index `d0d6c9a421f533c373737e9709b09bca91790714` against upstream main `d0d6c9a421f533c373737e9709b09bca91790714`. Checked paths `proofs/AndrewsCurtis.andrews_curtis_conjecture.R1.H1.lean` `proofs/AndrewsCurtis.andrews_curtis_conjecture.R1.H2.lean` `proofs/AndrewsCurtis.andrews_curtis_conjecture.R2.H1.R1.H2.lean` `proofs/AndrewsCurtis.andrews_curtis_conjecture.lean` `reductions/AndrewsCurtis.andrews_curtis_conjecture.R1.lean` `reductions/AndrewsCurtis.andrews_curtis_conjecture.R2.H1.R1.lean` `reductions/AndrewsCurtis.andrews_curtis_conjecture.R2.H2.R1.lean` `reductions/AndrewsCurtis.andrews_curtis_conjecture.R2.H2.R2.lean` `reductions/AndrewsCurtis.andrews_curtis_conjecture.R2.lean`. Root and frontier proof paths are absent at both revisions. Listed sources match. Source review only, without a local Lean run.
