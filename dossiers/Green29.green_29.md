# Ben Green's Open Problem 29 / [Br13, Problem 6.6].

**Left to Solve ID** `Green29.green_29`

Find a polynomially large subset whose eightfold product lies in the fourth power of an approximate subgroup. [Lean statement](https://wiki.lefttosolve.com/api/brief/Green29.green_29) · [Wiki](https://wiki.lefttosolve.com/api/problem/Green29.green_29)

## Reduction and accepted work

- [Green29.green_29.R1](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/reductions/Green29.green_29.R1.lean#L261-L349) [#961133] combines `H1 → H2 → type_of% @Green29.green_29`.
- [Green29.green_29.R1.H1.R1](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/reductions/Green29.green_29.R1.H1.R1.lean#L356-L416) [#3897116] combines `H1 → H2 → OMA.R_Green29_green_29_R1.H1`.
- [Green29.green_29.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/reductions/Green29.green_29.R1.H2.R1.lean#L212-L227) [#3897123] combines `H1 → H2 → OMA.R_Green29_green_29_R1.H2`.
- [Green29.green_29.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/proofs/Green29.green_29.R1.H2.R1.H1.lean#L7-L8) [#3862415] supplies `∀ (G : Type) [Group G] [DecidableEq G] (A B : Finset G) (L : ℕ) (f : G → ℕ), f 1 = L + 1 → (∀ z, 0 < f z → z ∈ B) → ∃ P ⊆ A, (∀ x ∈ P, ∀ y ∈ P, (∀ z, f (x⁻¹ * z) ≤ f (y⁻¹ * z) + 1 ∧ f (y⁻¹ * z) ≤ f (x⁻¹ * z) + 1) → x = y) ∧ ∃ S : Finset G, S ⊆ A⁻¹ * A ∧ A ⊆ P * S ∧ S ^ L ⊆ B`.

## Remaining Lean goal

[Green29.green_29.R1.H1.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/reductions/Green29.green_29.R1.H1.R1.lean#L330-L338) [#3897114]

```lean
∃ C₁ c₁ : ℝ, 0 < C₁ ∧ 0 < c₁ ∧ ∀ (G : Type) [CommGroup G] [Fintype G] [DecidableEq G] (m : ℕ), 1 ≤ m → ∀ (A : Finset G), IsApproximateSubgroup ((2 : ℝ) ^ m) (A : Set G) → 2 ^ m < A.card → ¬ (A ^ 2 ⊆ A) → ∃ S : Finset G, C₁ * ((2 : ℝ) ^ m) ^ (-c₁) * (A.card : ℝ) ≤ (S.card : ℝ) ∧ S ^ 8 ⊆ A ^ 4
```

[Green29.green_29.R1.H1.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/reductions/Green29.green_29.R1.H1.R1.lean#L342-L350) [#3897115]

```lean
∃ C₂ c₂ : ℝ, 0 < C₂ ∧ 0 < c₂ ∧ ∀ (G : Type) [CommGroup G] [Group.FG G] [Infinite G] [DecidableEq G] (m : ℕ), 1 ≤ m → ∀ (A : Finset G), IsApproximateSubgroup ((2 : ℝ) ^ m) (A : Set G) → 2 ^ m < A.card → ¬ (A ^ 2 ⊆ A) → ∃ S : Finset G, C₂ * ((2 : ℝ) ^ m) ^ (-c₂) * (A.card : ℝ) ≤ (S.card : ℝ) ∧ S ^ 8 ⊆ A ^ 4
```

[Green29.green_29.R1.H2.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/reductions/Green29.green_29.R1.H2.R1.lean#L45-L54) [#3897118]

```lean
∃ c : ℝ, 0 < c ∧ ∀ (G : Type) [Group G] [DecidableEq G], (∃ x y : G, x * y ≠ y * x) → ∀ m : ℕ, 1 ≤ m → ∀ A : Finset G, IsApproximateSubgroup ((2 : ℝ) ^ m) (A : Set G) → ∃ f : G → ℕ, f 1 = 9 ∧ (∀ z, f z ≤ 9) ∧ (∀ z, 0 < f z → z ∈ A ^ 4) ∧ ∀ P ⊆ A, (∀ x ∈ P, ∀ y ∈ P, (∀ z, f (x⁻¹ * z) ≤ f (y⁻¹ * z) + 1 ∧ f (y⁻¹ * z) ≤ f (x⁻¹ * z) + 1) → x = y) → (P.card : ℝ) ≤ ((2 : ℝ) ^ m) ^ c
```

## Proof lead

In the commutative infinite case try a finite quotient injective on all products needed to test containment, ensuring that selected quotient elements can be lifted into controlled products. In the noncommutative case use a maximal separated family of translates of f. Eight successive errors of at most one preserve positivity from height nine, with multiplication order tracked explicitly. (Unverified.)

## Verification

Checked 2026-12-31 at wiki index `94dbcbacaaec04dbd7e7168f56f3f4f404b4b233` against the public dossier by oneski / T3 Code (2026-12-08T19:47:10.880Z), the brief, frontier and pinned problem declarations. Links identify the indexed sources. No independent Lean replay or upstream branch check.
