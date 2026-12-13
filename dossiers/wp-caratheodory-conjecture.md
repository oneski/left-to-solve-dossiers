## Summary

**Carathéodory conjecture** · Left to Solve ID `wp-caratheodory-conjecture` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-caratheodory-conjecture) · [`Lean statement`](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/statements/wp-caratheodory-conjecture.lean#L46-L52) [#1219966]

Find two distinct umbilics on the boundary, separating centrally symmetric bodies from the other cases. [#1219966]

## Reduction tree

Frontier route [`wp-caratheodory-conjecture.R1`](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/reductions/wp-caratheodory-conjecture.R1.lean#L344-L387) [#2390485] derives `wp-caratheodory-conjecture` from H1, H2. [#1219966]

## Open hypotheses

The following route has 2 open leaves. [#1219966]

[`wp-caratheodory-conjecture.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/reductions/wp-caratheodory-conjecture.R1.lean#L326-L332) [#2390483]

```lean
∀ K : Set (EuclideanSpace ℝ (Fin 3)), IsCompact K → Convex ℝ K → (0 : EuclideanSpace ℝ (Fin 3)) ∈ interior K → (∀ x ∈ K, -x ∈ K) → (∀ p ∈ frontier K, ∃ Φ h, GraphChart (frontier K) p Φ h) → ∃ p ∈ frontier K, ∃ q ∈ frontier K, p ≠ q ∧ IsUmbilic (frontier K) p ∧ IsUmbilic (frontier K) q
```

[`wp-caratheodory-conjecture.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/reductions/wp-caratheodory-conjecture.R1.lean#L336-L342) [#2390484]

```lean
∀ K : Set (EuclideanSpace ℝ (Fin 3)), IsCompact K → Convex ℝ K → (0 : EuclideanSpace ℝ (Fin 3)) ∈ interior K → (∃ x ∈ K, -x ∉ K) → (∀ p ∈ frontier K, ∃ Φ h, GraphChart (frontier K) p Φ h) → ∃ p ∈ frontier K, ∃ q ∈ frontier K, p ≠ q ∧ IsUmbilic (frontier K) p ∧ IsUmbilic (frontier K) q
```

## Useful lemmas

Proposed approach, unverified in Lean — For H1 transport a first umbilic through central reflection and use interiority of zero for distinctness. For H2 seek an index bound for the principal direction field near a hypothetical unique umbilic. [#2390483] [#2390484]

## Attempts and obstacles

The index argument requires control at singularities under the exact boundary regularity. Reflection is unavailable in the second branch. [#2390483] [#2390484]

Checked 2026-12-12 at wiki index `4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda`. The statement, reductions and proof paths agree with upstream main `c8e8ba2b4c2c586ad958736d02b14adc4503342e`. Source review only, without a local Lean run. [#1219966]

Pending work by proof path

- `proofs/wp-caratheodory-conjecture.lean` — no entry at 2026-12-13T00:40:49.818Z
- `proofs/wp-caratheodory-conjecture.R1.H1.lean` — no entry at 2026-12-13T00:40:49.818Z
- `proofs/wp-caratheodory-conjecture.R1.H2.lean` — no entry at 2026-12-13T00:40:49.818Z
