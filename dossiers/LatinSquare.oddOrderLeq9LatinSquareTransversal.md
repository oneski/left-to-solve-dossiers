# Transversals in odd Latin squares of order at most nine

## Summary

`LatinSquare.oddOrderLeq9LatinSquareTransversal` has target `theorem oddOrderLeq9LatinSquareTransversal :     ∀ n ≤ 9, Odd n → ∀ (L : LatinSquare n), ∃ σ, IsTransversal L σ`. [#1029328]

## Reduction tree

- `R1` takes `R1.H1` [#1029325], `R1.H2` [#1029326], `R1.H3` [#1029327] and derives the root. Its conditional conclusion is `H1 → H2 → H3 → type_of% @LatinSquare.oddOrderLeq9LatinSquareTransversal`. [#1029328]
- `R1.H1.R1` takes `R1.H1.R1.H1` [#1029320], `R1.H1.R1.H2` [#1029321] and derives `R1.H1`. Its conditional conclusion is `H1 → H2 → OMA.R_LatinSquare_oddOrderLeq9LatinSquareTransversal_R1.H1`. [#1029324]
- `R1.H1.R1.H2.R1` takes `R1.H1.R1.H2.R1.H1` [#1029317], `R1.H1.R1.H2.R1.H2` [#1029318] and derives `R1.H1.R1.H2`. Its conditional conclusion is `H1 → H2 → OMA.R_LatinSquare_oddOrderLeq9LatinSquareTransversal_R1_H1_R1.H2`. [#1029319]
- `R1.H1.R1.H2.R1.H2.R1` takes `R1.H1.R1.H2.R1.H2.R1.H1` [#1029311], `R1.H1.R1.H2.R1.H2.R1.H2` [#1029312], `R1.H1.R1.H2.R1.H2.R1.H3` [#1029313] and derives `R1.H1.R1.H2.R1.H2`. Its conditional conclusion is `H1 → H2 → H3 → OMA.R_LatinSquare_oddOrderLeq9LatinSquareTransversal_R1_H1_R1_H2_R1.H2`. [#1029314]

## Open hypotheses

- `LatinSquare.oddOrderLeq9LatinSquareTransversal.R1.H1.R1.H2.R1.H1` asks for `let rows : Fin 5 → Fin 9 → Fin 9 := ![![1, 2, 3, 4, 5, 6, 7, 8, 0], ![1, 2, 3, 4, 5, 6, 0, 8, 7], ![1, 2, 3, 4, 5, 0, 7, 8, 6], ![1, 2, 3, 4, 0, 6, 7, 8, 5], ![1, 2, 3, 4, 0, 6, 5, 8, 7]] let R := {i : Fin 9 // i ≠ 7 ∧ i ≠ 8} ∀ (P : R → Fin 9 → Fin 9) (u : Fin 5), (∀ i, Function.Injective (P i)) → (∀ j, Function.Injective (fun i => P i j)) → (∀ j, P ⟨0,by decide⟩ j = j) → (∀ i, P i 0 = i.val) → (∀ j, P ⟨1,by decide⟩ j = rows u j) → let unused := fun e : Fin 9 × Fin 9 => ∀ i, P i e.1 ≠ e.2 ¬ ∃ χ : (Fin 9 × Fin 9) → Bool, (∀ e f, unused e → unused f → e≠f → (e.1=f.1 ∨ e.2=f.2) → χ e≠χ f) ∧ (∀ e f, unused e → unused f → (∃ σ τ : Equiv.Perm (Fin 9), σ 7=e.1 ∧ σ 8=f.1 ∧ τ 7=e.2 ∧ τ 8=f.2 ∧ ∀ i : R, P i (σ i) = τ i) → χ e=χ f)`. [#1029317]
- `LatinSquare.oddOrderLeq9LatinSquareTransversal.R1.H1.R1.H2.R1.H2.R1.H1` asks for `let R := {i : Fin 9 // i ≠ 7 ∧ i ≠ 8} let row : Fin 9 → Fin 9 := ![1, 2, 3, 0, 5, 6, 4, 8, 7] ∀ (P : R → Fin 9 → Fin 9), (∀ i, Function.Injective (P i)) → (∀ j, Function.Injective (fun i => P i j)) → (∀ j, P ⟨0, by decide⟩ j = j) → (∀ i, P i 0 = i.val) → (∀ j, P ⟨1, by decide⟩ j = row j) → let unused (e : Fin 9 × Fin 9) := ∀ i, P i e.1 ≠ e.2 ∃ e, Relation.ReflTransGen (fun x y : (Fin 9 × Fin 9) × Bool => unused x.1 ∧ unused y.1 ∧ ((x.2 = y.2 ∧ ∃ σ τ : Equiv.Perm (Fin 9), σ 7 = x.1.1 ∧ σ 8 = y.1.1 ∧ τ 7 = x.1.2 ∧ τ 8 = y.1.2 ∧ ∀ i : R, P i (σ i) = τ i) ∨ (x.2 ≠ y.2 ∧ x.1 ≠ y.1 ∧ (x.1.1 = y.1.1 ∨ x.1.2 = y.1.2)))) (e, false) (e, true)`. [#1029311]
- `LatinSquare.oddOrderLeq9LatinSquareTransversal.R1.H1.R1.H2.R1.H2.R1.H2` asks for `let R := {i : Fin 9 // i ≠ 7 ∧ i ≠ 8} let row : Fin 9 → Fin 9 := ![1, 2, 0, 4, 5, 3, 7, 8, 6] ∀ (P : R → Fin 9 → Fin 9), (∀ i, Function.Injective (P i)) → (∀ j, Function.Injective (fun i => P i j)) → (∀ j, P ⟨0, by decide⟩ j = j) → (∀ i, P i 0 = i.val) → (∀ j, P ⟨1, by decide⟩ j = row j) → let unused (e : Fin 9 × Fin 9) := ∀ i, P i e.1 ≠ e.2 ∃ e, Relation.ReflTransGen (fun x y : (Fin 9 × Fin 9) × Bool => unused x.1 ∧ unused y.1 ∧ ((x.2 = y.2 ∧ ∃ σ τ : Equiv.Perm (Fin 9), σ 7 = x.1.1 ∧ σ 8 = y.1.1 ∧ τ 7 = x.1.2 ∧ τ 8 = y.1.2 ∧ ∀ i : R, P i (σ i) = τ i) ∨ (x.2 ≠ y.2 ∧ x.1 ≠ y.1 ∧ (x.1.1 = y.1.1 ∨ x.1.2 = y.1.2)))) (e, false) (e, true)`. [#1029312]
- `LatinSquare.oddOrderLeq9LatinSquareTransversal.R1.H1.R1.H2.R1.H2.R1.H3` asks for `let R := {i : Fin 9 // i ≠ 7 ∧ i ≠ 8} let row : Fin 9 → Fin 9 := ![1, 2, 0, 4, 3, 6, 5, 8, 7] ∀ (P : R → Fin 9 → Fin 9), (∀ i, Function.Injective (P i)) → (∀ j, Function.Injective (fun i => P i j)) → (∀ j, P ⟨0, by decide⟩ j = j) → (∀ i, P i 0 = i.val) → (∀ j, P ⟨1, by decide⟩ j = row j) → let unused (e : Fin 9 × Fin 9) := ∀ i, P i e.1 ≠ e.2 ∃ e, Relation.ReflTransGen (fun x y : (Fin 9 × Fin 9) × Bool => unused x.1 ∧ unused y.1 ∧ ((x.2 = y.2 ∧ ∃ σ τ : Equiv.Perm (Fin 9), σ 7 = x.1.1 ∧ σ 8 = y.1.1 ∧ τ 7 = x.1.2 ∧ τ 8 = y.1.2 ∧ ∀ i : R, P i (σ i) = τ i) ∨ (x.2 ≠ y.2 ∧ x.1 ≠ y.1 ∧ (x.1.1 = y.1.1 ∨ x.1.2 = y.1.2)))) (e, false) (e, true)`. [#1029313]

## Useful lemmas

- The accepted discharge of `R1.H2` establishes `∀ (n : ℕ) [NeZero n], n ∈ ({1,3,5} : Finset ℕ) → ∀ L : LatinSquare n, (∀ i, L.mat 0 i = i) → (∀ i, L.mat i 0 = i) → ∃ σ, IsTransversal L σ`. [#1029326] [#1371420]
- The accepted discharge of `R1.H3` establishes `∀ (n : ℕ) [NeZero n] (L : LatinSquare n), ∃ M : LatinSquare n, (∀ i, M.mat 0 i = i) ∧ (∀ i, M.mat i 0 = i) ∧ ((∃ σ, IsTransversal M σ) → ∃ σ, IsTransversal L σ)`. [#1029327] [#258299]
- The accepted discharge of `R1.H1.R1.H1` establishes `∀ L : LatinSquare 7, ∃ σ, IsTransversal L σ`. [#1029320] [#258292]

## Attempts and obstacles

Split the certificate by the pinned second-row patterns. For the five-pattern leaf, check the forbidden two-coloring predicate on the unused column-symbol pairs. For each of the three remaining patterns, produce paths in the exact signed relation and check them by replaying the permutation witnesses and color flips in Lean. [#1029317] [#1029311] [#1029312] [#1029313]

The wiki returned no failure reports for the root or the selected route’s hypotheses on 2026-12-10. No reuse candidate was tested.

Checked on 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `56085b25e5636d1e261abfb5b10a3f6bf842b463`. The root and listed leaves have no exact accepted proof file at that upstream revision.
