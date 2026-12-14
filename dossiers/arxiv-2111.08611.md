# Norm inequalities used in stochastic extragradient analysis

**Left to Solve ID** `arxiv-2111.08611` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2111.08611) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/052aae384babc286988973db5f57100fba00c07a/statements/arxiv-2111.08611.lean#L21-L26)

## Summary

Following Appendix C.1 of Gorbunov, Berard, Gidel and Loizou, the file proves three elementary inequalities in real Euclidean space: the squared norm of a sum is at most the number of summands times the sum of squared norms; the squared norm of a sum of two vectors is at least half the squared norm of the first minus the squared norm of the second; and the polarization identity. [#1066307]

## Reduction tree

The root [`OMA.S_arxiv_2111_08611.main`](https://github.com/lefttosolve2/open-math-agents/blob/052aae384babc286988973db5f57100fba00c07a/statements/arxiv-2111.08611.lean#L21-L26) is proved directly by the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/052aae384babc286988973db5f57100fba00c07a/proofs/arxiv-2111.08611.lean#L6-L23); there are no reduction files or intermediate leaves. [#1066307] [#291065]

## Open hypotheses

None. The exact root proposition is proved. [#1066307] [#291065]

```lean
∀ {d n : ℕ}, 1 ≤ n →
  ∀ (v : Fin n → EuclideanSpace ℝ (Fin d)) (a b : EuclideanSpace ℝ (Fin d)),
  ‖∑ i, v i‖ ^ 2 ≤ (n : ℝ) * (∑ i, ‖v i‖ ^ 2) ∧
    ‖a + b‖ ^ 2 ≥ (1 / 2 : ℝ) * ‖a‖ ^ 2 - ‖b‖ ^ 2 ∧
    2 * ⟪a, b⟫ = ‖a‖ ^ 2 + ‖b‖ ^ 2 - ‖a - b‖ ^ 2
```

## Useful lemmas

The first bound combines the triangle inequality with the Cauchy-Schwarz inequality for the sum of norms. The second follows from the reverse triangle inequality and a square completion. The polarization identity is the standard real identity for the norm of a difference. [#291065]

## Attempts and obstacles

These are the basic estimates behind the convergence rates in the paper, but the file does not perform the stochastic analysis itself. A natural continuation is to use them to derive the one-step descent lemma and the resulting rate for extragradient, which requires probabilistic hypotheses absent here. [#291065]

**Verification (2026-12-14).** Wiki index at selection `052aae384babc286988973db5f57100fba00c07a`, live index `1793c063a0ec25f0d0036f7506b61e2cce50dffb`. Pinned Git blobs: `statements/arxiv-2111.08611.lean` sha1 `07951b00bb32e68eeded452e6de3206b34d55411` (sha256 `a0e474f7429cd401074ee371cf48dde689ed9db99acaa29af15b406af6f663f4`) and `proofs/arxiv-2111.08611.lean` sha1 `f0302c5b68f7e5f1ea841b8a120a6ef04c6c49d2` (sha256 `cc650c7508a7c02bd05bca9aa6029e0313ad84856b289112d8b345ad9dfadaa5`); both byte-identical at upstream `main` `49c9fcc7c2ed204a1726c6ca8085a166824b6a76`. Statement and accepted proof read in full; brief, frontier and declaration records checked live. No independent Lean build or desk check was run and no wiki write was made. [#1066307] [#291065]
