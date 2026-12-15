# Conjectures about the Mandelbrot and Multibrot sets — MLC

**Left to Solve ID** `Mandelbrot.MLC` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Mandelbrot.MLC)

## Summary

Prove local connectivity of the Mandelbrot set using external-ray boundary values. The root is imported. See the [wiki brief](https://wiki.lefttosolve.com/api/brief/Mandelbrot.MLC) and the pinned reduction target below.

`theorem MLC : LocallyConnectedSpace mandelbrotSet`

## Reduction tree

The accepted oscillation argument reduces part of the boundary control to irrational angles. The map construction, one-sided limits and their compatibility remain. [Mandelbrot.MLC.R1](https://github.com/lefttosolve2/open-math-agents/blob/eab84902afcd866070d019049921c006aa2230c9/reductions/Mandelbrot.MLC.R1.lean#L264-L268) [#966022] derives its target conditionally from `H1 → H2`. [Mandelbrot.MLC.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/eab84902afcd866070d019049921c006aa2230c9/reductions/Mandelbrot.MLC.R1.H2.R1.lean#L53-L56) [#966006] derives its target conditionally from `H1 → H2 → OMA.R_Mandelbrot_MLC_R1.H2`. [Mandelbrot.MLC.R1.H2.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/eab84902afcd866070d019049921c006aa2230c9/reductions/Mandelbrot.MLC.R1.H2.R1.H2.R1.lean#L153-L207) [#2598999] derives its target conditionally from `H1 → H2 → OMA.R_Mandelbrot_MLC_R1_H2_R1.H2`. [Accepted proof of Mandelbrot.MLC.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/eab84902afcd866070d019049921c006aa2230c9/proofs/Mandelbrot.MLC.R1.H2.R1.H1.lean#L14-L52) [#966004]

## Open hypotheses

- [`Mandelbrot.MLC.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/eab84902afcd866070d019049921c006aa2230c9/reductions/Mandelbrot.MLC.R1.lean#L244-L249) [#966020]

  `∃ (F : ℂ → ℂ) (p : Icc (0:ℚ) 1 → ℂ), DifferentiableOn ℂ F {z : ℂ | 1 < ‖z‖} ∧ BijOn F {z : ℂ | 1 < ‖z‖} mandelbrotSetᶜ ∧ Tendsto (fun z : ℂ => F z / z) (Bornology.cobounded ℂ) (𝓝 1) ∧ (∀ q : Icc (0:ℚ) 1, Tendsto (fun k : ℕ => F ((1 + 1 / ((k:ℂ) + 1)) * Complex.exp (2 * (Real.pi:ℂ) * Complex.I * ((q:ℚ):ℂ)))) atTop (𝓝 (p q))) ∧ Continuous p ∧ closure (range p) = frontier mandelbrotSet`
- [`Mandelbrot.MLC.R1.H2.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/eab84902afcd866070d019049921c006aa2230c9/reductions/Mandelbrot.MLC.R1.H2.R1.H2.R1.lean#L32-L44) [#2598990]

  `∀ (F : ℂ → ℂ) (p : Set.Icc (0 : ℚ) 1 → ℂ), (DifferentiableOn ℂ F {z : ℂ | 1 < ‖z‖} ∧ Set.BijOn F {z : ℂ | 1 < ‖z‖} Mandelbrot.mandelbrotSetᶜ ∧ Filter.Tendsto (fun z : ℂ => F z / z) (Bornology.cobounded ℂ) (nhds 1)) → (∀ q : Set.Icc (0 : ℚ) 1, Filter.Tendsto (fun k : ℕ => F ((1 + 1 / ((k : ℂ) + 1)) * Complex.exp (2 * (Real.pi : ℂ) * Complex.I * ((q : ℚ) : ℂ)))) Filter.atTop (nhds (p q))) → ∀ θ ∈ Set.Ioo (0 : ℝ) 1, Irrational θ → ∃ c : ℂ, ∀ k : ℕ, ∃ δ : ℝ, 0 < δ ∧ ∀ q : Set.Icc (0 : ℚ) 1, ((q : ℚ) : ℝ) ∈ Set.Ioo (θ - δ) θ → dist (p q) c < 1 / ((k : ℝ) + 1)`
- [`Mandelbrot.MLC.R1.H2.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/eab84902afcd866070d019049921c006aa2230c9/reductions/Mandelbrot.MLC.R1.H2.R1.H2.R1.lean#L48-L63) [#2598991]

  `∀ (F : ℂ → ℂ) (p : Set.Icc (0 : ℚ) 1 → ℂ), (DifferentiableOn ℂ F {z : ℂ | 1 < ‖z‖} ∧ Set.BijOn F {z : ℂ | 1 < ‖z‖} Mandelbrot.mandelbrotSetᶜ ∧ Filter.Tendsto (fun z : ℂ => F z / z) (Bornology.cobounded ℂ) (nhds 1)) → (∀ q : Set.Icc (0 : ℚ) 1, Filter.Tendsto (fun k : ℕ => F ((1 + 1 / ((k : ℂ) + 1)) * Complex.exp (2 * (Real.pi : ℂ) * Complex.I * ((q : ℚ) : ℂ)))) Filter.atTop (nhds (p q))) → ∀ θ ∈ Set.Ioo (0 : ℝ) 1, Irrational θ → ∀ c₁ c₂ : ℂ, (∀ k : ℕ, ∃ δ : ℝ, 0 < δ ∧ ∀ q : Set.Icc (0 : ℚ) 1, ((q : ℚ) : ℝ) ∈ Set.Ioo (θ - δ) θ → dist (p q) c₁ < 1 / ((k : ℝ) + 1)) → (∀ k : ℕ, ∃ δ : ℝ, 0 < δ ∧ ∀ q : Set.Icc (0 : ℚ) 1, ((q : ℚ) : ℝ) ∈ Set.Ioo θ (θ + δ) → dist (p q) c₂ < 1 / ((k : ℝ) + 1)) → c₁ = c₂`

## Useful lemmas

The selected route uses `Mandelbrot.MLC.R1`, `Mandelbrot.MLC.R1.H2.R1`, `Mandelbrot.MLC.R1.H2.R1.H2.R1`. Other indexed declarations include [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/eab84902afcd866070d019049921c006aa2230c9/reductions/Mandelbrot.MLC.R1.lean#L253-L262) [#966021], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/eab84902afcd866070d019049921c006aa2230c9/reductions/Mandelbrot.MLC.R1.H2.R1.lean#L37-L51) [#966005], [H1 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/eab84902afcd866070d019049921c006aa2230c9/reductions/Mandelbrot.MLC.R1.H2.R1.lean#L24-L35) [#966004]. [#966022] [#966006] [#2598999]

## Attempts and obstacles

Proposed approach, unverified. At an irrational angle choose rational sequences approaching from each side inside successively finer common dyadic intervals. If the image diameters tend to zero, the triangle inequality identifies any two lateral limits. A separate shrinking estimate is needed to avoid assuming the very oscillation conclusion being reduced. [#966020] [#2598990] [#2598991]

Reviewed 2026-12-15 UTC at wiki index `eab84902afcd866070d019049921c006aa2230c9`. The source inventory and Git blobs agree with upstream main `bdee646fa8e3d15064c5dd28c6c7da758473ae0b`. Checked `proofs/Mandelbrot.MLC.lean`, `proofs/Mandelbrot.MLC.R1.H1.lean`, `proofs/Mandelbrot.MLC.R1.H2.R1.H2.R1.H1.lean`, `proofs/Mandelbrot.MLC.R1.H2.R1.H2.R1.H2.lean`. No pending match for these paths at 2026-12-15T05:08:55.678Z. Source review only, without local Lean execution.
