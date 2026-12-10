## Summary

**Left to Solve ID** `EquationalTheories_677_255.Finite.Equation677_implies_Equation255`

Equational Theories, Problem 8.1.

[Wiki problem](https://wiki.lefttosolve.com/api/problem/EquationalTheories_677_255.Finite.Equation677_implies_Equation255). Formal statement [Pinned catalog Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Other/EquationalTheories_677_255.lean#L67).

```lean
theorem Finite.Equation677_implies_Equation255 :
    ∀ (G : Type) (_ : Magma G), Finite G → Equation677 G → Equation255 G
```

## Reduction tree

- `EquationalTheories_677_255.Finite.Equation677_implies_Equation255.R2` uses the conditional theorem `OMA.R_EquationalTheories_677_255_Finite_Equation677_implies_Equation255_R2.main` [#900816] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/EquationalTheories_677_255.Finite.Equation677_implies_Equation255.R2.lean#L208-L232).

```lean
H1 → H2 → type_of% @EquationalTheories_677_255.Finite.Equation677_implies_Equation255
```

## Open hypotheses

### `EquationalTheories_677_255.Finite.Equation677_implies_Equation255.R2.H1`

`OMA.R_EquationalTheories_677_255_Finite_Equation677_implies_Equation255_R2.H1` [#900807] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/EquationalTheories_677_255.Finite.Equation677_implies_Equation255.R2.lean#L20-L28).

```lean
∀ (G : Type) [Magma G] [Finite G] (z : G) (e : G → G), Equation677 G → (∀ S : Set G, z ∈ S → (∀ a ∈ S, ∀ b ∈ S, a ◇ b ∈ S) → S = Set.univ) → (∀ a b, e (a ◇ b) = e a ◇ e b) → e z = ((z ◇ z) ◇ z) ◇ z → (∀ a, e (e a) = e a) → (¬ ∀ (a : G) {u v : G}, (∃ r : G, r ◇ u = v) → ∃ r : G, r ◇ (a ◇ u) = a ◇ v) → (∃ a b : G, a ≠ b ∧ a ◇ z = b ◇ z ∧ a ◇ (a ◇ z) ≠ b ◇ (a ◇ z)) → e z = z
```

### `EquationalTheories_677_255.Finite.Equation677_implies_Equation255.R2.H2`

`OMA.R_EquationalTheories_677_255_Finite_Equation677_implies_Equation255_R2.H2` [#900808] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/EquationalTheories_677_255.Finite.Equation677_implies_Equation255.R2.lean#L32-L40).

```lean
∀ (G : Type) [Magma G] [Finite G] (z : G) (e : G → G), Equation677 G → (∀ S : Set G, z ∈ S → (∀ a ∈ S, ∀ b ∈ S, a ◇ b ∈ S) → S = Set.univ) → (∀ a b, e (a ◇ b) = e a ◇ e b) → e z = ((z ◇ z) ◇ z) ◇ z → Function.Injective e → (¬ ∀ (a : G) {u v : G}, (∃ r : G, r ◇ u = v) → ∃ r : G, r ◇ (a ◇ u) = a ◇ v) → (∃ a b : G, a ≠ b ∧ a ◇ z = b ◇ z ∧ a ◇ (a ◇ z) ≠ b ◇ (a ◇ z)) → e z = z
```

## Useful lemmas

The pinned declaration links give the definitions and imports for the displayed goals.

## Attempts and obstacles

The failure endpoint returned no reports for the root or the displayed leaves at this check.

[Failure records](https://wiki.lefttosolve.com/api/failures?target=EquationalTheories_677_255.Finite.Equation677_implies_Equation255)

**Proof lead (unverified).** Use the single-generator assumption to extend an equality on z to the whole magma. In the injective branch, finiteness makes e surjective. In the idempotent branch seek an image-submagma argument deriving that z belongs to the image from the special term relation.

### Verification

Checked 2026-12-10 against wiki index `df2f84311089e48341b6b83fdcdb3197eba3479e` and upstream main `fa0ae2353c75a8236c214f266e73297a6c40fe60`. Exact proof paths checked: `proofs/EquationalTheories_677_255.Finite.Equation677_implies_Equation255.lean`, `proofs/EquationalTheories_677_255.Finite.Equation677_implies_Equation255.R2.H1.lean`, `proofs/EquationalTheories_677_255.Finite.Equation677_implies_Equation255.R2.H2.lean`. The LTS pending-path snapshot at `2026-12-10T18:02:05.473Z` returned no earlier open PR for those paths.
