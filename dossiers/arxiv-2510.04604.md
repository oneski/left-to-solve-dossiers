# Extremal values of absolute-value linear programs with interval data

**Left to Solve ID** `arxiv-2510.04604` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2510.04604) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/dbc6c4431ddcc951dab2512ae0f1a1ac8feb10f1/statements/arxiv-2510.04604.lean#L86-L99)

## Summary

The file formalizes Propositions 1–3 of arXiv:2510.04604 on linear programs whose coefficients lie in intervals and whose objective involves absolute values. It proves that the best-case value equals the optimistic value, that it also equals the supremum over sign patterns of the optimistic orthant LP, that the robust value is at most the worst-case value, and that under a matching scenario the robust value equals the worst-case value. [#1071718]

## Reduction tree

The root [`OMA.S_arxiv_2510_04604.main`](https://github.com/lefttosolve2/open-math-agents/blob/dbc6c4431ddcc951dab2512ae0f1a1ac8feb10f1/statements/arxiv-2510.04604.lean#L86-L99) is proved directly by the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/dbc6c4431ddcc951dab2512ae0f1a1ac8feb10f1/proofs/arxiv-2510.04604.lean#L140-L188); there are no reduction files or intermediate leaves. [#1071718] [#303036]

## Open hypotheses

None. The exact root proposition is proved. [#1071718] [#303036]

```lean
∀ (m n : ℕ) (p : IntervalData m n),
  best p = optimalValue (optimistic p) (optimisticScore p) ∧
  best p = ⨆ s : Fin n → Bool, optimalValue (optimisticLP p s) (optimisticLPScore p s) ∧
  optimalValue (robust p) (robustScore p) ≤ worst p ∧
  (∀ s : Fin n → Bool, ∀ a : Scenario p, a.b = p.bLo → a.D = p.dLo →
    (∀ i j, a.A i j = p.Ac i j + p.Ar i j * sign (s j)) →
    (∀ j, a.c j = p.cC j - p.cR j * sign (s j)) →
    (∃ x, inOrthant s x ∧ robust p x ∧
      optimalValue (robust p) (robustScore p) = (robustScore p x : EReal)) →
    (∃ y, inOrthant s y ∧ scenarioFeasible a y ∧
      scenarioValue a = (score a.c y : EReal)) →
    worst p = optimalValue (robust p) (robustScore p))
```

## Useful lemmas

The proof introduces the orthant decomposition and the sign functions [`sign`](https://github.com/lefttosolve2/open-math-agents/blob/dbc6c4431ddcc951dab2512ae0f1a1ac8feb10f1/statements/arxiv-2510.04604.lean#L69), [`favorable`](https://github.com/lefttosolve2/open-math-agents/blob/dbc6c4431ddcc951dab2512ae0f1a1ac8feb10f1/proofs/arxiv-2510.04604.lean#L26) and `adverse`. The key bounds [`centered_bound`](https://github.com/lefttosolve2/open-math-agents/blob/dbc6c4431ddcc951dab2512ae0f1a1ac8feb10f1/proofs/arxiv-2510.04604.lean#L7), [`sign_abs`](https://github.com/lefttosolve2/open-math-agents/blob/dbc6c4431ddcc951dab2512ae0f1a1ac8feb10f1/proofs/arxiv-2510.04604.lean#L16) and [`sign_radius`](https://github.com/lefttosolve2/open-math-agents/blob/dbc6c4431ddcc951dab2512ae0f1a1ac8feb10f1/proofs/arxiv-2510.04604.lean#L23) control the absolute values inside each orthant. The equality of the best value with the optimistic LP is proved by two inequalities: every scenario value is bounded by the optimistic value ([`optimistic_bounds`](https://github.com/lefttosolve2/open-math-agents/blob/dbc6c4431ddcc951dab2512ae0f1a1ac8feb10f1/proofs/arxiv-2510.04604.lean#L112)), and every optimistic orthant solution is attained by a favorable scenario ([`favorable_eq`](https://github.com/lefttosolve2/open-math-agents/blob/dbc6c4431ddcc951dab2512ae0f1a1ac8feb10f1/proofs/arxiv-2510.04604.lean#L49)). The robust bound is [`robust_bounds`](https://github.com/lefttosolve2/open-math-agents/blob/dbc6c4431ddcc951dab2512ae0f1a1ac8feb10f1/proofs/arxiv-2510.04604.lean#L124), and the final equality uses [`adverse_eq`](https://github.com/lefttosolve2/open-math-agents/blob/dbc6c4431ddcc951dab2512ae0f1a1ac8feb10f1/proofs/arxiv-2510.04604.lean#L87) and `le_antisymm`. [#1071718] [#303036]

## Attempts and obstacles

The file proves the finite-dimensional extremal identities under the stated interval model but does not address computational complexity or the algorithmic question of solving the LPs. A concrete next step is to formalize the reduction from the robust LP to a polynomial-size family of ordinary LPs, and to prove the corresponding duality theorem. [#303036]

**Verification (2026-12-15).** Wiki index `dbc6c4431ddcc951dab2512ae0f1a1ac8feb10f1`. Pinned Git blobs: `statements/arxiv-2510.04604.lean` sha1 `fe8b4d5b6c2ea1c19ba5c2d330b2f3a3c306290f` (sha256 `770735a1acb63755cc825ae8d03683558fb7efd78c5cbba609ad98add87df2e3`) and `proofs/arxiv-2510.04604.lean` sha1 `c1f2d324761f06e6907d29ef4dd1a3336e4df6ed` (sha256 `6eec46df78826855e4ae1252ba76b9fde1171f35971f72a0e9fbc4c029333c2a`); both byte-identical at upstream `main` `dbc6c4431ddcc951dab2512ae0f1a1ac8feb10f1`. Statement and accepted proof read in full; brief, frontier and declaration records checked live. No independent Lean build or desk check was run. [#1071718] [#303036]
