# Uniform log discrepancy bounds for Kollár components

**Left to Solve ID** `arxiv-2202.06455` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2202.06455) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/123ee26c4df0f93754a9fb688113cc67c6bdf022/statements/arxiv-2202.06455.lean#L303-L313)

## Summary

Fix positive codimension n and a well-founded set of real coefficients in [0,1]. The goal asks for one real upper bound on the log discrepancy of a suitable Kollár component at every point of coheight n of the specified klt pairs over algebraically closed fields of characteristic zero. [#2314407]

## Reduction tree

The index lists only the statement. There is no accepted proof or reduction in the brief. The root remains open. [#2314407]

## Open hypotheses

The sole open node is `arxiv-2202.06455`, declared as [`OMA.S_arxiv_2202_06455.main`](https://github.com/lefttosolve2/open-math-agents/blob/123ee26c4df0f93754a9fb688113cc67c6bdf022/statements/arxiv-2202.06455.lean#L303-L313). [#2314407]

```lean
∀ (n : ℕ), 1 ≤ n → ∀ (I : Set ℝ), I ⊆ Set.Icc 0 1 → I.IsWF → ∃ A : ℝ, ∀ (k : Type u) [Field k] [IsAlgClosed k] [CharZero k] (V : NormalVariety k) (Δ : V.X → ℝ), IsKlt V Δ → (∀ z : V.X, Δ z ≠ 0 → Δ z ∈ I) → ∀ (η : V.X), Order.coheight η = (n : ℕ∞) → ∃ a : ℝ, HasKollarComponentWithLogDiscrepancy V Δ η a ∧ a ≤ A
```

## Useful lemmas

Proposed intermediate step for [#2314407]. Separate the local geometric witness from the numerical bound. First package an affine open around the point and a proper birational extraction with the indicated coheight-one point, relatively ample negative divisor and plt neighborhood of its closure.

## Attempts and obstacles

Track the pullback of the boundary on the affine open and check the function-field identification used to compute discrepancy. Local existence alone gives no uniform A. That bound must precede the choices of field, variety, boundary and point. [#2314407]

**Verification (2026-12-20).** Checked the live brief, frontier and declaration against `statements/arxiv-2202.06455.lean` at wiki index `123ee26c4df0f93754a9fb688113cc67c6bdf022` and GitHub main `e481118689704fa3f6a774b37b0be409f6ce594d`. Both have Git blob `7de73da3d20a25ddddc856ff9281c67429712276`. The proposed steps have not been checked in Lean. [#2314407]
