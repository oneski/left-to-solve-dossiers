## Summary

**Left to Solve ID** `opg-pebbling-a-cartesian-product`. Graham’s conjecture bounds the pebbling number of a Cartesian product by the product of the pebbling numbers of the factors. [#1304828]

```lean
∀ (V W : Type) [Fintype V] [DecidableEq V] [Fintype W] [DecidableEq W] (G₁ : SimpleGraph V) (G₂ : SimpleGraph W), G₁.Connected → G₂.Connected → pebblingNumber (G₁ □ G₂) ≤ pebblingNumber G₁ * pebblingNumber G₂
```

## Reduction tree

- `opg-pebbling-a-cartesian-product.R1` derives the root from `H1` [#1132222] and `H2` [#1132223]. [#1132224]

## Open hypotheses

- `opg-pebbling-a-cartesian-product.R1.H1` [#1132222]

```lean
∀ (V W : Type) [Fintype V] [DecidableEq V] [Fintype W] [DecidableEq W] (G₁ : SimpleGraph V) (G₂ : SimpleGraph W), G₁.Connected → G₂.Connected → 2 ≤ Fintype.card V → 2 ≤ Fintype.card W → (G₁ = ⊤ ∨ G₂ = ⊤) → pebblingNumber (G₁ □ G₂) ≤ pebblingNumber G₁ * pebblingNumber G₂
```

- `opg-pebbling-a-cartesian-product.R1.H2` [#1132223]

```lean
∀ (V W : Type) [Fintype V] [DecidableEq V] [Fintype W] [DecidableEq W] (G₁ : SimpleGraph V) (G₂ : SimpleGraph W), G₁.Connected → G₂.Connected → 2 ≤ Fintype.card V → 2 ≤ Fintype.card W → G₁ ≠ ⊤ → G₂ ≠ ⊤ → pebblingNumber (G₁ □ G₂) ≤ pebblingNumber G₁ * pebblingNumber G₂
```

## Useful lemmas

First handle a complete factor by proving a transfer lemma between fibers for an arbitrary pebble distribution and target. The general leaf lacks a complete factor, so it needs a stronger coordination lemma that controls transfers in both dimensions without losing the product bound. This is a proposed proof route. [#1132222] [#1132223]

## Attempts and obstacles

- Report `711043802d75390409b6d3a6` on `opg-pebbling-a-cartesian-product`: The early triage deferred to a reduction and did not produce a product-bound argument.
- Report `59e80cceae5f3d336da1ea9e` on `opg-pebbling-a-cartesian-product`: The report identifies a bound larger by a factor of two and leaves the sharp product constant open.
- Report `f201b6e6292e9fcaf9080beb` on `opg-pebbling-a-cartesian-product`: The root attempt deferred to the then-pending reduction. The current proof route needs transfers at the sharp pebble count.
- Report `6e124b7cd24c1e1357efe38e` on `opg-pebbling-a-cartesian-product`: The repeated triage again recorded dependency on the reduction without a new product argument.
- Report `a733d8ae49b778dcac60d8ea` on `opg-pebbling-a-cartesian-product`: The review noted the factor-two bound and no derivation of the sharp product estimate. [#1132222] [#1132223]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/opg-pebbling-a-cartesian-product.lean`, `proofs/opg-pebbling-a-cartesian-product.R1.H1.lean`, `proofs/opg-pebbling-a-cartesian-product.R1.H2.lean`. No independent Lean build was run.
