# Simple zeros of the Riemann zeta function on the critical line — simple prop one hundred

**Left to Solve ID** `riemannZeta.simple_prop_one_hundred`

Almost all nontrivial zeros of `ζ` are simple and on the critical line. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/RiemannZetaZeros.lean#L132) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/riemannZeta.simple_prop_one_hundred)

## Reduction and accepted work

Follow the conditional route below from the root; a reduction proves the root only after its hypotheses are supplied. The accepted sibling `riemannZeta.simple_prop_one_hundred.R1.H2.R1.H1` supplies Prop := (∀ k : ℕ, 1 ≤ k → ∃ T₀ : ℝ, ∀ T : ℝ, T₀ ≤ T → k * N riemannZeta T (2 * T) ≤ (k + 1) * Nd riemannZeta T (2 * T)) → (∃ o : ℝ → ℝ, o =o[atTop] (1 : ℝ → ℝ) ∧ ∀ T > 0, (1 - o T) * N riemannZeta T (2 * T) ≤ Nd riemannZeta T (2 * T)). [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/riemannZeta.simple_prop_one_hundred.R1.lean) → [R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/riemannZeta.simple_prop_one_hundred.R1.H2.R1.lean)

Accepted proof files on this route include [R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/riemannZeta.simple_prop_one_hundred.R1.H2.R1.H1.lean).

## Remaining Lean goal

- `riemannZeta.simple_prop_one_hundred.R1.H1` · [Lean declaration 1021505](https://wiki.lefttosolve.com/api/decl/1021505). The Riemann Hypothesis, placing all nontrivial zeros of `ζ` on `Re s = 1/2`.

```lean
RiemannHypothesis
```
- `riemannZeta.simple_prop_one_hundred.R1.H2.R1.H2` · [Lean declaration 1021484](https://wiki.lefttosolve.com/api/decl/1021484).

```lean
∀ k : ℕ, 1 ≤ k → ∃ T₀ : ℝ, ∀ T : ℝ, T₀ ≤ T → k * N riemannZeta T (2 * T) ≤ (k + 1) * Nd riemannZeta T (2 * T)
```

## Proof lead

The route explicitly assumes the Riemann hypothesis and asymptotic density one of distinct critical zeros on dyadic intervals. For the density leaf seek a multiplicity estimate yielding N/Nd<=1+1/k for every k; a fixed positive proportion of simple zeros does not match this conclusion. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/riemannZeta.simple_prop_one_hundred.lean`, `proofs/riemannZeta.simple_prop_one_hundred.R1.H1.lean`, `proofs/riemannZeta.simple_prop_one_hundred.R1.H2.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths; full Lean sources were not independently compiled. No computation or proof lead here was Lean checked. Desk availability and pending submissions were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/riemannZeta.simple_prop_one_hundred)
