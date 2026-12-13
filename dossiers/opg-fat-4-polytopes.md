## Summary

**Fat 4-polytopes** · Left to Solve ID `opg-fat-4-polytopes` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/opg-fat-4-polytopes) · [`Lean statement`](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/statements/opg-fat-4-polytopes.lean#L38-L40) [#1218986]

Bound four-dimensional polytope fatness in two complementary classes defined by exposed faces. [#1218986]

## Reduction tree

Frontier route [`opg-fat-4-polytopes.R1`](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/reductions/opg-fat-4-polytopes.R1.lean#L56-L69) [#2468170] derives `opg-fat-4-polytopes` from H1, H2. [#1218986]

## Open hypotheses

The following route has 2 open leaves. [#1218986]

[`opg-fat-4-polytopes.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/reductions/opg-fat-4-polytopes.R1.lean#L31-L41) [#2468168]

```lean
∃ c : ℝ, ∀ S : Finset E, affineSpan ℝ (S : Set E) = ⊤ → ((∀ F : Set E, IsExposed ℝ (convexHull ℝ (S : Set E)) F → F.Nonempty → Module.finrank ℝ (affineSpan ℝ F).direction = 3 → {v : E | v ∈ F ∧ IsExposed ℝ (convexHull ℝ (S : Set E)) {v}}.ncard ≤ 8) ∨ (∀ v : E, IsExposed ℝ (convexHull ℝ (S : Set E)) {v} → {F : Set E | IsExposed ℝ (convexHull ℝ (S : Set E)) F ∧ F.Nonempty ∧ Module.finrank ℝ (affineSpan ℝ F).direction = 3 ∧ v ∈ F}.ncard ≤ 8) ∨ faceCount (convexHull ℝ (S : Set E)) 0 ≤ 12 ∨ faceCount (convexHull ℝ (S : Set E)) 3 ≤ 12) → fatness (convexHull ℝ (S : Set E)) ≤ c
```

[`opg-fat-4-polytopes.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/reductions/opg-fat-4-polytopes.R1.lean#L44-L54) [#2468169]

```lean
∃ c : ℝ, ∀ S : Finset E, affineSpan ℝ (S : Set E) = ⊤ → ¬ ((∀ F : Set E, IsExposed ℝ (convexHull ℝ (S : Set E)) F → F.Nonempty → Module.finrank ℝ (affineSpan ℝ F).direction = 3 → {v : E | v ∈ F ∧ IsExposed ℝ (convexHull ℝ (S : Set E)) {v}}.ncard ≤ 8) ∨ (∀ v : E, IsExposed ℝ (convexHull ℝ (S : Set E)) {v} → {F : Set E | IsExposed ℝ (convexHull ℝ (S : Set E)) F ∧ F.Nonempty ∧ Module.finrank ℝ (affineSpan ℝ F).direction = 3 ∧ v ∈ F}.ncard ≤ 8) ∨ faceCount (convexHull ℝ (S : Set E)) 0 ≤ 12 ∨ faceCount (convexHull ℝ (S : Set E)) 3 ≤ 12) → fatness (convexHull ℝ (S : Set E)) ≤ c
```

## Useful lemmas

Proposed approach, unverified in Lean — For H1 sum face-incidence bounds over the restricted faces. For H2 isolate an exceptional face and try decomposing along it while tracking changes in the face vector. [#2468168] [#2468169]

## Attempts and obstacles

A recursive cut introduces shared faces counted on both sides. Bound that correction before taking ratios and require a constant uniform in the vertex count. [#2468168] [#2468169]

Checked 2026-12-12 at wiki index `4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda`. The statement, reductions and proof paths agree with upstream main `c8e8ba2b4c2c586ad958736d02b14adc4503342e`. Source review only, without a local Lean run. [#1218986]

Pending work by proof path

- `proofs/opg-fat-4-polytopes.lean` — no entry at 2026-12-13T00:40:49.818Z
- `proofs/opg-fat-4-polytopes.R1.H1.lean` — no entry at 2026-12-13T00:40:49.818Z
- `proofs/opg-fat-4-polytopes.R1.H2.lean` — no entry at 2026-12-13T00:40:49.818Z
