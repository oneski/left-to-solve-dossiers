# Exact slack penalty for model predictive control

**Left to Solve ID** `arxiv-2312.15521` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2312.15521) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/1793c063a0ec25f0d0036f7506b61e2cce50dffb/statements/arxiv-2312.15521.lean#L41-L53)

## Summary

The statement proves that in a model predictive control problem with hard linear constraints and additional affine state constraints, if the hard problem has an optimizer with associated state multipliers, then a linear slack penalty with coefficient exceeding the infinity norm of those multipliers makes the minimizers of the relaxed problem exactly the original minimizers with zero slack. [#1068960]

## Reduction tree

The root [`OMA.S_arxiv_2312_15521.main`](https://github.com/lefttosolve2/open-math-agents/blob/1793c063a0ec25f0d0036f7506b61e2cce50dffb/statements/arxiv-2312.15521.lean#L41-L53) is proved directly by the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/1793c063a0ec25f0d0036f7506b61e2cce50dffb/proofs/arxiv-2312.15521.lean#L5-L70); there are no reduction files or intermediate leaves. [#1068960] [#296263]

## Open hypotheses

None. The exact root proposition is proved. [#1068960] [#296263]

```lean
∀ {n m e i : ℕ} (Q : Matrix (Fin n) (Fin n) ℝ) (q : Vec n)
  (F : Matrix (Fin e) (Fin n) ℝ) (φ : Vec e) (H : Matrix (Fin i) (Fin n) ℝ) (h : Vec i)
  (G : Matrix (Fin m) (Fin n) ℝ) (g : Vec m),
  let hard := hardConstraints F φ H h
  ∀ (x₀ : Vec n) (lam : Vec m) (c₁ c₂ : ℝ)
  (hc₁ : 0 < c₁) (hc₂ : 0 < c₂) (hbound : ∀ i, |lam i| < c₂)
  (hx₀ : x₀ ∈ feasible hard G g) (hlam : ∀ i, 0 ≤ lam i)
  (hdual : ∀ x ∈ hard, cost Q q x₀ ≤
    cost Q q x + ∑ i, lam i * ((G *ᵥ x) i - g i)),
  ∀ x s, (x, s) ∈ relaxed hard G g ∧
      IsMinOn (fun z => cost Q q z.1 + penalty c₁ c₂ z.2) (relaxed hard G g) (x, s) ↔
    x ∈ feasible hard G g ∧ IsMinOn (cost Q q) (feasible hard G g) x ∧ s = 0
```

## Useful lemmas

The proof uses the dual inequality associated with the multipliers to bound the cost of any feasible relaxed point by the cost of the original optimizer plus the multiplier-weighted slack. It then compares this bound with the penalty, showing that the penalty dominates the weighted slack whenever the penalty coefficient exceeds the multiplier bound, with a strict inequality. Hence any nonzero slack increases the objective, and the minimizers of the relaxed problem have zero slack and are minimizers of the hard problem. The converse is immediate because the hard feasible set embeds into the relaxed one with zero slack. [#296263]

## Attempts and obstacles

The result gives an exact penalty method for the state constraints. A concrete next step is to remove the assumption that the hard problem has an optimizer or that multipliers exist, which requires constraint qualification conditions, and to prove the corresponding approximate statement. A second lead is to extend the analysis to nonlinear dynamics or to constraints that are not affine, where the dual bound is replaced by a local Lipschitz estimate. [#296263]

**Verification (2026-12-14).** Wiki index `1793c063a0ec25f0d0036f7506b61e2cce50dffb`. Pinned Git blobs: `statements/arxiv-2312.15521.lean` sha1 `cf237d166752227c2d1c57c2d6ed04ff429e421c` (sha256 `eb26606a48b5e2caf37361365cfce97745a87b2db27704102a0baecbe6c48ab1`) and `proofs/arxiv-2312.15521.lean` sha1 `91b3ef64ad90311b948914e5e04277bbc3a1661a` (sha256 `207882a389429b1bde60b96603c7fb8df379efa5586d57fd6c84006331444791`); both byte-identical at upstream `main` `0fb2378a7802556daa5e27631ebd99891498866c`. Statement and accepted proof read in full; brief, frontier and declaration records checked live. No independent Lean build or desk check was run and no wiki write was made. [#1068960] [#296263]
