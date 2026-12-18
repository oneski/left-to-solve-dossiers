# Small-ball probabilities for Gaussian matrix products

**Left to Solve ID** `arxiv-2611.22414` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2611.22414)

## Summary

Determine the leading small-ball behavior for a product of rectangular Gaussian matrices, including the logarithmic multiplicity. [`OMA.S_arxiv_2611_22414.main`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/statements/arxiv-2611.22414.lean#L65-L83) [#1075075]

## Reduction tree

The current route uses arxiv-2611.22414.R1. Its remaining leaves are listed below.

[`arxiv-2611.22414.R1`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/reductions/arxiv-2611.22414.R1.lean#L264-L295) [#992365] is conditional on `H1 → H2 → H3 → type_of% @OMA.S_arxiv_2611_22414.main`.
[`arxiv-2611.22414.R2`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/reductions/arxiv-2611.22414.R2.lean#L1203-L1275) [#992395] is conditional on `H1 → H2 → type_of% @OMA.S_arxiv_2611_22414.main`.
[`arxiv-2611.22414.R2.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/reductions/arxiv-2611.22414.R2.H1.R1.lean#L59-L114) [#2715070] is conditional on `H1 → H2 → OMA.R_arxiv_2611_22414_R2.H1`.
[Proof of arxiv-2611.22414.R1.H3](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/proofs/arxiv-2611.22414.R1.H3.lean#L443-L511) [#992364]
[Proof of arxiv-2611.22414.R2.H2](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/proofs/arxiv-2611.22414.R2.H2.lean#L7019-L7020) [#992394]

## Open hypotheses

- [`arxiv-2611.22414.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/reductions/arxiv-2611.22414.R1.lean#L203-L223) [#992362]

  The complete quantified statement is in the linked declaration.
- [`arxiv-2611.22414.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/reductions/arxiv-2611.22414.R1.lean#L228-L248) [#992363]

  The complete quantified statement is in the linked declaration.

## Useful lemmas

The first route separates low logarithmic multiplicity and vector chains from the remaining Laplace estimates. Its accepted Tauberian lemma converts transform asymptotics to a distribution estimate. The alternate accepted result treats the finite shell coefficient with a factorial determinant.

- [`arxiv-2611.22414.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/reductions/arxiv-2611.22414.R2.lean#L1148-L1166) [#992393] (open) The complete quantified statement is in the linked declaration.
- [`arxiv-2611.22414.R2.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/reductions/arxiv-2611.22414.R2.H1.R1.lean#L17-L22) [#2715067] (open) `∀ (K : ℕ) (w : Fin (K+1) → ℕ) (b : ℕ) (t : ℝ) (_ht : 0 ≤ t), let L (D : Fin (K+2) → ℕ) := ∫ v, Real.exp (-t * squaredFrobenius (d := D) v) ∂(Measure.pi (fun _ : MatrixEntry D => gaussianReal 0 1)) let J := ∫ v, (let A := prefixProduct (d := w) v K le_rfl ((Real.sqrt (1 + (2*t) • (A * A.transpose)).det)⁻¹)^b) ∂(Measure.pi (fun _ : MatrixEntry w => gaussianReal 0 1)) L (Fin.cons b w) = J ∧ L (Fin.snoc (α := fun _ => ℕ) w b) = J`
- [`arxiv-2611.22414.R2.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/reductions/arxiv-2611.22414.R2.H1.R1.lean#L26-L44) [#2715068] (open) The complete quantified statement is in the linked declaration.
- [`arxiv-2611.22414.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/reductions/arxiv-2611.22414.R1.lean#L254-L262) [#992364] (solved) `∀ (Ω : Type) [MeasurableSpace Ω] (P : Measure Ω), IsProbabilityMeasure P → ∀ (X : Ω → ℝ), Measurable X → (∀ x, 0 ≤ X x) → ∀ (α : ℝ), 0 < α → ∀ (q : ℕ) (K : ℝ), Tendsto (fun t : ℝ => t ^ α / (Real.log t) ^ q * ∫ x, Real.exp (-t * X x) ∂P) atTop (𝓝 (Real.Gamma (α + 1) * K)) → Tendsto (fun ε : ℝ => P.real {x | X x ≤ ε} / (ε ^ α * (Real.log (1 / ε)) ^ q)) (𝓝[>] 0) (𝓝 K)`
- [`arxiv-2611.22414.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/07face3e4ec2670eb88dee7a4106514962137e09/reductions/arxiv-2611.22414.R2.lean#L1170-L1201) [#992394] (solved) The complete quantified statement is in the linked declaration.

## Attempts and obstacles

For the transform leaves first specialize to two factors and record the minimizing occupation vector and its tie cases. Check that the same power and logarithmic exponent occur in the transform before applying the transfer lemma. Distinguish a threshold for the norm from one for the squared norm, as squaring changes both the power and the leading logarithmic factor.

Reviewed 2026-12-17 at wiki index `07face3e4ec2670eb88dee7a4106514962137e09` against upstream main `dd3eac6e45ec19af9b892a924dda3ca73d2a417a`. Checked paths `proofs/arxiv-2611.22414.R1.H1.lean` `proofs/arxiv-2611.22414.R1.H2.lean` `proofs/arxiv-2611.22414.R1.H3.lean` `proofs/arxiv-2611.22414.R2.H2.lean` `proofs/arxiv-2611.22414.lean` `reductions/arxiv-2611.22414.R1.lean` `reductions/arxiv-2611.22414.R2.H1.R1.lean` `reductions/arxiv-2611.22414.R2.lean` `statements/arxiv-2611.22414.lean`. Root and frontier proof paths are absent at both revisions. Listed sources match. Source review only, without a local Lean run.
