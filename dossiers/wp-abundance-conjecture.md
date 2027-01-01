# wp-abundance-conjecture

**Left to Solve ID** `wp-abundance-conjecture`

Prove semiampleness for the specified nef canonical multiples on normal projective varieties, separating dimensions at most three from higher dimensions. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/740e0fefb593226ef0d8f83b4e152b128aeb33e4/statements/wp-abundance-conjecture.lean#L127-L137) [#1219724] · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-abundance-conjecture)

## Reduction and accepted work

[wp-abundance-conjecture.R2](https://github.com/lefttosolve2/open-math-agents/blob/740e0fefb593226ef0d8f83b4e152b128aeb33e4/reductions/wp-abundance-conjecture.R2.lean#L134-L156) [#3060778] derives `wp-abundance-conjecture` conditionally via `H1 → H2 → type_of% @OMA.S_wp_abundance_conjecture.main`.

The [accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/740e0fefb593226ef0d8f83b4e152b128aeb33e4/proofs/wp-abundance-conjecture.R2.H1.lean) supplies [wp-abundance-conjecture.R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/740e0fefb593226ef0d8f83b4e152b128aeb33e4/reductions/wp-abundance-conjecture.R2.lean#L107-L115) [#3060776], discharging `∀ (X : Scheme.{0}) [IsIntegral X] [IsLocallyNoetherian X], (∀ x : X, IsIntegrallyClosed (X.presheaf.stalk x)) → ∀ (U : X.Opens) [Nonempty U] (r : … nctionField U a = r ∧ ∀ x : X, ∀ hx : x ∈ U, (∀ y ∈ U, coheight y = 1 → y ⤳ x → Scheme.ord r y = 0) → IsUnit (X.presheaf.germ U x hx a)`.

## Remaining Lean goal

[wp-abundance-conjecture.R2.H2](https://github.com/lefttosolve2/open-math-agents/blob/740e0fefb593226ef0d8f83b4e152b128aeb33e4/reductions/wp-abundance-conjecture.R2.lean#L119-L132) [#3060777]

```lean
∀ (K : Type) [Field K] [IsAlgClosed K] [CharZero K] (X : Scheme) [IsIntegral X] [IsLocallyNoetherian X] (f : X ⟶ FieldSpec K), IsProjectiveOver f → (∀ x : X, IsIntegrallyClosed (X.presheaf.stalk x)) → ∀ (d : ℕ), topologicalKrullDim X = (d : WithBot ℕ∞) → ∀ v : Fin d → X.functionField, rationalForm f v ≠ 0 → ∀ (m : ℕ), 0 < m → ∀ L : CartierData X, IsCanonicalMultiple f (rationalForm f v) m L → IsKlt f v m L → IsNef f L → ∀ x : X, IsClosed ({x} : Set X) → ∃ (n : ℕ) (s : X.functionField), 0 < n ∧ s ≠ 0 ∧ ∀ y : X, coheight y = 1 → ∀ i, y ∈ L.U i → let k := Scheme.ord s y + (n : ℤ) * Scheme.ord (L.equation i).val y 0 ≤ k ∧ (y ⤳ x → k = 0)
```

## Proof lead

Express the desired local vanishing order as the valuation of the equation in a codimension-one local ring. Check that the chosen section is a unit at points specializing to x, which forces the zero multiplicity condition there.

## Verification

2026-12-31 · Wiki index `740e0fefb593226ef0d8f83b4e152b128aeb33e4`. Compared the public dossier and local record with the brief, frontier and indexed declarations. Links use the indexed sources. The proposed argument has not been checked in Lean.
