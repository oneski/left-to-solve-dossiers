# Riemann Hypothesis and its generalizations

**Left to Solve ID** `ERH.extended_riemann_hypothesis`

## Summary

The root is the extended Riemann hypothesis for Dedekind zeta functions of arbitrary number fields.

Formal target `ERH.extended_riemann_hypothesis`. [Pinned catalog Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Millennium/RiemannHypothesis.lean#L124)

The root is imported by the checked reduction, which identifies the external declaration with `type_of%`. [#900320] [Pinned Lean reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/ERH.extended_riemann_hypothesis.R1.lean#L97-L110) [Wiki problem](https://wiki.lefttosolve.com/api/problem/ERH.extended_riemann_hypothesis)

## Reduction tree

- `ERH.extended_riemann_hypothesis.R1` gives the conditional theorem `OMA.R_ERH_extended_riemann_hypothesis_R1.main`. [#900320] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/ERH.extended_riemann_hypothesis.R1.lean#L97-L110)

  - The accepted solution supplies the input `ERH.extended_riemann_hypothesis.R1.H1`. [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/ERH.extended_riemann_hypothesis.R1.H1.lean#L2866)

  - The selected route reduces `ERH.extended_riemann_hypothesis.R1.H2` further. [#900316]

- `ERH.extended_riemann_hypothesis.R1.H2.R1` gives the conditional theorem `OMA.R_ERH_extended_riemann_hypothesis_R1_H2_R1.main`. [#900285] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/ERH.extended_riemann_hypothesis.R1.H2.R1.lean#L145-L150)

  - The accepted solution supplies the input `ERH.extended_riemann_hypothesis.R1.H2.R1.H1`. [#21492] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/ERH.extended_riemann_hypothesis.R1.H2.R1.H1.lean#L236-L238)

  - The selected route reduces `ERH.extended_riemann_hypothesis.R1.H2.R1.H2` further. [#900281]

- `ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1` gives the conditional theorem `OMA.R_ERH_extended_riemann_hypothesis_R1_H2_R1_H2_R1.main`. [#900279] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.lean#L90-L92)

  - The accepted solution supplies the input `ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H1`. [#21497] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H1.lean#L72-L98)

  - The selected route reduces `ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2` further. [#900276]

- `ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1` gives the conditional theorem `OMA.R_ERH_extended_riemann_hypothesis_R1_H2_R1_H2_R1_H2_R1.main`. [#900274] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1.lean#L142-L190)

  - The accepted solution supplies the input `ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1.H1`. [#21516] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1.H1.lean#L182-L200)

  - The selected route reduces `ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1.H2` further. [#900273]

- `ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1.H2.R1` gives the conditional theorem `OMA.R_ERH_extended_riemann_hypothesis_R1_H2_R1_H2_R1_H2_R1_H2_R1.main`. [#900268] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1.H2.R1.lean#L39-L69)

  - The accepted solution supplies the input `ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1.H2.R1.H1`. [#21518] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1.H2.R1.H1.lean#L66-L87)

  - Input `ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1.H2.R1.H2` stays open on this route. [#900267]

## Open hypotheses

- `ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1.H2.R1.H2` requests `OMA.R_ERH_extended_riemann_hypothesis_R1_H2_R1_H2_R1_H2_R1_H2_R1.H2`. [#900267] [Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1.H2.R1.lean#L28-L37)

```lean
∀ (K : Type) [Field K] [NumberField K], let P := {I : Ideal (𝓞 K) // I.IsPrime ∧ I ≠ ⊥} let N (S : Finset P) : ℕ := ∏ p ∈ S, Ideal.absNorm p.1 let a (n : ℕ) : ℂ := ∑' S : N ⁻¹' {n}, (-1 : ℂ) ^ S.1.card let c (n : ℕ) : ℂ := (Nat.card {I : Ideal (𝓞 K) // Ideal.absNorm I = n} : ℂ) ∀ r : ℝ, 1 / 2 < r → r < 1 → (fun m : ℕ => ∑ x ∈ Icc 1 m, ∑ y ∈ Icc 1 m, a x * a y * ∑ d ∈ Icc 1 (m ^ 2 / (x * y)), c d) =O[atTop] fun m : ℕ => ((m ^ 2 : ℕ) : ℝ) ^ r
```

## Useful lemmas

- The exact discharge of `ERH.extended_riemann_hypothesis.R1.H1` fixes one input of the conditional chain. [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/ERH.extended_riemann_hypothesis.R1.H1.lean#L2866)

- The exact discharge of `ERH.extended_riemann_hypothesis.R1.H2.R1.H1` fixes one input of the conditional chain. [#21492] [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/ERH.extended_riemann_hypothesis.R1.H2.R1.H1.lean#L236-L238)

- The exact discharge of `ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H1` fixes one input of the conditional chain. [#21497] [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H1.lean#L72-L98)

- The exact discharge of `ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1.H1` fixes one input of the conditional chain. [#21516] [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1.H1.lean#L182-L200)

- The exact discharge of `ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1.H2.R1.H1` fixes one input of the conditional chain. [#21518] [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1.H2.R1.H1.lean#L66-L87)

### Proof lead

Unverified. The remaining convergence assertion involves a double sum over truncated norm coefficients. Identify a uniform estimate for the off-diagonal part in the stated half-strip and separately control its truncation as the cutoff tends to infinity. A finite Dirichlet convolution identity alone gives neither estimate.

## Attempts and obstacles

### `ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1.H2.R1.H2`

[Indexed attempts](https://wiki.lefttosolve.com/api/failures?target=ERH.extended_riemann_hypothesis.R1.H2.R1.H2.R1.H2.R1.H2.R1.H2)

- Report `146c77193478e95e3a54ab9c` (missing lemma). Pass to a normal closure and transfer a reciprocal germ using the holomorphic relative zeta quotient. For the quotient, apply the cyclic character decomposition to inertia-averaged logarithmic Euler coefficients. The coefficient identity handles ramified as well as unramified factors, but the target still needs the analytic identifications and cyclic Hecke continuations for the quotient, and right-half-plane reciprocal continuation for arbitrary normal fields.

- Report `cc4a40bbbf8472d7482f2628` (counterexample). Test whether analytic continuation of the reciprocal series and pointwise bounded coefficients could replace a separate vertical-growth estimate in the sharp inversion. For a generic Dirichlet series these inputs are insufficient. Put a positive block of width 8^k at 16^k and a negative block of the same width immediately after it. The continued series converges locally uniformly on Re(s)1/2 by a mean-value estimate on paired terms, but the midpoint partial sums…

- Report `b1222d15c36d3255bbc7abc8` (gap). Expand the dyadic second moment of the linear Riesz mean into its diagonal and signed correlations, then split by the difference of the two integer norms. The small differences can be bounded by the number of shifts times the diagonal scale. Taking absolute values over all larger differences loses an extra factor of the block length. I found no bound for their signed aggregate for ideal Möbius coefficients.

### Verification

Checked 2026-12-10 against wiki index `c3af89f11f062f6a645ce4b08a52d443f2152a0e` and upstream main `1e2f374e81efaeaf1333d1f4bf627ff3f37977ff`. The tree comparison included the exact root and selected leaf proof paths. The linked Lean declarations are pinned.
