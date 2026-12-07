# Erdős Problem 364 — strong

**Left to Solve ID** `Erdos364.erdos_364.variants.strong`

The route combines an abc-style radical inequality with a uniform bound for a three-factor square equation. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/364.lean#L45) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos364.erdos_364.variants.strong)

## Reduction and accepted work

Follow the pinned conditional route below. Each reduction closes its parent only after its remaining hypotheses are supplied; the leaf statements retain the decisive bounds and assumptions. [R2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos364.erdos_364.variants.strong.R2.lean)

The selected route lists its open inputs below.

## Remaining Lean goal

- `Erdos364.erdos_364.variants.strong.R2.H1` · [Lean declaration 900475](https://wiki.lefttosolve.com/api/decl/900475).

```lean
∀ e : ℕ, 0 < e → ∃ A : ℕ, ∀ m n R : ℕ, 0 < m → m < n → R ^ 2 ∣ m * n → (∀ p : ℕ, p.Prime → p ∣ m * n → p ∣ R) → n ^ e ≤ A * ((n - m) * R) ^ (e + 1)
```
- `Erdos364.erdos_364.variants.strong.R2.H2` · [Lean declaration 900476](https://wiki.lefttosolve.com/api/decl/900476).

```lean
∃ K B : ℕ, 0 < K ∧ ∀ d X Y h w : ℕ, 0 < d → Squarefree d → 0 < X → 0 < h → h < w → w ≠ 2 * h → d ∣ X → d ^ 3 ∣ Y → ¬ (IsSquare X ∨ IsSquare (X + d * h) ∨ IsSquare (X + d * w)) → Y ^ 2 = X * (X + d * h) * (X + d * w) → X ≤ B * (d * w) ^ K
```

## Proof lead

For the first leaf, compare R with the radical of mn using the support and square-divisibility hypotheses. For the second, transform Y²=X(X+dh)(X+dw) into an integral-point bound retaining squarefree d and the excluded w=2h case. Neither leaf follows just from finiteness for each fixed curve. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Erdos364.erdos_364.variants.strong.lean`, `proofs/Erdos364.erdos_364.variants.strong.R2.H1.lean`, `proofs/Erdos364.erdos_364.variants.strong.R2.H2.lean`. The checks cover the cached wiki declarations and exact proof paths; full Lean source was not downloaded or compiled for this dossier. No claim, pending-submission, or desk-availability check was made. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos364.erdos_364.variants.strong)
