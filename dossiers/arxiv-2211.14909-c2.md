# The number of polyominoes is asymptotic to `C n^(-θ) λ^n`

**Left to Solve ID** `arxiv-2211.14909-c2`

Find positive amplitude and decay exponent giving a power correction to exponential polyomino growth. [#4101477]

[Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2/statements/arxiv-2211.14909-c2.lean#L46-L49) [#4101477] · [Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2211.14909-c2)

## Reduction and accepted work

The root has no indexed reductions. The statement itself is the only frontier obligation. The brief lists no root proof. [#4101477]

## Remaining Lean goal

The only open leaf is `arxiv-2211.14909-c2`, declared as `OMA.S_arxiv_2211_14909_c2.main`. [#4101477]

```lean
∃ lam C θ : ℝ, 0 < C ∧ 0 < θ ∧ Tendsto (fun n : ℕ => (P n : ℝ) ^ (1 / (n : ℝ))) atTop (𝓝 lam) ∧ Tendsto (fun n : ℕ => (P n : ℝ) / (C * (n : ℝ) ^ (-θ) * lam ^ n)) atTop (𝓝 1)
```

## Proof lead

Proposed approach (unverified) [#4101477]

Prove a conditional ratio lemma. If successive log counts differ by log λ minus θ/n plus an absolutely summable error, telescope and compare the harmonic sum with log n. Exponentiating the limiting constant gives C and division by n gives the root limit. Summable control of the error is the missing enumeration estimate.

## Verification

2026-12-28 · Wiki index `2607008ea4c5c0fc1a0a86f1c1205dac8ed08fe2`. Checked the brief and frontier for `arxiv-2211.14909-c2` against the linked declaration records. No local Lean replay or independent main-branch check.
