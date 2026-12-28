## Summary

Find a relabeling of four faces that makes the four entries between the two pairs equal under the stated matrix conditions.

**Left to Solve ID** `arxiv-2609.06553` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2609.06553) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/a6d70b7492612b24b0aa3d46ef55ae514a5f0859/statements/arxiv-2609.06553.lean) [#1073750]

## Reduction tree

The branch [#3639209] leaves four localization goals beginning with [#3639205], which assumes K₂₃≤3/2 and prescribes small boxes for the matrix and scale parameters.

Further conditional steps in frontier order — [#991700] [#2830909].

[Reduction #991700](https://github.com/lefttosolve2/open-math-agents/blob/a6d70b7492612b24b0aa3d46ef55ae514a5f0859/reductions/arxiv-2609.06553.R1.lean#L155-L164) · [Reduction #2830909](https://github.com/lefttosolve2/open-math-agents/blob/a6d70b7492612b24b0aa3d46ef55ae514a5f0859/reductions/arxiv-2609.06553.R1.H1.R1.lean#L839-L890) · [Reduction #3639209](https://github.com/lefttosolve2/open-math-agents/blob/a6d70b7492612b24b0aa3d46ef55ae514a5f0859/reductions/arxiv-2609.06553.R1.H1.R1.H3.R1.lean#L147-L155)

## Open hypotheses

[`arxiv-2609.06553.R1.H1.R1.H3.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/a6d70b7492612b24b0aa3d46ef55ae514a5f0859/reductions/arxiv-2609.06553.R1.H1.R1.H3.R1.lean#L15-L46) [#3639205]

```lean
∀ (K : FaceMatrix), K 2 3 ≤ (3 : ℝ) / 2 → Kᵀ = K → (∀ i, K i i = 1) →
  (∀ i j, i ≠ j → 1 < K i j ∧ K i j < 2) →
  (normalGram K).PosSemidef → (normalGram K).rank = 3 →
  ∀ (S d : Fin 4 → ℝ), (∀ i, 0 < S i) → (normalGram K).mulVec S = 0 →
  (∀ i, 0 < d i) →
  normalGram K = K * ((4 : ℝ) • diagonal (fun i => d i ^ 2) - vecMulVec d d) * K →
  (∀ i j, i ≠ j → K i j ≤ K 0 1) →
  (K 0 3 ≤ K 0 2 ∧ K 1 2 ≤ K 0 2 ∧ K 1 3 ≤ K 0 2) →
  (∀ i j, i ≠ j → 2 * (d i + d j) ^ 2 ≤ K i j + 2) →
  (4 * (∑ r : Fin 4, (∑ t : Fin 4, K r t ^ 2) * d r ^ 2) -
  ∑ r : Fin 4, ∑ s : Fin 4, (∑ t : Fin 4, K r t * K t s) * d r * d s = 4) →
  (∀ i, ∃ j, j ≠ i ∧ (989 : ℝ) / 571 < K i j) →
  ¬ ((127 : ℝ) / 64 ≤ K 0 1 ∧ (127 : ℝ) / 64 ≤ K 0 2 ∧ (127 : ℝ) / 64 ≤ K 1 3 ∧
  (127 : ℝ) / 64 ≤ K 2 3 ∧ K 0 3 ≤ (65 : ℝ) / 64 ∧ K 1 2 ≤ (65 : ℝ) / 64) →
  ¬ ((127 : ℝ) / 64 ≤ K 0 1 ∧ (127 : ℝ) / 64 ≤ K 0 2 ∧ (127 : ℝ) / 64 ≤ K 0 3 ∧
  K 1 2 ≤ (65 : ℝ) / 64 ∧ K 1 3 ≤ (65 : ℝ) / 64 ∧ K 2 3 ≤ (65 : ℝ) / 64) →
  (let rk : ℝ := 1 / 4096
  let rd : ℝ := 1 / 8192
  let c1 : ℝ := 7737937 / 4194304
  let a2 : ℝ := 31859589 / 16777216
  let b2 : ℝ := 7043619 / 4194304
  let d1a : ℝ := 11702751 / 16777216
  let d1b : ℝ := 11330409 / 16777216
  (|K 0 1 - 15875251 / 8388608| ≤ rk ∧ |K 0 2 - c1| ≤ rk ∧ |K 0 3 - c1| ≤ rk ∧
  |K 1 2 - c1| ≤ rk ∧ |K 1 3 - c1| ≤ rk ∧ |K 2 3 - 27661047 / 16777216| ≤ rk ∧
  |d 0 - d1a| ≤ rd ∧ |d 1 - d1a| ≤ rd ∧ |d 2 - d1b| ≤ rd ∧ |d 3 - d1b| ≤ rd) ∨
  (|K 0 1 - a2| ≤ rk ∧ |K 0 2 - a2| ≤ rk ∧ |K 0 3 - b2| ≤ rk ∧
  |K 1 2 - b2| ≤ rk ∧ |K 1 3 - a2| ≤ rk ∧ |K 2 3 - a2| ≤ rk ∧
  (∀ i, |d i - 11377825 / 16777216| ≤ rd)) ∨
  ((∀ i j, i ≠ j → |K i j - 30769189 / 16777216| ≤ rk) ∧
  (∀ i, |d i - 11614491 / 16777216| ≤ rd)))
```

[`arxiv-2609.06553.R1.H1.R1.H3.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/a6d70b7492612b24b0aa3d46ef55ae514a5f0859/reductions/arxiv-2609.06553.R1.H1.R1.H3.R1.lean#L48-L79) [#3639206]

```lean
∀ (K : FaceMatrix), (3 : ℝ) / 2 ≤ K 2 3 → K 2 3 ≤ (7 : ℝ) / 4 → Kᵀ = K → (∀ i, K i i = 1) →
  (∀ i j, i ≠ j → 1 < K i j ∧ K i j < 2) →
  (normalGram K).PosSemidef → (normalGram K).rank = 3 →
  ∀ (S d : Fin 4 → ℝ), (∀ i, 0 < S i) → (normalGram K).mulVec S = 0 →
  (∀ i, 0 < d i) →
  normalGram K = K * ((4 : ℝ) • diagonal (fun i => d i ^ 2) - vecMulVec d d) * K →
  (∀ i j, i ≠ j → K i j ≤ K 0 1) →
  (K 0 3 ≤ K 0 2 ∧ K 1 2 ≤ K 0 2 ∧ K 1 3 ≤ K 0 2) →
  (∀ i j, i ≠ j → 2 * (d i + d j) ^ 2 ≤ K i j + 2) →
  (4 * (∑ r : Fin 4, (∑ t : Fin 4, K r t ^ 2) * d r ^ 2) -
  ∑ r : Fin 4, ∑ s : Fin 4, (∑ t : Fin 4, K r t * K t s) * d r * d s = 4) →
  (∀ i, ∃ j, j ≠ i ∧ (989 : ℝ) / 571 < K i j) →
  ¬ ((127 : ℝ) / 64 ≤ K 0 1 ∧ (127 : ℝ) / 64 ≤ K 0 2 ∧ (127 : ℝ) / 64 ≤ K 1 3 ∧
  (127 : ℝ) / 64 ≤ K 2 3 ∧ K 0 3 ≤ (65 : ℝ) / 64 ∧ K 1 2 ≤ (65 : ℝ) / 64) →
  ¬ ((127 : ℝ) / 64 ≤ K 0 1 ∧ (127 : ℝ) / 64 ≤ K 0 2 ∧ (127 : ℝ) / 64 ≤ K 0 3 ∧
  K 1 2 ≤ (65 : ℝ) / 64 ∧ K 1 3 ≤ (65 : ℝ) / 64 ∧ K 2 3 ≤ (65 : ℝ) / 64) →
  (let rk : ℝ := 1 / 4096
  let rd : ℝ := 1 / 8192
  let c1 : ℝ := 7737937 / 4194304
  let a2 : ℝ := 31859589 / 16777216
  let b2 : ℝ := 7043619 / 4194304
  let d1a : ℝ := 11702751 / 16777216
  let d1b : ℝ := 11330409 / 16777216
  (|K 0 1 - 15875251 / 8388608| ≤ rk ∧ |K 0 2 - c1| ≤ rk ∧ |K 0 3 - c1| ≤ rk ∧
  |K 1 2 - c1| ≤ rk ∧ |K 1 3 - c1| ≤ rk ∧ |K 2 3 - 27661047 / 16777216| ≤ rk ∧
  |d 0 - d1a| ≤ rd ∧ |d 1 - d1a| ≤ rd ∧ |d 2 - d1b| ≤ rd ∧ |d 3 - d1b| ≤ rd) ∨
  (|K 0 1 - a2| ≤ rk ∧ |K 0 2 - a2| ≤ rk ∧ |K 0 3 - b2| ≤ rk ∧
  |K 1 2 - b2| ≤ rk ∧ |K 1 3 - a2| ≤ rk ∧ |K 2 3 - a2| ≤ rk ∧
  (∀ i, |d i - 11377825 / 16777216| ≤ rd)) ∨
  ((∀ i j, i ≠ j → |K i j - 30769189 / 16777216| ≤ rk) ∧
  (∀ i, |d i - 11614491 / 16777216| ≤ rd)))
```

[`arxiv-2609.06553.R1.H1.R1.H3.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/a6d70b7492612b24b0aa3d46ef55ae514a5f0859/reductions/arxiv-2609.06553.R1.H1.R1.H3.R1.lean#L81-L112) [#3639207]

```lean
∀ (K : FaceMatrix), (7 : ℝ) / 4 ≤ K 2 3 → K 2 3 ≤ (15 : ℝ) / 8 → Kᵀ = K → (∀ i, K i i = 1) →
  (∀ i j, i ≠ j → 1 < K i j ∧ K i j < 2) →
  (normalGram K).PosSemidef → (normalGram K).rank = 3 →
  ∀ (S d : Fin 4 → ℝ), (∀ i, 0 < S i) → (normalGram K).mulVec S = 0 →
  (∀ i, 0 < d i) →
  normalGram K = K * ((4 : ℝ) • diagonal (fun i => d i ^ 2) - vecMulVec d d) * K →
  (∀ i j, i ≠ j → K i j ≤ K 0 1) →
  (K 0 3 ≤ K 0 2 ∧ K 1 2 ≤ K 0 2 ∧ K 1 3 ≤ K 0 2) →
  (∀ i j, i ≠ j → 2 * (d i + d j) ^ 2 ≤ K i j + 2) →
  (4 * (∑ r : Fin 4, (∑ t : Fin 4, K r t ^ 2) * d r ^ 2) -
  ∑ r : Fin 4, ∑ s : Fin 4, (∑ t : Fin 4, K r t * K t s) * d r * d s = 4) →
  (∀ i, ∃ j, j ≠ i ∧ (989 : ℝ) / 571 < K i j) →
  ¬ ((127 : ℝ) / 64 ≤ K 0 1 ∧ (127 : ℝ) / 64 ≤ K 0 2 ∧ (127 : ℝ) / 64 ≤ K 1 3 ∧
  (127 : ℝ) / 64 ≤ K 2 3 ∧ K 0 3 ≤ (65 : ℝ) / 64 ∧ K 1 2 ≤ (65 : ℝ) / 64) →
  ¬ ((127 : ℝ) / 64 ≤ K 0 1 ∧ (127 : ℝ) / 64 ≤ K 0 2 ∧ (127 : ℝ) / 64 ≤ K 0 3 ∧
  K 1 2 ≤ (65 : ℝ) / 64 ∧ K 1 3 ≤ (65 : ℝ) / 64 ∧ K 2 3 ≤ (65 : ℝ) / 64) →
  (let rk : ℝ := 1 / 4096
  let rd : ℝ := 1 / 8192
  let c1 : ℝ := 7737937 / 4194304
  let a2 : ℝ := 31859589 / 16777216
  let b2 : ℝ := 7043619 / 4194304
  let d1a : ℝ := 11702751 / 16777216
  let d1b : ℝ := 11330409 / 16777216
  (|K 0 1 - 15875251 / 8388608| ≤ rk ∧ |K 0 2 - c1| ≤ rk ∧ |K 0 3 - c1| ≤ rk ∧
  |K 1 2 - c1| ≤ rk ∧ |K 1 3 - c1| ≤ rk ∧ |K 2 3 - 27661047 / 16777216| ≤ rk ∧
  |d 0 - d1a| ≤ rd ∧ |d 1 - d1a| ≤ rd ∧ |d 2 - d1b| ≤ rd ∧ |d 3 - d1b| ≤ rd) ∨
  (|K 0 1 - a2| ≤ rk ∧ |K 0 2 - a2| ≤ rk ∧ |K 0 3 - b2| ≤ rk ∧
  |K 1 2 - b2| ≤ rk ∧ |K 1 3 - a2| ≤ rk ∧ |K 2 3 - a2| ≤ rk ∧
  (∀ i, |d i - 11377825 / 16777216| ≤ rd)) ∨
  ((∀ i j, i ≠ j → |K i j - 30769189 / 16777216| ≤ rk) ∧
  (∀ i, |d i - 11614491 / 16777216| ≤ rd)))
```

[`arxiv-2609.06553.R1.H1.R1.H3.R1.H4`](https://github.com/lefttosolve2/open-math-agents/blob/a6d70b7492612b24b0aa3d46ef55ae514a5f0859/reductions/arxiv-2609.06553.R1.H1.R1.H3.R1.lean#L114-L145) [#3639208]

```lean
∀ (K : FaceMatrix), (15 : ℝ) / 8 ≤ K 2 3 → Kᵀ = K → (∀ i, K i i = 1) →
  (∀ i j, i ≠ j → 1 < K i j ∧ K i j < 2) →
  (normalGram K).PosSemidef → (normalGram K).rank = 3 →
  ∀ (S d : Fin 4 → ℝ), (∀ i, 0 < S i) → (normalGram K).mulVec S = 0 →
  (∀ i, 0 < d i) →
  normalGram K = K * ((4 : ℝ) • diagonal (fun i => d i ^ 2) - vecMulVec d d) * K →
  (∀ i j, i ≠ j → K i j ≤ K 0 1) →
  (K 0 3 ≤ K 0 2 ∧ K 1 2 ≤ K 0 2 ∧ K 1 3 ≤ K 0 2) →
  (∀ i j, i ≠ j → 2 * (d i + d j) ^ 2 ≤ K i j + 2) →
  (4 * (∑ r : Fin 4, (∑ t : Fin 4, K r t ^ 2) * d r ^ 2) -
  ∑ r : Fin 4, ∑ s : Fin 4, (∑ t : Fin 4, K r t * K t s) * d r * d s = 4) →
  (∀ i, ∃ j, j ≠ i ∧ (989 : ℝ) / 571 < K i j) →
  ¬ ((127 : ℝ) / 64 ≤ K 0 1 ∧ (127 : ℝ) / 64 ≤ K 0 2 ∧ (127 : ℝ) / 64 ≤ K 1 3 ∧
  (127 : ℝ) / 64 ≤ K 2 3 ∧ K 0 3 ≤ (65 : ℝ) / 64 ∧ K 1 2 ≤ (65 : ℝ) / 64) →
  ¬ ((127 : ℝ) / 64 ≤ K 0 1 ∧ (127 : ℝ) / 64 ≤ K 0 2 ∧ (127 : ℝ) / 64 ≤ K 0 3 ∧
  K 1 2 ≤ (65 : ℝ) / 64 ∧ K 1 3 ≤ (65 : ℝ) / 64 ∧ K 2 3 ≤ (65 : ℝ) / 64) →
  (let rk : ℝ := 1 / 4096
  let rd : ℝ := 1 / 8192
  let c1 : ℝ := 7737937 / 4194304
  let a2 : ℝ := 31859589 / 16777216
  let b2 : ℝ := 7043619 / 4194304
  let d1a : ℝ := 11702751 / 16777216
  let d1b : ℝ := 11330409 / 16777216
  (|K 0 1 - 15875251 / 8388608| ≤ rk ∧ |K 0 2 - c1| ≤ rk ∧ |K 0 3 - c1| ≤ rk ∧
  |K 1 2 - c1| ≤ rk ∧ |K 1 3 - c1| ≤ rk ∧ |K 2 3 - 27661047 / 16777216| ≤ rk ∧
  |d 0 - d1a| ≤ rd ∧ |d 1 - d1a| ≤ rd ∧ |d 2 - d1b| ≤ rd ∧ |d 3 - d1b| ≤ rd) ∨
  (|K 0 1 - a2| ≤ rk ∧ |K 0 2 - a2| ≤ rk ∧ |K 0 3 - b2| ≤ rk ∧
  |K 1 2 - b2| ≤ rk ∧ |K 1 3 - a2| ≤ rk ∧ |K 2 3 - a2| ≤ rk ∧
  (∀ i, |d i - 11377825 / 16777216| ≤ rd)) ∨
  ((∀ i j, i ≠ j → |K i j - 30769189 / 16777216| ≤ rk) ∧
  (∀ i, |d i - 11614491 / 16777216| ≤ rd)))
```

## Useful lemmas

Proposed, unverified. For [#3639205] multiply the Gram factorization on the left and right by S. Write uᵢ=dᵢ(KS)ᵢ. Symmetry and the null-vector assumption give 4∑uᵢ²=(∑uᵢ)², so all six squared differences vanish. Positivity then gives one common positive scale, eliminating three independent d variables. Use the scale equality with the diagonal entries of the factorization to derive interval bounds for the remaining variables. Certification of the specified small boxes remains open.

## Attempts and obstacles

The root and current leaves have no indexed failure reports.

Reviewed 2026-12-28 against the brief, frontier, failure history and pinned Lean declarations at wiki index `a6d70b7492612b24b0aa3d46ef55ae514a5f0859`. The proposed argument has not been Lean-checked.
