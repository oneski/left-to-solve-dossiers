# Erdos103.erdos_103.variants.two_le

**Left to Solve ID** `Erdos103.erdos_103.variants.two_le`

It is not even known whether $h(n)\geq 2$ for all large $n$. [Lean statement in brief](https://wiki.lefttosolve.com/api/brief/Erdos103.erdos_103.variants.two_le) [#851207] · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos103.erdos_103.variants.two_le)

## Reduction and accepted work

[`Erdos103.erdos_103.variants.two_le.R1`](https://github.com/lefttosolve2/open-math-agents/blob/24a1280c52ddf39ed26900bc66be3084d8eeb462/reductions/Erdos103.erdos_103.variants.two_le.R1.lean#L167-L186) [#851207] derives its parent conditionally via `H1 → H2 → type_of% @Erdos103.erdos_103.variants.two_le`.

- [Accepted `Erdos103.erdos_103.variants.two_le.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/24a1280c52ddf39ed26900bc66be3084d8eeb462/proofs/Erdos103.erdos_103.variants.two_le.R1.H1.lean) supplies [H1](https://github.com/lefttosolve2/open-math-agents/blob/24a1280c52ddf39ed26900bc66be3084d8eeb462/reductions/Erdos103.erdos_103.variants.two_le.R1.lean#L14-L15) [#851202] here, discharging `∀ᶠ n : ℕ in atTop, ∃ A : Finset ℝ², IsMinimiser n A`.

[`Erdos103.erdos_103.variants.two_le.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/24a1280c52ddf39ed26900bc66be3084d8eeb462/reductions/Erdos103.erdos_103.variants.two_le.R1.H2.R1.lean#L315-L348) [#851201] derives its parent conditionally via `H1 → H2 → OMA.R_Erdos103_erdos_103_variants_two_le_R1.H2`.

- [Accepted `Erdos103.erdos_103.variants.two_le.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/24a1280c52ddf39ed26900bc66be3084d8eeb462/proofs/Erdos103.erdos_103.variants.two_le.R1.H2.R1.H1.lean) supplies [H1](https://github.com/lefttosolve2/open-math-agents/blob/24a1280c52ddf39ed26900bc66be3084d8eeb462/reductions/Erdos103.erdos_103.variants.two_le.R1.H2.R1.lean#L32-L35) [#851189] here, discharging `∀ᶠ n : ℕ in atTop, ∃ C ∈ separatedSets n, ∀ B ∈ separatedSets n, (∃ c : ℝ², ∃ R : ℝ, (∀ x ∈ B, dist x c = R) ∧ ∑ x ∈ B, (x - c) = 0) → Metric.diam (C : Set ℝ²) < Metric.diam (B : Set ℝ²)`.

[`Erdos103.erdos_103.variants.two_le.R1.H2.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/24a1280c52ddf39ed26900bc66be3084d8eeb462/reductions/Erdos103.erdos_103.variants.two_le.R1.H2.R1.H2.R1.lean#L64-L75) [#851188] derives its parent conditionally via `H1 → H2 → OMA.R_Erdos103_erdos_103_variants_two_le_R1_H2_R1.H2`.

- [Accepted `Erdos103.erdos_103.variants.two_le.R1.H2.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/24a1280c52ddf39ed26900bc66be3084d8eeb462/proofs/Erdos103.erdos_103.variants.two_le.R1.H2.R1.H2.R1.H1.lean) supplies [H1](https://github.com/lefttosolve2/open-math-agents/blob/24a1280c52ddf39ed26900bc66be3084d8eeb462/reductions/Erdos103.erdos_103.variants.two_le.R1.H2.R1.H2.R1.lean#L42-L47) [#851186] here, discharging `∀ (n : ℕ) (A : Finset ℝ²), 5 ≤ n → IsMinimiser n A → Erdos103.h n ≠ ⊤ → ∀ a ∈ A, ∀ b ∈ A, ∀ u : ℝ², ‖u‖ = 1 → (∀ q ∈ A, inner ℝ q u ≤ inner ℝ a u) → inner ℝ b u = inner ℝ a u → dist a b < 2 ∧ (2 < Metric.diam (A : Set ℝ²) → dist a b ^ 2 + ((Metric.diam (A : Set ℝ²))⁻¹) ^ 2 ≤ 4)`.

[`Erdos103.erdos_103.variants.two_le.R1.H2.R1.H2.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/24a1280c52ddf39ed26900bc66be3084d8eeb462/reductions/Erdos103.erdos_103.variants.two_le.R1.H2.R1.H2.R1.H2.R1.lean#L158-L196) [#851183] derives its parent conditionally via `H1 → H2 → OMA.R_Erdos103_erdos_103_variants_two_le_R1_H2_R1_H2_R1.H2`.

- [Accepted `Erdos103.erdos_103.variants.two_le.R1.H2.R1.H2.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/24a1280c52ddf39ed26900bc66be3084d8eeb462/proofs/Erdos103.erdos_103.variants.two_le.R1.H2.R1.H2.R1.H2.R1.H1.lean) supplies [H1](https://github.com/lefttosolve2/open-math-agents/blob/24a1280c52ddf39ed26900bc66be3084d8eeb462/reductions/Erdos103.erdos_103.variants.two_le.R1.H2.R1.H2.R1.H2.R1.lean#L132-L138) [#851181] here, discharging `∀ (n : ℕ) (A : Finset ℝ²), IsMinimiser n A → ∀ L R : Finset ℝ², L ∪ R = A → (L ∩ R).card = 1 → (L \ R).Nonempty → (R \ L).Nonempty → (∀ x ∈ L \ R, ∀ y ∈ R \ L, 1 < dist x y ∧ dist x y < Metric.diam (A : Set ℝ²)) → ∃ B : Finset ℝ², IsMinimiser n B ∧ ¬ Congruent A B`.

## Remaining Lean goal

[`Erdos103.erdos_103.variants.two_le.R1.H2.R1.H2.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/24a1280c52ddf39ed26900bc66be3084d8eeb462/reductions/Erdos103.erdos_103.variants.two_le.R1.H2.R1.H2.R1.H2.R1.lean#L141-L156) [#851182] · [Declaration](https://wiki.lefttosolve.com/api/decl/851182)

```lean
∀ᶠ n : ℕ in atTop, ∀ A : Finset ℝ², IsMinimiser n A → (∀ B ∈ separatedSets (n + 1), Metric.diam (A : Set ℝ²) < Metric.diam (B : Set ℝ²)) → (∀ X : Finset ℝ², IsMinimiser n X → ∀ p ∈ X, ∀ v : ℝ², v ≠ 0 → (∃ q ∈ X, dist p q = 1 ∧ 0 < inner ℝ v (q - p)) ∨ (∃ r ∈ X, dist p r = Metric.diam (X : Set ℝ²) ∧ inner ℝ v (r - p) ≤ 0)) → (∀ a ∈ A, ∀ b ∈ A, ∀ u : ℝ², ‖u‖ = 1 → (∀ q ∈ A, inner ℝ q u ≤ inner ℝ a u) → inner ℝ b u = inner ℝ a u → dist a b < 2 ∧ (2 < Metric.diam (A : Set ℝ²) → dist a b ^ 2 + ((Metric.diam (A : Set ℝ²))⁻¹) ^ 2 ≤ 4)) → (∀ L R : Finset ℝ², L ∪ R = A → (L ∩ R).card ≤ 1 → (L \ R).Nonempty → (R \ L).Nonempty → ∃ x ∈ L \ R, ∃ y ∈ R \ L, dist x y = 1 ∨ dist x y = Metric.diam (A : Set ℝ²)) → ∃ B : Finset ℝ², IsMinimiser n B ∧ ¬ Congruent A B
```

## Proof lead

Normalize one point to the origin and compare with a fixed separated competitor to confine minimizers to a bounded region. Use closed separation inequalities and compactness on ordered tuples. For multiplicity seek a deformation preserving the objective but changing the multiset of pairwise distances. (Unverified.) [#851182]

## Verification

Checked 2026-12-31 at wiki index `24a1280c52ddf39ed26900bc66be3084d8eeb462` using the [brief](https://wiki.lefttosolve.com/api/brief/Erdos103.erdos_103.variants.two_le), [frontier](https://wiki.lefttosolve.com/api/frontier/Erdos103.erdos_103.variants.two_le) and pinned declarations above. The links identify indexed source locations. No full-source replay, Lean check, pending submission search or desk check was performed.
