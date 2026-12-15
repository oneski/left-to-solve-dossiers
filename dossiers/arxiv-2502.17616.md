# Vacuity of the smooth Jordan arc uniformization assumptions in weighted extremal polynomial asymptotics

**Left to Solve ID** `arxiv-2502.17616` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2502.17616) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/21f6cc9441aa428069509c7f500b030f78fd7354/statements/arxiv-2502.17616.lean#L79-L89)

## Summary

The file formalizes a conjecture on asymptotic weighted extremal polynomials on smooth Jordan arcs through a disk uniformization chart: it defines smooth Jordan arcs by a regular Holder continuously differentiable parametrization, the extremal weighted Chebyshev norm over polynomials normalized at a point, the disk Poisson angle measure, a uniformization map from the disk onto the inverted complement of the arc plus zero, Hardy trace functions and their reciprocal diagonal kernel, an entropy integral, and states convergence of normalized extremal values to the product of entropy and reciprocal kernel. The accepted proof establishes the implication by deriving a contradiction from the uniformization and arc hypotheses. [#1070591]

## Reduction tree

The root [`OMA.S_arxiv_2502_17616.main`](https://github.com/lefttosolve2/open-math-agents/blob/21f6cc9441aa428069509c7f500b030f78fd7354/statements/arxiv-2502.17616.lean#L79-L89) is proved directly by the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/21f6cc9441aa428069509c7f500b030f78fd7354/proofs/arxiv-2502.17616.lean#L6-L65); there are no reduction files or intermediate leaves. [#1070591] [#300868]

## Open hypotheses

None. The exact root proposition is proved. [#1070591] [#300868]

```lean
∀ (K : Set ℂ), IsSmoothJordanArc K →
  ∀ a ∈ K, ∀ f : ℂ → ℂ, IsUniformization K a f →
    ∀ w ∈ disk, ∀ ρ : ℂ → ℝ, UpperSemicontinuousOn ρ K →
      (∀ z ∈ K, 0 ≤ ρ z) →
      let z₀ := if w = 0 then none else some (a + (f w)⁻¹)
      let c := if w = 0 then ‖deriv f 0‖⁻¹ else ‖w‖
      let b := boundaryPoint a f
      Tendsto (fun n => extremalValue K ρ z₀ n / c ^ n)
        atTop (𝓝 (entropy b ρ w * reciprocalKernel b w))
```

## Useful lemmas

The proof bounds the derivative of the arc parametrization uniformly using Holder continuity, deduces a Lipschitz bound on the parametrization, and hence shows the arc has Hausdorff dimension at most one. Since any neighborhood of a point of the arc in the complex plane has Hausdorff dimension two, the arc cannot contain a ball around the point a. Therefore some point z outside the arc lies arbitrarily close to a. The image of z under inversion around a belongs to the target of the uniformization, so surjectivity produces a disk point mapping to that inverse, whose norm is bounded uniformly by continuity on the closed disk. Choosing z close enough to a makes the inverse norm exceed that bound, a contradiction. [#300868]

## Attempts and obstacles

A concrete next step is to correct the uniformization definition so its domain is the exterior of the arc or an appropriate unbounded chart rather than the bounded disk, and then prove the weighted extremal asymptotic theorem under consistent hypotheses. The file establishes only that the current hypotheses are inconsistent, proving the implication vacuously; the intended analytic convergence is not verified under satisfiable assumptions. [#300868]

**Verification (2026-12-14).** Wiki index `21f6cc9441aa428069509c7f500b030f78fd7354`. Pinned Git blobs: `statements/arxiv-2502.17616.lean` sha1 `760aaadc440878723ef6c435e4ff41ccb106db35` (sha256 `1d639f14c9fbd6aa72210c56f819f5f6944a72045145797d3c9f28e0f7a6e5c1`) and `proofs/arxiv-2502.17616.lean` sha1 `2cafe62c3290cd2fca09f51fcd573837ce6e2805` (sha256 `974b30a85d59b1988d668ad038a971d3c3b1caa5eb9aecdea2b8e9e6055ed631`); both byte-identical at upstream `main` `184a007fdf88652456d6dab32b84fd27057139fd`. Statement and accepted proof read in full; brief, frontier and declaration records checked live. No independent Lean build or desk check was run and no wiki write was made. [#1070591] [#300868]
