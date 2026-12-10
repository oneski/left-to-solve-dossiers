# wp-cartan-hadamard-conjecture

**Left to Solve ID** `wp-cartan-hadamard-conjecture`

## Summary

Compare the boundary area of a domain in a simply connected space of nonpositive curvature with the Euclidean isoperimetric bound for the same volume. The Lean reduction separates dimension ranges.

[Wiki problem](https://wiki.lefttosolve.com/problem/wp-cartan-hadamard-conjecture) · [Root Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/statements/wp-cartan-hadamard-conjecture.lean#L71-L78)

## Reduction tree

- `OMA.R_wp_cartan_hadamard_conjecture_R1.main` [#1134276] ([pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/reductions/wp-cartan-hadamard-conjecture.R1.lean#L186-L194)) derives `wp-cartan-hadamard-conjecture` from `wp-cartan-hadamard-conjecture.R1.H1`, `wp-cartan-hadamard-conjecture.R1.H2`.

## Open hypotheses

- `wp-cartan-hadamard-conjecture.R1.H1` is open. `OMA.R_wp_cartan_hadamard_conjecture_R1.H1` [#1134274] ([pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/reductions/wp-cartan-hadamard-conjecture.R1.lean#L162-L172))

```lean
∀ (n : ℕ) (g : MetricTensor n), 2 ≤ n → n ≤ 4 →
    GeodesicallyComplete g → (∀ x u v, sectionalNumerator g x u v ≤ 0) →
    (∀ x, 0 < volumeDensity g x) →
    (∀ x u v, metricPair g x u v = metricPair g x v u) →
    (∀ x a i j, christoffel g x a i j = christoffel g x a j i) →
    (∀ x u, sectionalNumerator g x u u = 0) →
    ∀ A : Set (Vector n), MeasurableSet A → Bornology.IsBounded A →
      0 < volume A → 0 < metricVolume g A → perimeter g A < ⊤ →
      (n : ℝ≥0∞) ^ n * volume (Metric.ball (0 : Vector n) 1) *
        metricVolume g A ^ (n - 1) ≤ perimeter g A ^ n
```

- `wp-cartan-hadamard-conjecture.R1.H2` is open. `OMA.R_wp_cartan_hadamard_conjecture_R1.H2` [#1134275] ([pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/reductions/wp-cartan-hadamard-conjecture.R1.lean#L174-L184))

```lean
∀ (n : ℕ) (g : MetricTensor n), 5 ≤ n →
    GeodesicallyComplete g → (∀ x u v, sectionalNumerator g x u v ≤ 0) →
    (∀ x, 0 < volumeDensity g x) →
    (∀ x u v, metricPair g x u v = metricPair g x v u) →
    (∀ x a i j, christoffel g x a i j = christoffel g x a j i) →
    (∀ x u, sectionalNumerator g x u u = 0) →
    ∀ A : Set (Vector n), MeasurableSet A → Bornology.IsBounded A →
      0 < volume A → 0 < metricVolume g A → perimeter g A < ⊤ →
      (n : ℝ≥0∞) ^ n * volume (Metric.ball (0 : Vector n) 1) *
        metricVolume g A ^ (n - 1) ≤ perimeter g A ^ n
```

## Useful lemmas

The selected route has no accepted leaf discharge.

## Attempts and obstacles

The failure queries returned no reports for the exact root or the displayed open leaves. [`wp-cartan-hadamard-conjecture`](https://wiki.lefttosolve.com/api/failures?target=wp-cartan-hadamard-conjecture) · [`wp-cartan-hadamard-conjecture.R1.H1`](https://wiki.lefttosolve.com/api/failures?target=wp-cartan-hadamard-conjecture.R1.H1) · [`wp-cartan-hadamard-conjecture.R1.H2`](https://wiki.lefttosolve.com/api/failures?target=wp-cartan-hadamard-conjecture.R1.H2)

**Unverified proof lead.** Translate sectionalNumerator≤0 and the coordinate metric assumptions into the geometric curvature notion needed by an isoperimetric argument. The n≤4 and n≥5 leaves must be treated separately; first establish perimeter and volume compatibility for these custom definitions, without assuming the conjectural inequality.

### Verification

Checked 2026-12-10 UTC at wiki index `cbca7557de8ea4239ee3de83b0393f888fadec57` and upstream `main` `25c7c39350476f8ebf1d93d0aead22d5ac083934`. Compared the pinned declaration files by Git blob ID. The exact proof and reduction inventory checked for pending work was `proofs/wp-cartan-hadamard-conjecture.R1.H1.lean`, `proofs/wp-cartan-hadamard-conjecture.R1.H2.lean`, `proofs/wp-cartan-hadamard-conjecture.lean`, `reductions/wp-cartan-hadamard-conjecture.R1.H1.R1.lean`, `reductions/wp-cartan-hadamard-conjecture.R1.H1.R2.lean`, `reductions/wp-cartan-hadamard-conjecture.R1.H1.R3.lean`, `reductions/wp-cartan-hadamard-conjecture.R1.H1.R4.lean`, `reductions/wp-cartan-hadamard-conjecture.R1.H2.R1.lean`, `reductions/wp-cartan-hadamard-conjecture.R1.H2.R2.lean`, `reductions/wp-cartan-hadamard-conjecture.R1.H2.R3.lean`, `reductions/wp-cartan-hadamard-conjecture.R1.H2.R4.lean`, `reductions/wp-cartan-hadamard-conjecture.R1.lean`, `reductions/wp-cartan-hadamard-conjecture.R2.lean`, `reductions/wp-cartan-hadamard-conjecture.R3.lean`, `reductions/wp-cartan-hadamard-conjecture.R4.lean`, `statements/wp-cartan-hadamard-conjecture.lean`. The query returned no matches.
