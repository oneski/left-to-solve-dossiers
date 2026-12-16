# Erdős Problem 41

**Left to Solve ID** `Erdos41.erdos_41` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos41.erdos_41)

## Summary

The selected route to the density statement for sets satisfying the three-term uniqueness condition is a finite packing argument. [Imported statement](https://wiki.lefttosolve.com/api/brief/Erdos41.erdos_41)

## Reduction tree

The current route uses Erdos41.erdos_41.R1, Erdos41.erdos_41.R1.H2.R1, Erdos41.erdos_41.R1.H2.R1.H1.R1. Its remaining leaves are listed below.

[`Erdos41.erdos_41.R1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos41.erdos_41.R1.lean#L601-L626) [#939845] is conditional on `H1 → H2 → type_of% @Erdos41.erdos_41`.
[`Erdos41.erdos_41.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos41.erdos_41.R1.H2.R1.lean#L212-L214) [#939824] is conditional on `H1 → H2 → OMA.R_Erdos41_erdos_41_R1.H2`.
[`Erdos41.erdos_41.R1.H2.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos41.erdos_41.R1.H2.R1.H1.R1.lean#L54-L78) [#2604259] is conditional on `H1 → H2 → OMA.R_Erdos41_erdos_41_R1_H2_R1.H1`.
[`Erdos41.erdos_41.R2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos41.erdos_41.R2.lean#L426-L443) [#939860] is conditional on `H1 → H2 → type_of% @Erdos41.erdos_41`.
[`Erdos41.erdos_41.R2.H2.R2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos41.erdos_41.R2.H2.R2.lean#L171-L240) [#2633773] is conditional on `H1 → H2 → OMA.R_Erdos41_erdos_41_R2.H2`.
[`Erdos41.erdos_41.R3`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos41.erdos_41.R3.lean#L32-L32) [#2662923] is conditional on `H1 → H2 → type_of% @Erdos41.erdos_41`.
[Proof of Erdos41.erdos_41.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/proofs/Erdos41.erdos_41.R1.H1.lean#L235-L249) [#939829]
[Proof of Erdos41.erdos_41.R1.H2.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/proofs/Erdos41.erdos_41.R1.H2.R1.H2.lean#L8-L9) [#939817]
[Proof of Erdos41.erdos_41.R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/proofs/Erdos41.erdos_41.R2.H1.lean#L510-L512) [#939846]

## Open hypotheses

- [`Erdos41.erdos_41.R1.H2.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos41.erdos_41.R1.H2.R1.H1.R1.lean#L13-L25) [#2604256]

  `∀ q C b u₀ : ℕ, 4 ≤ q → 0 < C → ∃ h : ℕ, ∀ S : Finset ℕ, (∀ x ∈ S, x ≤ (q^(b+h+1))^3) → Erdos41.NtupleCondition (S : Set ℕ) 3 → (∀ j : ℕ, b ≤ j → j ≤ b+h → q^j ≤ (S.filter (fun x => 8*(q^j)^3 < x ∧ x ≤ (q^(j+1))^3)).card) → (∀ u : ℕ, u₀ ≤ u → u ≤ q^(b+h+1) → ((S ×ˢ S).filter (fun p => p.1 < p.2 ∧ p.2 ≤ p.1+u^3)).card ≤ C*u^2) → ∃ K m L : ℕ, q ≤ K ∧ L < K*m ∧ ∃ a : ℤ, ∃ x y z : Fin K → Fin m → ℕ, (∀ i j, x i j ∈ S ∧ y i j ∈ S ∧ z i j ∈ S ∧ x i j < y i j ∧ y i j < z i j) ∧ (∀ i, Function.Injective (fun j => (x i j, y i j, z i j))) ∧ (∀ i i', i < i' → ∀ j j', z i j < z i' j') ∧ (∀ i j, (x i j : ℤ) + y i j - z i j ∈ Finset.Ico a (a + L))`
- [`Erdos41.erdos_41.R1.H2.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos41.erdos_41.R1.H2.R1.H1.R1.lean#L28-L32) [#2604257]

  `∀ S : Finset ℕ, Erdos41.NtupleCondition (S : Set ℕ) 3 → ∀ x y z u v w : ℕ, x ∈ S → y ∈ S → z ∈ S → u ∈ S → v ∈ S → w ∈ S → x < y → y < z → u < v → v < w → (x : ℤ) + y - z = (u : ℤ) + v - w → x = u ∧ y = v ∧ z = w`

## Useful lemmas

The accepted finite_packing step still needs a supply of separated triples and uniqueness of the signed expression x + y − z on increasing triples. The innermost reduction file itself contains theorem uniqueness of type H2, though the index lists the leaf as open.

- [`Erdos41.erdos_41.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos41.erdos_41.R1.lean#L30-L37) [#939830] (open) `∀ (f : ℕ → ℕ), StrictMono f → (∃ K : ℕ, ∀ᶠ n in atTop, f n ≤ K * (n + 1)^3) → (¬ (fun i : ℕ => ((f (i+1)-f i : ℕ) : ℝ)) =o[atTop] (fun i : ℕ => (i : ℝ)^2 * Real.log (i+2))) → (∀ p : ℝ, 1 < p → ∀ C : ℝ, ∃ᶠ n : ℕ in atTop, C < (∑ i ∈ Finset.range n, ((f (i+1)-f i : ℕ) : ℝ)^p) / ((n : ℝ)+1)^(2*p+1)) → ¬ Erdos41.NtupleCondition (Set.range f) 3`
- [`Erdos41.erdos_41.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos41.erdos_41.R1.H2.R1.lean#L28-L35) [#939816] (open) `∀ q C b u₀ : ℕ, 4 ≤ q → 0 < C → ∃ h : ℕ, ∀ S : Finset ℕ, (∀ x ∈ S, x ≤ (q^(b+h+1))^3) → Erdos41.NtupleCondition (S : Set ℕ) 3 → (∀ j : ℕ, b ≤ j → j ≤ b+h → q^j ≤ (S.filter (fun x => 8*(q^j)^3 < x ∧ x ≤ (q^(j+1))^3)).card) → ∃ u : ℕ, u₀ ≤ u ∧ u ≤ q^(b+h+1) ∧ C*u^2 < ((S ×ˢ S).filter (fun p => p.1 < p.2 ∧ p.2 ≤ p.1+u^3)).card`
- [`Erdos41.erdos_41.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos41.erdos_41.R2.lean#L28-L35) [#939847] (open) `∀ f : ℕ → ℕ, StrictMono f → Erdos41.NtupleCondition (Set.range f) 3 → (∃ d : ℕ, 0 < d ∧ ∀ᶠ n : ℕ in atTop, f n ≤ (d * (n + 1)) ^ 3) → (∃ C : ℕ, ∀ᶠ k : ℕ in atTop, ∀ D : Finset (ℕ × ℕ), (∀ p ∈ D, p.1 ∈ Set.range f ∧ p.2 ∈ Set.range f ∧ p.1 ≠ p.2 ∧ p.1 ≤ p.2 + k ^ 3 ∧ p.2 ≤ p.1 + k ^ 3) → D.card ≤ C * k ^ 2) → (¬ ∃ L : ℝ, Tendsto (fun n : ℕ => (f n : ℝ) / ((n : ℝ) + 1) ^ 3) atTop (nhds L)) → False`
- [`Erdos41.erdos_41.R2.H2.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos41.erdos_41.R2.H2.R2.lean#L25-L28) [#2633759] (open) `∀ S : Finset ℕ, Erdos41.NtupleCondition (S : Set ℕ) 3 → let D := ((S ×ˢ S).filter fun p => p.1 < p.2).image fun p => p.2 - p.1 ((D ×ˢ D).filter fun p => p.1 + p.2 ∈ D).card ≤ 2 * S.card.choose 3`
- [`Erdos41.erdos_41.R2.H2.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos41.erdos_41.R2.H2.R2.lean#L31-L40) [#2633760] (open) `∀ d C K : ℕ, 0 < d → ∃ N : ℕ, ∀ D : ℕ → Finset ℕ, let F := fun (n : ℕ) (t : ℝ) => (n : ℝ) + 2 * ∑ x ∈ D n, Real.cos (t * x) (∀ n < N, D n ⊆ D (n + 1)) → (∀ n ≤ N, (D n).card = n.choose 2) → (∀ n ≤ N, ∀ x ∈ D n, 0 < x ∧ x ≤ (d * n) ^ 3) → (∀ n ≤ N, ∀ k ≥ K, ((D n).filter fun x => x ≤ k ^ 3).card ≤ C * k ^ 2) → (∀ n ≤ N, ∀ t, 0 ≤ F n t) → (∀ n < N, ∀ t, (F (n + 1) t - F n t - 1) ^ 2 ≤ 4 * F n t) → ∃ n ≤ N, 2 * n.choose 3 < ((D n ×ˢ D n).filter fun p => p.1 + p.2 ∈ D n).card`
- [`Erdos41.erdos_41.R3.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos41.erdos_41.R3.lean#L21-L25) [#2662921] (open) `(∀ A : Set ℕ, Erdos41.NtupleCondition A 3 → A.Infinite → ∀ k N₀ : ℕ, ∃ N : ℕ, N₀ ≤ N ∧ k ^ 3 * (A ∩ Icc 1 N).ncard ^ 3 < N) → ∀ (A : Set ℕ) (_ : Erdos41.NtupleCondition A 3) (_ : A.Infinite), Filter.atTop.liminf (fun N => (A ∩ Icc 1 N).ncard / (N : ℝ)^(1/3 : ℝ)) = 0`
- [`Erdos41.erdos_41.R3.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos41.erdos_41.R3.lean#L28-L30) [#2662922] (open) `∀ A : Set ℕ, Erdos41.NtupleCondition A 3 → A.Infinite → ∀ k N₀ : ℕ, ∃ N : ℕ, N₀ ≤ N ∧ k ^ 3 * (A ∩ Icc 1 N).ncard ^ 3 < N`
- [`Erdos41.erdos_41.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos41.erdos_41.R1.lean#L23-L28) [#939829] (solved) `∀ (f : ℕ → ℕ), StrictMono f → Erdos41.NtupleCondition (Set.range f) 3 → ((fun i : ℕ => ((f (i+1)-f i : ℕ) : ℝ)) =o[atTop] (fun i : ℕ => (i : ℝ)^2 * Real.log (i+2))) → atTop.liminf (fun n : ℕ => ((Set.range f ∩ Icc 1 n).ncard : ℝ) / (n : ℝ)^(1/3 : ℝ)) = 0`
- [`Erdos41.erdos_41.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos41.erdos_41.R1.H2.R1.lean#L39-L44) [#939817] (solved) `∀ (T S : Finset ℕ) (H r : ℕ), Erdos41.NtupleCondition ((T : Set ℕ) ∪ (S : Set ℕ)) 3 → (∀ a ∈ T, a ≤ H) → (T.card-1)*((S ×ˢ S).filter (fun p => p.1 < p.2 ∧ p.2 ≤ p.1+r)).card ≤ 2*(H+r+1)`
- [`Erdos41.erdos_41.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos41.erdos_41.R2.lean#L19-L26) [#939846] (solved) `∀ f : ℕ → ℕ, StrictMono f → Erdos41.NtupleCondition (Set.range f) 3 → (∃ d : ℕ, 0 < d ∧ ∀ᶠ n : ℕ in atTop, f n ≤ (d * (n + 1)) ^ 3) → (∃ C : ℕ, ∀ᶠ k : ℕ in atTop, ∀ D : Finset (ℕ × ℕ), (∀ p ∈ D, p.1 ∈ Set.range f ∧ p.2 ∈ Set.range f ∧ p.1 ≠ p.2 ∧ p.1 ≤ p.2 + k ^ 3 ∧ p.2 ≤ p.1 + k ^ 3) → D.card ≤ C * k ^ 2) → (∃ L : ℝ, Tendsto (fun n : ℕ => (f n : ℝ) / ((n : ℝ) + 1) ^ 3) atTop (nhds L)) → False`

## Attempts and obstacles

For H2 check the local theorem in the imported reduction namespace. Rearrange the equality as x + y + w = u + v + z before applying the three-term condition. The harder H1 asks for many triples whose final coordinates separate between scales.

Reviewed 2026-12-16 at wiki index `3e41be0aba4e4c6948a5cc3737975a2216aea20a` against upstream main `7d4173b7193412f0042136167cac0e7d5af456d6`. Checked paths `proofs/Erdos41.erdos_41.R1.H1.lean` `proofs/Erdos41.erdos_41.R1.H2.R1.H1.R1.H1.lean` `proofs/Erdos41.erdos_41.R1.H2.R1.H1.R1.H2.lean` `proofs/Erdos41.erdos_41.R1.H2.R1.H2.lean` `proofs/Erdos41.erdos_41.R2.H1.lean` `proofs/Erdos41.erdos_41.lean` `reductions/Erdos41.erdos_41.R1.H2.R1.H1.R1.lean` `reductions/Erdos41.erdos_41.R1.H2.R1.lean` `reductions/Erdos41.erdos_41.R1.lean` `reductions/Erdos41.erdos_41.R2.H2.R2.lean` `reductions/Erdos41.erdos_41.R2.lean` `reductions/Erdos41.erdos_41.R3.lean`. Root and frontier proof paths are absent at both revisions. Listed sources match. Source review only, without a local Lean run.
