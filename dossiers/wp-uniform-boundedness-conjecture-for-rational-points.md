## Summary

**wp-uniform-boundedness-conjecture-for-rational-points**

**Left to Solve ID** `wp-uniform-boundedness-conjecture-for-rational-points`

The indexed record has no separate prose; the formal root is the Lean statement below.

Root statement:

```lean
∀ (K : Type u) [Field K] [NumberField K] (g : ℕ), 2 ≤ g → ∃ bound : ℕ, ∀ (C : Scheme.{u}) (f : C ⟶ Spec (CommRingCat.of K)), Smooth f → IsProper f → GeometricallyIntegral f → topologicalKrullDim C = 1 → genus f = g → Finite (RationalPoints f) ∧ Nat.card (RationalPoints f) ≤ bound
```

The indexed root declaration is open. [#1299191]
[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/statements/wp-uniform-boundedness-conjecture-for-rational-points.lean#L51-L58) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-uniform-boundedness-conjecture-for-rational-points)

## Reduction tree

The frontier response lists no intermediate `via` nodes. The open leaves below are the recorded route.

## Open hypotheses

Open leaves on the cheapest frontier path (1). `ready` is the wiki reuse flag, not a checked proof.

- `wp-uniform-boundedness-conjecture-for-rational-points` · `OMA.S_wp_uniform_boundedness_conjecture_for_rational_points.main` · [#1299191] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/statements/wp-uniform-boundedness-conjecture-for-rational-points.lean#L51-L58)
  File `statements/wp-uniform-boundedness-conjecture-for-rational-points.lean`.

```lean
∀ (K : Type u) [Field K] [NumberField K] (g : ℕ), 2 ≤ g → ∃ bound : ℕ, ∀ (C : Scheme.{u}) (f : C ⟶ Spec (CommRingCat.of K)), Smooth f → IsProper f → GeometricallyIntegral f → topologicalKrullDim C = 1 → genus f = g → Finite (RationalPoints f) ∧ Nat.card (RationalPoints f) ≤ bound
```

## Useful lemmas

The fetched declaration pages contain no proved lemma outside the statement file.

## Attempts and obstacles

The failure index for target `wp-uniform-boundedness-conjecture-for-rational-points` returned no reports.
`wp-uniform-boundedness-conjecture-for-rational-points` has ready=false. No reuse proof was compared.

Next step, conditional on the indexed frontier and not Lean-checked here: prove the open leaves exactly as stated. The reduction theorems on the route then discharge their targets from those hypotheses. The root statement stays open until every leaf on a closing route is proved.

### Original verification

Verified 2026-12-09. Wiki index commit `2833412018b05ee918168e6fb62de938663c18a3`; upstream commit from `/api/info` is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Root proof path `proofs/wp-uniform-boundedness-conjecture-for-rational-points.lean` is not in the indexed file list. Leaf proof paths checked: proofs/wp-uniform-boundedness-conjecture-for-rational-points.lean; present: none. The dossier endpoint returned no public dossier. Pending submissions and desk availability were not checked.

### Prep check

Wiki index for declaration citations `1a6c937364b71edcd74d25f35431fd7518557c19`. Checked exact root and open-leaf proof paths on upstream main `b728401bd0a25637b9b33da3755f01bfb9246bbc`.
