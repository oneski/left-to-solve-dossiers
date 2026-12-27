## Summary

Betke–Henk–Wills lattice-point bounds

**Left to Solve ID** `arxiv-2603.00007`

Betke, Henk, and Wills conjectured that a compact convex 0-symmetric body K with nonempty interior contains at most ∏ ⌊2/λ_i + 1⌋ lattice points, where λ_i are the successive minima of K. A sharper bound is conjectured when K is strictly convex.

```lean
∀ d : ℕ, 0 < d → ∀ (B : Space d ≃ₗ[ℝ] Space d) (K : Set (Space d)),
  IsCompact K → Convex ℝ K → (interior K).Nonempty → (∀ x ∈ K, -x ∈ K) →
    let points := (K ∩ lattice B).ncard
    let mins := successiveMin K (lattice B)
    ((points : ℤ) ≤ ∏ i : Fin d, Int.floor (2 / mins i + 1)) ∧
    (StrictConvex ℝ K →
      (points : ℤ) ≤ 2 * (∏ i : Fin d, Int.ceil (2 / mins i)) - 1)
```

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/statements/arxiv-2603.00007.lean#L26-L35) [#1072402] · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2603.00007) · [arXiv:2603.00007](https://arxiv.org/abs/2603.00007)

Current route · [`arxiv-2603.00007.R1.H1.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/arxiv-2603.00007.R1.H1.R1.H1.R1.lean#L12-L22) [#3633067] [`arxiv-2603.00007.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/arxiv-2603.00007.R1.H1.R1.lean#L49-L59) [#2571099] [`arxiv-2603.00007.R1.H2.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/arxiv-2603.00007.R1.H2.R1.H1.R1.lean#L12-L22) [#3633070] [`arxiv-2603.00007.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/arxiv-2603.00007.R1.H2.R1.lean#L49-L59) [#2571111]

## Reduction tree

The cheapest route is [`R1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/arxiv-2603.00007.R1.lean#L1410-L1427) [#2130047] with four open leaves. Dimension one is solved [#2130042]. Axis-aligned boxes are solved [#2130043]. The small-body regime 1 < λ_0 is solved [#2130037]. A dimensional reduction lemma handles the mixed regime λ_0 ≤ 1 < λ_{d−1} [#2130045]. The remaining work is the full-rank anisotropic regime, split into the general convex bound and the strictly convex bound, and further split by dimension. A reduction only derives its target from its hypotheses.

## Open hypotheses

**`arxiv-2603.00007.R1.H1.R1.H1.R1.H1`** · [#3633067]: the general anisotropic Betke–Henk–Wills bound on ℤ^d for d = 3 or 4 and d ≤ 300.

**`arxiv-2603.00007.R1.H1.R1.H2`** · [#2571099]: the same general bound for d ≥ 5.

**`arxiv-2603.00007.R1.H2.R1.H1.R1.H1`** · [#3633070]: the strictly convex anisotropic bound for d = 3 or 4 and d ≤ 300.

**`arxiv-2603.00007.R1.H2.R1.H2`** · [#2571111]: the strictly convex bound for d ≥ 5.

The brief lists no ready reuse proof.

## Useful lemmas

Proposed steps for [`arxiv-2603.00007.R1.H1.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/arxiv-2603.00007.R1.H1.R1.H1.R1.lean#L12-L22) [#3633067] [`arxiv-2603.00007.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/arxiv-2603.00007.R1.H1.R1.lean#L49-L59) [#2571099] [`arxiv-2603.00007.R1.H2.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/arxiv-2603.00007.R1.H2.R1.H1.R1.lean#L12-L22) [#3633070] [`arxiv-2603.00007.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/arxiv-2603.00007.R1.H2.R1.lean#L49-L59) [#2571111] (unverified)

Minkowski’s second theorem already bounds the volume of K by the product of the successive minima. The conjectured lattice-point bound is a discrete refinement of that volume estimate. The next step in dimensions 3 and 4 is a direct lattice-point count after a unimodular change of basis that aligns the successive-minima directions with the coordinate axes, reducing to a box comparison plus a controlled error. In dimension at least 5 the same alignment leaves a larger error, so one needs a covering argument by translates of a fundamental domain of the successive-minima lattice. These suggestions are unverified.

## Attempts and obstacles

The remaining obligations on this route are [`arxiv-2603.00007.R1.H1.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/arxiv-2603.00007.R1.H1.R1.H1.R1.lean#L12-L22) [#3633067] [`arxiv-2603.00007.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/arxiv-2603.00007.R1.H1.R1.lean#L49-L59) [#2571099] [`arxiv-2603.00007.R1.H2.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/arxiv-2603.00007.R1.H2.R1.H1.R1.lean#L12-L22) [#3633070] [`arxiv-2603.00007.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/arxiv-2603.00007.R1.H2.R1.lean#L49-L59) [#2571111]. No failure reports were indexed for the root or these leaves at review. The proposed argument has not been Lean-checked.

Verified 2026-12-27 against wiki index `8f28ef159670fc0b6fca72fc12a84ca132752313` using the brief, frontier and pinned declaration records.
