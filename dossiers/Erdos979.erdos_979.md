# Erdős Problem 979

**Left to Solve ID** `Erdos979.erdos_979`

For each k at least two, find integers with arbitrarily many multiset representations as sums of k prime kth powers. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/979.lean#L38) [#957132] · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos979.erdos_979)

## Reduction and accepted work

- `Erdos979.erdos_979.R1` applies [`OMA.R_Erdos979_erdos_979_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/reductions/Erdos979.erdos_979.R1.lean#L31-L36) [#957132] with dependencies `H1 → H2 → H3 → type_of% @Erdos979.erdos_979`.
- `Erdos979.erdos_979.R1.H3.R3` applies [`OMA.R_Erdos979_erdos_979_R1_H3_R3.main`](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/reductions/Erdos979.erdos_979.R1.H3.R3.lean#L221-L271) [#4254308] with dependencies `H1 → H2 → OMA.R_Erdos979_erdos_979_R1.H3`.
- `Erdos979.erdos_979.R1.H3.R3.H2.R1` applies [`OMA.R_Erdos979_erdos_979_R1_H3_R3_H2_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/reductions/Erdos979.erdos_979.R1.H3.R3.H2.R1.lean#L106-L130) [#4326718] with dependencies `H1 → H2 → OMA.R_Erdos979_erdos_979_R1_H3_R3.H2`.
- [Proof file](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/proofs/Erdos979.erdos_979.R1.H1.lean) for solved input `Erdos979.erdos_979.R1.H1` [#957129] — `Filter.limsup (fun n => (solutionSet n 2).encard) Filter.atTop = ⊤`.
- [Proof file](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/proofs/Erdos979.erdos_979.R1.H2.lean) for solved input `Erdos979.erdos_979.R1.H2` [#957130] — `Filter.limsup (fun n => (solutionSet n 3).encard) Filter.atTop = ⊤`.
- [Proof file](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/proofs/Erdos979.erdos_979.R1.H3.R3.H1.lean) for solved input `Erdos979.erdos_979.R1.H3.R3.H1` [#4254301] — `∀ (j m : ℕ), 0 < j → ∀ (A : Finset ℕ) (R : Multiset ℕ → Prop), (∀ S : Finset ℕ, S.card ≤ A.card + (m - 1) * j → ∃ P : Multiset ℕ, P.card = j ∧ R P ∧ ∀ p ∈ P, p ∉ S) → ∃ T : Finset (Multiset ℕ), T.card = m ∧ (∀ P ∈ T, P.card = j ∧ R P ∧ ∀ p ∈ P, p ∉ A) ∧ ∀ P ∈ T, ∀ Q ∈ T, P ≠ Q → ∀ p ∈ P, p ∉ Q`.
- [Proof file](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/proofs/Erdos979.erdos_979.R1.H3.R3.H2.R1.H1.lean) for solved input `Erdos979.erdos_979.R1.H3.R3.H2.R1.H1` [#4326714] — `∀ (k j : ℕ), 0 < k → 1 ≤ j → let large := fun j : ℕ => ∀ B : ℕ, ∃ n : ℕ, ∀ S : Finset ℕ, S.card ≤ B → ∃ P : Multiset ℕ, P.card = j ∧ (∀ p ∈ P, Nat.Prime p) ∧ (P.map (· ^ k)).sum = n ∧ ∀ p ∈ P, p ∉ S (∀ l, 2 ≤ l → l ≤ j → ¬ large l) → ∃ D : ℕ, ∀ n : ℕ, ∃ S : Finset ℕ, #S ≤ D ∧ ∀ P : Multiset ℕ, P.card = j → (∀ p ∈ P, Nat.Prime p) → (P.map (· ^ k)).sum = n → ∀ p ∈ P, p ∈ S`.

## Remaining Lean goal

`Erdos979.erdos_979.R1.H3.R3.H2.R1.H2` · [`OMA.R_Erdos979_erdos_979_R1_H3_R3_H2_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/reductions/Erdos979.erdos_979.R1.H3.R3.H2.R1.lean#L34-L39) [#4326715]

```lean
∀ k : ℕ, 4 ≤ k → ∃ t : ℕ, t + 2 ≤ k ∧ let R := fun (n p q : ℕ) => Nat.Prime p ∧ Nat.Prime q ∧ ∃ P : Multiset ℕ, P.card = t ∧ (∀ a ∈ P, Nat.Prime a) ∧ p^k + q^k + (P.map (· ^ k)).sum = n ∀ m : ℕ, ∃ (n : ℕ) (x y : Fin m → ℕ), (Matrix.of fun i j => if R n (x i) (y j) then (1 : ZMod 2) else 0).det ≠ 0
```

## Proof lead

A nonzero determinant over the two-element field forces a perfect matching in the support. Try constructing a triangular incidence submatrix by choosing distinct prime labels for representations of the same integer and excluding earlier cross-pairs. Unbounded size needs an independent construction for each fixed exponent. [#4326715]

## Verification

2026-12-31 · Wiki index `3301b4aad2e73f38eda1e35db40dc238aaca991f`. The [frontier](https://wiki.lefttosolve.com/api/frontier/Erdos979.erdos_979) selects 1 open input(s). Only the declarations on this route were checked. The linked indexed declarations and brief supply the statements and statuses. No independent Lean replay or upstream main check. The proposed argument remains unverified. [#957132]
