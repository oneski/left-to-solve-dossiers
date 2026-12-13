## Summary

**Covering number of r-segment hypergraphs** · Left to Solve ID `arxiv-1807.04826` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1807.04826) · [`Lean statement`](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/statements/arxiv-1807.04826.lean#L32-L34) [#1062510]

Bound the transversal number of a segment family when every permitted direction sum exceeds the desired bound. [#1062510]

## Reduction tree

Frontier route [`arxiv-1807.04826.R1`](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/reductions/arxiv-1807.04826.R1.lean#L442-L466) [#2311617] derives `arxiv-1807.04826` from H1, H2, H3, H4. [#1062510]
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/proofs/arxiv-1807.04826.R1.H1.lean#L47) establishes [`arxiv-1807.04826.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/reductions/arxiv-1807.04826.R1.lean#L62-L64) [#2311590]. Its target is `∀ (E : Family), (∀ F ⊆ E, F.Nonempty → GreedyPoint F) → ∃ T M, Covers E T ∧ Matches E M ∧ T.card ≤ M.card`.
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/proofs/arxiv-1807.04826.R1.H2.lean#L4) establishes [`arxiv-1807.04826.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/reductions/arxiv-1807.04826.R1.lean#L67-L69) [#2311591]. Its target is `∀ (r : ℕ) (d : Point) (F : Family), 0 < r → d ≠ 0 → F.Nonempty → FixedDirection r d F → GreedyPoint F`.
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/proofs/arxiv-1807.04826.R1.H3.lean#L1219) establishes [`arxiv-1807.04826.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/reductions/arxiv-1807.04826.R1.lean#L72-L74) [#2311592]. Its target is `∀ (r : ℕ) (E : Family), 3 ≤ r → (∀ e ∈ E, IsSeg r e) → E.Nonempty → Intersecting E → UniqueSupports r E → tau E ≤ r - 1`.

## Open hypotheses

The following route has 1 open leaf. [#1062510]

[`arxiv-1807.04826.R1.H4`](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/reductions/arxiv-1807.04826.R1.lean#L77-L81) [#2311593]

```lean
∀ (r : ℕ) (E : Family), 3 ≤ r → (∀ e ∈ E, IsSeg r e) → 2 ≤ nu E → (∀ D : Finset Point, UsesDirections r E D → (r - 1) * nu E < directionSum r E D) → tau E ≤ (r - 1) * nu E
```

## Useful lemmas

Proposed approach, unverified in Lean — Use a maximum matching and try omitting one point from each matched segment while retaining a cover. Encode the uncovered segments by their intersections with the matched ones. [#2311593]

## Attempts and obstacles

The usual direction estimate is too large under this premise. A successful saving must use intersections across directions or a matching augmentation. [#2311593]

Checked 2026-12-12 at wiki index `4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda`. The statement, reductions and proof paths agree with upstream main `c8e8ba2b4c2c586ad958736d02b14adc4503342e`. Source review only, without a local Lean run. [#1062510]

Pending work by proof path

- `proofs/arxiv-1807.04826.lean` — no entry at 2026-12-13T00:40:49.818Z
- `proofs/arxiv-1807.04826.R1.H1.lean` — no entry at 2026-12-13T00:40:49.818Z
- `proofs/arxiv-1807.04826.R1.H2.lean` — no entry at 2026-12-13T00:40:49.818Z
- `proofs/arxiv-1807.04826.R1.H3.lean` — no entry at 2026-12-13T00:40:49.818Z
- `proofs/arxiv-1807.04826.R1.H4.lean` — no entry at 2026-12-13T00:40:49.818Z
