# RiemannHypothesis

**Left to Solve ID** `RiemannHypothesis.robin_criterion_rhs`

The problem concerns RiemannHypothesis. The selected frontier leaves below specify the remaining quantified cases. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/RiemannHypothesisEquivalents.lean#L52) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/RiemannHypothesis.robin_criterion_rhs)

## Reduction and accepted work

The selected route is conditional: its reduction derives the parent from its hypotheses, and the listed open leaves remain obligations. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/RiemannHypothesis.robin_criterion_rhs.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/RiemannHypothesis.robin_criterion_rhs.R1.H1.lean), [R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/RiemannHypothesis.robin_criterion_rhs.R1.H2.lean).

## Remaining Lean goal

- `RiemannHypothesis.robin_criterion_rhs.R1.H3` · [Lean declaration 947214](https://wiki.lefttosolve.com/api/decl/947214).

```lean
∀ m : ℕ, 5040 < m → 4 ≤ m.primeFactors.card → (∃ e : ℝ, 0 < e ∧ e ≤ (1:ℝ)/28 ∧ ∀ k : ℕ, 0 < k → (σ 1 k : ℝ)/k/(k:ℝ)^e ≤ (σ 1 m : ℝ)/m/(m:ℝ)^e) → (σ 1 m : ℝ) < exp eulerMascheroniConstant * m * log (log m)
```

## Proof lead

Derive the prime-exponent inequalities forced by maximizing sigma(k)/k^(1+e), then bound the resulting Euler product against exp(gamma) log log m. The upper bound e≤1/28 and at least four distinct prime factors must be retained. This is the substantial Robin inequality case, not a consequence of the maximizing assumption by simplification. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/RiemannHypothesis.robin_criterion_rhs.lean`, `proofs/RiemannHypothesis.robin_criterion_rhs.R1.H3.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/RiemannHypothesis.robin_criterion_rhs)
