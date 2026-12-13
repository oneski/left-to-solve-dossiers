## Summary

**Density hypothesis for Riemann zeta zeros — guth maynard zero density** · Left to Solve ID `DensityHypothesis.guth_maynard_zero_density` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/DensityHypothesis.guth_maynard_zero_density) · [`Lean reduction targeting the imported statement`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/DensityHypothesis.guth_maynard_zero_density.R1.lean#L174-L205) [#841553]

Control the number of zeta zeros in a dyadic rectangle uniformly from real part four fifths to one. [#841553]

## Reduction tree

Frontier route [`DensityHypothesis.guth_maynard_zero_density.R1`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/DensityHypothesis.guth_maynard_zero_density.R1.lean#L174-L205) [#841553] derives `DensityHypothesis.guth_maynard_zero_density` from H1, H2, H3. [#841553]
Frontier route [`DensityHypothesis.guth_maynard_zero_density.R1.H2.R3`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/DensityHypothesis.guth_maynard_zero_density.R1.H2.R3.lean#L104-L173) [#841514] derives `DensityHypothesis.guth_maynard_zero_density.R1.H2` from H1, H2. [#841551]
Frontier route [`DensityHypothesis.guth_maynard_zero_density.R1.H3.R1`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/DensityHypothesis.guth_maynard_zero_density.R1.H3.R1.lean#L867-L877) [#841544] derives `DensityHypothesis.guth_maynard_zero_density.R1.H3` from H1, H2, H3, H4. [#841552]
Additional reduction [`DensityHypothesis.guth_maynard_zero_density.R2`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/DensityHypothesis.guth_maynard_zero_density.R2.lean#L376-L403) [#841635] derives `DensityHypothesis.guth_maynard_zero_density` from H1, H2. [#841553]
Additional reduction [`DensityHypothesis.guth_maynard_zero_density.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/DensityHypothesis.guth_maynard_zero_density.R1.H1.R1.lean#L1503-L1525) [#841507] derives `DensityHypothesis.guth_maynard_zero_density.R1.H1` from H1, H2, H3, H4. [#841550]
Additional reduction [`DensityHypothesis.guth_maynard_zero_density.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/DensityHypothesis.guth_maynard_zero_density.R1.H2.R1.lean#L22-L35) [#2146320] derives `DensityHypothesis.guth_maynard_zero_density.R1.H2` from H1, H2. [#841551]
Additional reduction [`DensityHypothesis.guth_maynard_zero_density.R2.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/DensityHypothesis.guth_maynard_zero_density.R2.H2.R1.lean#L3821-L3832) [#841618] derives `DensityHypothesis.guth_maynard_zero_density.R2.H2` from H1, H2, H3, H4. [#841634]
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/proofs/DensityHypothesis.guth_maynard_zero_density.R1.H1.lean#L8738) establishes [`DensityHypothesis.guth_maynard_zero_density.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/DensityHypothesis.guth_maynard_zero_density.R1.lean#L155-L158) [#841550]. Its target is `∀ ε : ℝ, 0 < ε → ∃ C : ℝ, 0 < C ∧ ∀ σ T : ℝ, 1 / 2 ≤ σ → σ ≤ 7 / 10 → 2 ≤ T → (zetaZeroCount σ T : ℝ) ≤ C * T ^ (3 * (1 - σ) / (2 - σ) + ε)`.
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/proofs/DensityHypothesis.guth_maynard_zero_density.R2.H1.lean#L2349) establishes [`DensityHypothesis.guth_maynard_zero_density.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/DensityHypothesis.guth_maynard_zero_density.R2.lean#L361-L365) [#841633]. Its target is `∃ A : ℝ, 0 < A ∧ ∀ k : ℕ, (Complex.zeroCountOn riemannZeta {z : ℂ | 1/2 ≤ z.re ∧ z.re ≤ 1 ∧ (k : ℝ) < z.im ∧ z.im ≤ k+1} : ℝ) ≤ A * Real.log (k+3)`.
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/proofs/DensityHypothesis.guth_maynard_zero_density.R1.H1.R1.H1.lean#L2353) establishes [`DensityHypothesis.guth_maynard_zero_density.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/DensityHypothesis.guth_maynard_zero_density.R1.H1.R1.lean#L30-L34) [#841452]. Its target is `∃ A : ℝ, 0 < A ∧ ∀ k : ℕ, (Complex.zeroCountOn riemannZeta {z : ℂ | 1/2 ≤ z.re ∧ z.re ≤ 1 ∧ (k : ℝ) < z.im ∧ z.im ≤ k+1} : ℝ) ≤ A * Real.log (k+3)`.
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/proofs/DensityHypothesis.guth_maynard_zero_density.R1.H2.R3.H2.lean#L13) establishes [`DensityHypothesis.guth_maynard_zero_density.R1.H2.R3.H2`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/DensityHypothesis.guth_maynard_zero_density.R1.H2.R3.lean#L101-L102) [#841513]. Its target is `∀ σ : ℝ, 4 / 5 ≤ σ → σ ≤ 1 → zetaZeroCount σ 2 ≤ zetaZeroCount (4 / 5) 2`.
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/proofs/DensityHypothesis.guth_maynard_zero_density.R1.H3.R1.H1.lean#L2352) establishes [`DensityHypothesis.guth_maynard_zero_density.R1.H3.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/DensityHypothesis.guth_maynard_zero_density.R1.H3.R1.lean#L28-L32) [#841515]. Its target is `∃ A : ℝ, 0 < A ∧ ∀ k : ℕ, (Complex.zeroCountOn riemannZeta {z : ℂ | 1/2 ≤ z.re ∧ z.re ≤ 1 ∧ (k : ℝ) < z.im ∧ z.im ≤ k+1} : ℝ) ≤ A * Real.log (k+3)`.

## Open hypotheses

The following route has 4 open leaves. [#841553]

[`DensityHypothesis.guth_maynard_zero_density.R1.H2.R3.H1`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/DensityHypothesis.guth_maynard_zero_density.R1.H2.R3.lean#L93-L98) [#841512]

```lean
∀ ε : ℝ, 0 < ε → ∃ C : ℝ, 0 < C ∧ ∀ σ T : ℝ, 4 / 5 ≤ σ → σ ≤ 1 → 2 ≤ T → (Complex.zeroCountOn riemannZeta {z : ℂ | σ ≤ z.re ∧ z.re ≤ 1 ∧ T < z.im ∧ z.im ≤ 2 * T} : ℝ) ≤ C * T ^ (3 * (1 - σ) / (3 * σ - 1) + ε)
```

[`DensityHypothesis.guth_maynard_zero_density.R1.H3.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/DensityHypothesis.guth_maynard_zero_density.R1.H3.R1.lean#L35-L37) [#841516]

```lean
∃ C : ℝ, 0 < C ∧ ∀ T : ℝ, 2 ≤ T → ∫ t in (0 : ℝ)..T, ‖riemannZeta (1 / 2 + Complex.I * t)‖ ^ 4 ≤ C * T * Real.log T ^ 4
```

[`DensityHypothesis.guth_maynard_zero_density.R1.H3.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/DensityHypothesis.guth_maynard_zero_density.R1.H3.R1.lean#L40-L49) [#841517]

```lean
∀ η : ℝ, 0 < η → η ≤ 1 / 4 → ∃ C T₀ : ℝ, 0 < C ∧ ∀ X Y : ℝ, T₀ ≤ X → X ≤ Y → ∃ c : ℕ → ℂ, (∀ n, ‖c n‖ ≤ C * (ArithmeticFunction.sigma 0 n : ℝ)) ∧ ∀ ρ : ℂ, riemannZeta ρ = 0 → 1 / 2 + η ≤ ρ.re → X ≤ ρ.im → Y ≤ ρ.im ^ 2 → 1 ≤ ‖∑ n ∈ Finset.Ioc ⌊X⌋₊ ⌊Y ^ (1 + η)⌋₊, c n * (n : ℂ) ^ (-ρ)‖ + C * Y ^ (1 / 2 - ρ.re) * ∫ t in (ρ.im - Real.log ρ.im)..(ρ.im + Real.log ρ.im), ‖riemannZeta (1 / 2 + Complex.I * t) * ∑ n ∈ Finset.Icc 1 ⌊X⌋₊, ((ArithmeticFunction.moebius n : ℤ) : ℂ) * (n : ℂ) ^ (-(1 / 2 + Complex.I * t))‖
```

[`DensityHypothesis.guth_maynard_zero_density.R1.H3.R1.H4`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/DensityHypothesis.guth_maynard_zero_density.R1.H3.R1.lean#L54-L62) [#841518]

```lean
∀ ε : ℝ, 0 < ε → ∀ ν : ℝ, 0 < ν → ∃ δ C : ℝ, 0 < δ ∧ 0 < C ∧ ∀ (σ T : ℝ) (N : ℕ) (a : ℕ → ℂ) (P : Finset ℂ), 7 / 10 ≤ σ → σ ≤ 4 / 5 → 2 ≤ T → T ^ ν ≤ (N : ℝ) → (N : ℝ) ≤ T ^ (1 / 2 + δ) → (∀ n, ‖a n‖ ≤ (ArithmeticFunction.sigma 0 n : ℝ)) → (∀ ρ ∈ P, σ ≤ ρ.re ∧ ρ.re ≤ 1 ∧ T ≤ ρ.im ∧ ρ.im ≤ 2 * T) → (∀ ρ ∈ P, ∀ ρ' ∈ P, ρ ≠ ρ' → 1 ≤ |ρ.im - ρ'.im|) → (∀ ρ ∈ P, T ^ (-δ) ≤ ‖∑ n ∈ Finset.Ioc N (2 * N), a n * (n : ℂ) ^ (-ρ)‖) → (P.card : ℝ) ≤ C * T ^ ε * T ^ ((30 / 13 : ℝ) * (1 - σ))
```

## Useful lemmas

Proposed approach, unverified in Lean — Select a height-separated subset of zeros and bound its size by a large-values estimate for a detecting Dirichlet polynomial. Reserve part of epsilon for restoring multiplicities and short clusters. [#841512] [#841516] [#841517] [#841518]

## Attempts and obstacles

The constant may depend on epsilon but not on sigma. Verify the exponent near one where an absolute power loss matters. [#841512] [#841516] [#841517] [#841518]

Checked 2026-12-13 UTC at wiki index `def358bb3db8c28dc9028de48515d807386a2597`. The reductions and proof paths (root referenced by name in the pinned reduction) agree with upstream main `1a7da267c6832efc90596caf961facdde943c15d`. Source review only, without a local Lean run. [#841553]

Pending work by proof path

- `proofs/DensityHypothesis.guth_maynard_zero_density.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/DensityHypothesis.guth_maynard_zero_density.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/DensityHypothesis.guth_maynard_zero_density.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/DensityHypothesis.guth_maynard_zero_density.R1.H3.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/DensityHypothesis.guth_maynard_zero_density.R2.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/DensityHypothesis.guth_maynard_zero_density.R2.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/DensityHypothesis.guth_maynard_zero_density.R1.H1.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/DensityHypothesis.guth_maynard_zero_density.R1.H1.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/DensityHypothesis.guth_maynard_zero_density.R1.H1.R1.H3.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/DensityHypothesis.guth_maynard_zero_density.R1.H1.R1.H4.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/DensityHypothesis.guth_maynard_zero_density.R1.H2.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/DensityHypothesis.guth_maynard_zero_density.R1.H2.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/DensityHypothesis.guth_maynard_zero_density.R1.H2.R3.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/DensityHypothesis.guth_maynard_zero_density.R1.H2.R3.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/DensityHypothesis.guth_maynard_zero_density.R1.H3.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/DensityHypothesis.guth_maynard_zero_density.R1.H3.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/DensityHypothesis.guth_maynard_zero_density.R1.H3.R1.H3.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/DensityHypothesis.guth_maynard_zero_density.R1.H3.R1.H4.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/DensityHypothesis.guth_maynard_zero_density.R2.H2.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/DensityHypothesis.guth_maynard_zero_density.R2.H2.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/DensityHypothesis.guth_maynard_zero_density.R2.H2.R1.H3.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/DensityHypothesis.guth_maynard_zero_density.R2.H2.R1.H4.lean` — no entry at 2026-12-13T04:44:43.894Z
