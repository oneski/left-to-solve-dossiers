# Zhao Conjecture 1.5: density-one Lang-type height bound on Mordell curve twists

**Left to Solve ID** `arxiv-2108.10953`

For every `ε > 0`, the density of sixth-power-free `d` with `|d| ≤ B` for which every non-torsion point on `y² = x³ + d` has canonical height exceeding `|d|^{1/6 - ε}` tends to `1` as `B → ∞`. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/db8e14c76273a10ba83031a530acc7013d906632/statements/arxiv-2108.10953.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2108.10953)

## Reduction and accepted work

The checked wiki record contains the root statement and no reduction or accepted proof file. The open goal is the root declaration itself.

## Remaining Lean goal

- `arxiv-2108.10953` · [Lean declaration 1039449](https://wiki.lefttosolve.com/api/decl/1039449) (`OMA.S_arxiv_2108_10953.main`).

```lean
∀ ε : ℝ, 0 < ε → Tendsto (fun B : ℕ => ((boundedTwists B ∩ {d | HasHeightBound d ε}).ncard : ℝ) / ((boundedTwists B).ncard : ℝ)) atTop (nhds 1)
```

## Proof lead

Lang's conjecture for Mordell curves in a density-one form (Zhao, arXiv:2108.10953, Conj. 1.5). A full proof requires analytic rank distribution results on Mordell curves (Ruth, Bhargava–Elkies–Shnidman) combined with effective lower bounds on canonical heights for small-height points away from torsion. Formal attack: use Mathlib's `WeierstrassCurve.toAffine.Point` and build the canonical height limit on height-of-x; prove the limit exists using the quasi-parallelogram law `ĥ(2P) ≈ 4 ĥ(P)` (not in Mathlib). The claim is conjectural. Trap: `logXHeight` sends the point at infinity to 0 by the match on `.zero`; the canonical height limit needs independence from the sequence. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `db8e14c76273a10ba83031a530acc7013d906632`. The wiki reported no existing dossier. Upstream revision `d3b1933a9c2d34036bcfd130ce02211b57c31ed1` has no file at `proofs/arxiv-2108.10953.lean`. The checks cover the indexed declarations and exact proof paths. The proposed lead was not Lean-checked. Pending submissions and desk availability were not checked. [Wiki record](https://wiki.lefttosolve.com/api/problem/arxiv-2108.10953)
