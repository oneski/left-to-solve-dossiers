## Summary

**Pathwise uniqueness for the two-dimensional stochastic Gierer–Meinhardt morphogenesis system**

**Left to Solve ID** `arxiv-2103.05400`

What is stated: Hausenblas and Panda (arXiv:2103.05400v2, Sections 1.3, 2, 3, and 5) study the stochastic activator-inhibitor Gierer–Meinhardt reaction-diffusion system modeling biological morphogenesis on a bounded domain `𝒪 ⊂ ℝ^d` (`d ∈ {1, 2}`) with homogeneous Neumann boundary conditions and linear multiplicative infinite-dimensional `Q`-Wiener noise (written in Itô form after the Stratonovich correction in Section 3): `du(t) = [r_u Δu(t) + κ_u u(t)² / v(t) - (μ_u - (1/2) σ_u² q₁(x)) u(t)] dt + σ_u u(t) dW₁(t)`, `dv(t) = [r_v Δv(t) + κ_v u(t)² - (μ_v - (1/2) σ_v² q₂(x)) v(t)] dt + σ_v v(t) dW₂(t)`, where `W_j(t, x) = ∑_{k ∈ ℕ × ℕ} β_k^j(t) (1 + λ_k)^{-γ_j / 2} e_k(x)` (`γ_j > 2`) are tw…

Root statement (truncated): `∀ {Ω : Type} [MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ] (T r_u r_v κ_u κ_v μ_u μ_v σ_u σ_v γ₁ γ₂ ρ : ℝ) (β₁ β₂ : (ℕ × ℕ) → ℝ → Ω → ℝ) (u₀ v₀ : ℝ × ℝ → ℝ) (u₁ v₁ u₂ v₂ : ℝ → Ω → ℝ × ℝ → ℝ), 0 < T → 0 < r_u → 0 < r_v → 0 < κ_u → 0 < κ_v → 0 < μ_u → 0 < μ_v → 0 < …`

The indexed root declaration is open. [#1294176]
[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/statements/arxiv-2103.05400.lean#L147-L168) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2103.05400)

## Reduction tree

The frontier response lists no intermediate `via` nodes. The open leaves below are the recorded route.

## Open hypotheses

Open leaves on the cheapest frontier path (1). `ready` is the wiki reuse flag, not a checked proof.

- `arxiv-2103.05400` · `OMA.S_arxiv_2103_05400.main` · [#1294176] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/statements/arxiv-2103.05400.lean#L147-L168)
  File `statements/arxiv-2103.05400.lean`.
  Statement (truncated): `∀ {Ω : Type} [MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ] (T r_u r_v κ_u κ_v μ_u μ_v σ_u σ_v γ₁ γ₂ ρ : ℝ) (β₁ β₂ : (ℕ × ℕ) → ℝ → Ω → ℝ) (u₀ v₀ : ℝ × ℝ → ℝ) (u₁ v₁ u₂ v₂ : ℝ → Ω → ℝ × ℝ → ℝ), 0 < T → 0 < r_u → 0 < r_v → 0 < κ_u → 0 < κ_v → 0 < μ_u → 0 < μ_v → 0 < …`

## Useful lemmas

The fetched declaration pages contain no proved lemma outside the statement file.

## Attempts and obstacles

The failure index for target `arxiv-2103.05400` returned no reports.
`arxiv-2103.05400` has ready=false. No reuse proof was compared.

Next step, conditional on the indexed frontier and not Lean-checked here: prove the open leaves exactly as stated. The reduction theorems on the route then discharge their targets from those hypotheses. The root statement stays open until every leaf on a closing route is proved.

### Original verification

Verified 2026-12-09. Wiki index commit `2833412018b05ee918168e6fb62de938663c18a3`; upstream commit from `/api/info` is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Root proof path `proofs/arxiv-2103.05400.lean` is not in the indexed file list. Leaf proof paths checked: proofs/arxiv-2103.05400.lean; present: none. The dossier endpoint returned no public dossier. Pending submissions and desk availability were not checked.

### Prep check

Wiki index for declaration citations `83251062880d8f1cc36de07b8b51e7ed4f53f169`. Checked exact root and open-leaf proof paths on upstream main `73932651abc8c600379b0ce41170b6631388b4e4`.
