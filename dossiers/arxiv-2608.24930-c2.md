# Bound the window sum above and away from zero eventually for every positive C

**Left to Solve ID** `arxiv-2608.24930-c2`

Bound the window sum above and away from zero eventually for every positive C. [Wiki](https://wiki.lefttosolve.com/problem/arxiv-2608.24930-c2) · [Lean root record](https://github.com/lefttosolve2/open-math-agents/blob/df73b7cde6c2fee80b690c672b847dfd7dc5db4b/statements/arxiv-2608.24930-c2.lean#L31-L34) [#4101566]

## Reduction and accepted work

The frontier points directly to [`OMA.S_arxiv_2608_24930_c2.main`](https://github.com/lefttosolve2/open-math-agents/blob/df73b7cde6c2fee80b690c672b847dfd7dc5db4b/statements/arxiv-2608.24930-c2.lean#L31-L34) [#4101566]. No child reductions or accepted root proof appear in the brief.

## Remaining Lean goal

Open leaf `arxiv-2608.24930-c2` is the root above. Indexed statement or extract [#4101566] 

```lean
∀ C : ℝ, 0 < C → ∃ B c X₀ : ℝ, 0 < c ∧ ∀ x : ℝ, X₀ ≤ x → |windowSum C x - 4 * C| ≤ B ∧ c ≤ windowSum C x
```

## Proof lead

Proposed approach (unverified) — Prove eventual bounds c ≤ windowSum C x ≤ U separately and take the maximum of their cutoffs. Then B = max (4C) (U−4C) suffices. A bounded deviation alone permits zeros when B ≥ 4C.

## Verification

2026-12-28 · Wiki index `df73b7cde6c2fee80b690c672b847dfd7dc5db4b`. Checked the brief and frontier against pinned declaration records only. No source replay or Lean compilation.
