# wp-opaque-forest-problem-on-finding-opaque-sets-for-various-planar-shapes

**Left to Solve ID** `wp-opaque-forest-problem-on-finding-opaque-sets-for-various-planar-shapes`

The problem concerns . The selected reduction isolates the precise obligations recorded below.

The root statement is:

```lean
∀ curves : ℕ → Arc, (∀ i, Continuous (curves i)) → totalLength curves < ⊤ → Opaque (⋃ i, Set.range (curves i)) → ENNReal.ofReal (Real.sqrt 2 + Real.sqrt 6 / 2) ≤ totalLength curves
``` [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/statements/wp-opaque-forest-problem-on-finding-opaque-sets-for-various-planar-shapes.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-opaque-forest-problem-on-finding-opaque-sets-for-various-planar-shapes)

## Reduction and accepted work

The linked reduction route derives the root only after all listed open inputs are supplied. It is not an unconditional proof of the problem. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/wp-opaque-forest-problem-on-finding-opaque-sets-for-various-planar-shapes.R1.lean)

The selected route lists its open inputs below.

## Remaining Lean goal

- `wp-opaque-forest-problem-on-finding-opaque-sets-for-various-planar-shapes.R1.H1` · [Lean declaration 1023055](https://wiki.lefttosolve.com/api/decl/1023055).

```lean
∀ curves : ℕ → Arc, (∀ i, Continuous (curves i)) → totalLength curves < ⊤ → (∀ i, BoundedVariationOn (curves i) Set.univ) → Opaque (⋃ i, Set.range (curves i)) → ENNReal.ofReal (Real.sqrt 2) ≤ totalLength curves → IsConnected (⋃ i, Set.range (curves i)) → ENNReal.ofReal (Real.sqrt 2 + Real.sqrt 6 / 2) ≤ totalLength curves
```
- `wp-opaque-forest-problem-on-finding-opaque-sets-for-various-planar-shapes.R1.H2` · [Lean declaration 1023056](https://wiki.lefttosolve.com/api/decl/1023056).

```lean
∀ curves : ℕ → Arc, (∀ i, Continuous (curves i)) → totalLength curves < ⊤ → (∀ i, BoundedVariationOn (curves i) Set.univ) → Opaque (⋃ i, Set.range (curves i)) → ENNReal.ofReal (Real.sqrt 2) ≤ totalLength curves → ¬ IsConnected (⋃ i, Set.range (curves i)) → ENNReal.ofReal (Real.sqrt 2 + Real.sqrt 6 / 2) ≤ totalLength curves
```

## Proof lead

Project the opaque set onto each direction and derive length inequalities by integrating projection variation. H1 must exploit connectedness to improve the sqrt(2) bound; H2 needs an additional component-separation argument, since projection coverage alone does not yield the stronger constant. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/wp-opaque-forest-problem-on-finding-opaque-sets-for-various-planar-shapes.lean`, `proofs/wp-opaque-forest-problem-on-finding-opaque-sets-for-various-planar-shapes.R1.H1.lean`, `proofs/wp-opaque-forest-problem-on-finding-opaque-sets-for-various-planar-shapes.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/wp-opaque-forest-problem-on-finding-opaque-sets-for-various-planar-shapes)
