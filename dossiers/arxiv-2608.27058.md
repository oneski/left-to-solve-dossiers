# Preperiods of the Euler zigzag numbers modulo odd prime powers

**Left to Solve ID** `arxiv-2608.27058`

Determine prime-square obstructions controlling preperiods of Euler zigzag numbers. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/statements/arxiv-2608.27058.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2608.27058)

## Reduction and accepted work

The selected conditional route separates the following residual cases; all listed inputs are needed on this route, and the reductions alone do not prove the root. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/arxiv-2608.27058.R1.lean) → [R1.H3.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/arxiv-2608.27058.R1.H3.R1.lean) → [R1.H3.R1.H1.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/arxiv-2608.27058.R1.H3.R1.H1.R1.lean) → [R1.H3.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/arxiv-2608.27058.R1.H3.R1.H2.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/arxiv-2608.27058.R1.H1.lean), [R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/arxiv-2608.27058.R1.H2.lean), [R1.H3.R1.H1.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/arxiv-2608.27058.R1.H3.R1.H1.R1.H1.lean).

## Remaining Lean goal

- `arxiv-2608.27058.R1.H3.R1.H1.R1.H2` · [Lean declaration 958209](https://wiki.lefttosolve.com/api/decl/958209).

```lean
∀ p : ℕ, p.Prime → 5 ≤ p → ∀ k : ℕ, 1 ≤ k → 2 * k < 3 + p ^ 2 * Nat.lcm (p - 1) 4 → ¬ (p ^ 2 ∣ zigzag (2 * k) ∧ p ^ 2 ∣ zigzag (2 * k + 1))
```
- `arxiv-2608.27058.R1.H3.R1.H2.R1.H1` · [Lean declaration 958211](https://wiki.lefttosolve.com/api/decl/958211).

```lean
∀ k : ℕ, 2 * k + 1 < 3 + (3 : ℕ) ^ 2 * Nat.lcm (3 - 1) 4 → ¬ ((3 : ℕ) ^ 2 ∣ zigzag (2 * k + 1) ∧ (3 : ℕ) ^ 2 ∣ zigzag (2 * k + 2))
```
- `arxiv-2608.27058.R1.H3.R1.H2.R1.H2` · [Lean declaration 958212](https://wiki.lefttosolve.com/api/decl/958212).

```lean
∀ p : ℕ, p.Prime → 5 ≤ p → ∀ k : ℕ, 2 * k + 1 < 3 + p ^ 2 * Nat.lcm (p - 1) 4 → ¬ (p ^ 2 ∣ zigzag (2 * k + 1) ∧ p ^ 2 ∣ zigzag (2 * k + 2))
```

## Proof lead

For p=3 enumerate k with 2*k+1<39 using the exact zigzag recurrence and check the adjacent divisibility exclusions modulo nine. For p≥5 derive a recurrence or generating-function identity modulo p² covering the full stated period bound. A finite calculation for any fixed p does not prove the universally quantified prime branches. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/arxiv-2608.27058.lean`, `proofs/arxiv-2608.27058.R1.H3.R1.H1.R1.H2.lean`, `proofs/arxiv-2608.27058.R1.H3.R1.H2.R1.H1.lean`, `proofs/arxiv-2608.27058.R1.H3.R1.H2.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/arxiv-2608.27058)
