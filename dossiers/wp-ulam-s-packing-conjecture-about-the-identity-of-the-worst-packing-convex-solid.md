## Summary

**Left to Solve ID** `wp-ulam-s-packing-conjecture-about-the-identity-of-the-worst-packing-convex-solid`. The conjecture compares the packing density of each three-dimensional convex body with the density of a ball. [#1306758]

```lean
∀ K : Set E, IsCompact K → Convex ℝ K → (interior K).Nonempty → packingDensity (Metric.closedBall (0 : E) 1) ≤ packingDensity K
```

## Reduction tree

- `wp-ulam-s-packing-conjecture-about-the-identity-of-the-worst-packing-convex-solid.R1` derives the root from `H1` [#1135892] and `H2` [#1135893]. [#1135894]

## Open hypotheses

- `wp-ulam-s-packing-conjecture-about-the-identity-of-the-worst-packing-convex-solid.R1.H1` [#1135892]

```lean
∀ K : Set E, IsCompact K → Convex ℝ K → (0 : E) ∈ interior K → (∃ c : E, ∀ x ∈ K, (2 : ℝ) • c - x ∈ K) → packingDensity (Metric.closedBall (0 : E) 1) ≤ packingDensity K
```

- `wp-ulam-s-packing-conjecture-about-the-identity-of-the-worst-packing-convex-solid.R1.H2` [#1135893]

```lean
∀ K : Set E, IsCompact K → Convex ℝ K → (0 : E) ∈ interior K → ¬ (∃ c : E, ∀ x ∈ K, (2 : ℝ) • c - x ∈ K) → packingDensity (Metric.closedBall (0 : E) 1) ≤ packingDensity K
```

## Useful lemmas

For centrally symmetric bodies, seek a packing construction after normalizing an inscribed ellipsoid and track the density loss from normalization and containment. The nonsymmetric case requires its own center or translation construction. Any method must compare the precise limsup densities in the indexed definition. This is a proposed proof route. [#1135892] [#1135893]

## Attempts and obstacles

- Report `bf08f47e53f9154f06a18852` on `wp-ulam-s-packing-conjecture-about-the-identity-of-the-worst-packing-convex-solid`: The earlier triage checked congruent copies and disjoint interiors against the intended packing statement. It stopped at producing a comparison with the ball-density benchmark for every convex body. [#1135892] [#1135893]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/wp-ulam-s-packing-conjecture-about-the-identity-of-the-worst-packing-convex-solid.lean`, `proofs/wp-ulam-s-packing-conjecture-about-the-identity-of-the-worst-packing-convex-solid.R1.H1.lean`, `proofs/wp-ulam-s-packing-conjecture-about-the-identity-of-the-worst-packing-convex-solid.R1.H2.lean`. No independent Lean build was run.
