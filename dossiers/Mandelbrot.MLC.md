# Conjectures about the Mandelbrot and Multibrot sets — MLC

**Left to Solve ID** `Mandelbrot.MLC`

The Mandelbrot local-connectivity conjecture is approached through an external conformal map and its boundary landing map. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/Mandelbrot.lean#L111) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Mandelbrot.MLC)

## Reduction and accepted work

The selected conditional route is [R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Mandelbrot.MLC.R1.lean) → [R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Mandelbrot.MLC.R1.H2.R1.lean). Its reduction theorem composes the hypotheses; the leaves below are the remaining inputs on this route.

Accepted work contributes:

- [R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/proofs/Mandelbrot.MLC.R1.H2.R1.H1.lean): Proof of `Mandelbrot.MLC.R1.H2.R1.H1` Its indexed conclusion is `∀ (p : Set.Icc (0 : ℚ) 1 → ℂ) (θ : ℝ), θ ∈ Set.Icc (0 : ℝ) 1 → Irrational θ → θ ∈ Set.Ioo (0 : ℝ) 1 ∧ ((∃ c : ℂ, ∀ k : ℕ, ∃ n : ℕ, ∀ q : Set.Icc (0 : ℚ) 1, ((q : ℚ) : ℝ) ∈ Set.Icc ((⌊(2 : ℝ) ^ n * θ⌋₊ : ℝ) / 2 ^ n) (((⌊(2 : ℝ) ^ n * θ⌋₊ : ℝ) + 1) / 2 ^ n) → dist (p q) c < 1 / ((k : ℝ) + 1)) → ∀ ε : ℝ, 0 < ε → ∃ n a : ℕ, θ ∈ Set.Ioo ((a : ℝ) / 2 ^ n) (((a : ℝ) + 1) / 2 ^ n) ∧ ∀ q t : Set.Icc (0 : ℚ) 1, ((q : ℚ) : ℝ) ∈ Set.Icc ((a : ℝ) / 2 ^ n) (((a : ℝ) + 1) / 2 ^ n) → ((t : ℚ) : ℝ) ∈ Set.Icc ((a : ℝ) / 2 ^ n) (((a : ℝ) + 1) / 2 ^ n) → dist (p q) (p t) < ε)`.

## Remaining Lean goal

- `Mandelbrot.MLC.R1.H1` · [Pinned declaration record 933421](https://wiki.lefttosolve.com/api/decl/933421). Classical rational external-ray data, including continuity in the
rational angle subspace and density of landing parameters in the frontier.

```lean
∃ (F : ℂ → ℂ) (p : Icc (0:ℚ) 1 → ℂ), DifferentiableOn ℂ F {z : ℂ | 1 < ‖z‖} ∧ BijOn F {z : ℂ | 1 < ‖z‖} mandelbrotSetᶜ ∧ Tendsto (fun z : ℂ => F z / z) (Bornology.cobounded ℂ) (𝓝 1) ∧ (∀ q : Icc (0:ℚ) 1, Tendsto (fun k : ℕ => F ((1 + 1 / ((k:ℂ) + 1)) * Complex.exp (2 * (Real.pi:ℂ) * Complex.I * ((q:ℚ):ℂ)))) atTop (𝓝 (p q))) ∧ Continuous p ∧ closure (range p) = frontier mandelbrotSet
```
- `Mandelbrot.MLC.R1.H2.R1.H2` · [Pinned declaration record 933406](https://wiki.lefttosolve.com/api/decl/933406).

```lean
∀ (F : ℂ → ℂ) (p : Set.Icc (0 : ℚ) 1 → ℂ), (DifferentiableOn ℂ F {z : ℂ | 1 < ‖z‖} ∧ Set.BijOn F {z : ℂ | 1 < ‖z‖} Mandelbrot.mandelbrotSetᶜ ∧ Filter.Tendsto (fun z : ℂ => F z / z) (Bornology.cobounded ℂ) (nhds 1)) → (∀ q : Set.Icc (0 : ℚ) 1, Filter.Tendsto (fun k : ℕ => F ((1 + 1 / ((k : ℂ) + 1)) * Complex.exp (2 * (Real.pi : ℂ) * Complex.I * ((q : ℚ) : ℂ)))) Filter.atTop (nhds (p q))) → ∀ θ ∈ Set.Ioo (0 : ℝ) 1, Irrational θ → ∃ c : ℂ, ∀ k : ℕ, ∃ n : ℕ, ∀ q : Set.Icc (0 : ℚ) 1, ((q : ℚ) : ℝ) ∈ Set.Icc ((⌊(2 : ℝ) ^ n * θ⌋₊ : ℝ) / 2 ^ n) (((⌊(2 : ℝ) ^ n * θ⌋₊ : ℝ) + 1) / 2 ^ n) → dist (p q) c < 1 / ((k : ℝ) + 1)
```

## Proof lead

For H1, construct the normalized exterior map and prove rational-ray landing with a continuous landing map on rational angles. Continuity here is already a substantive boundary assertion, not just exterior uniformization. For the deeper H2, prove that the images of rational angles in nested dyadic intervals around any irrational angle shrink to one point. A concrete intermediate target is a uniform diameter estimate for these angle intervals. Rational-ray landing alone supplies no such estimate and cannot justify extension to every boundary angle. This is an unverified research lead, not a completed Lean proof.

## Verification

Checked 2026-12-07 against wiki index `b5e5328b95fd573da1ae6e0464c7d6c0395b071f`. The problem record was open and the wiki reported no existing dossier; the repository had no dossier at this path. Upstream `main` revision `1e99b5a3aec37484f26b0f846707cc3bc7f14151` has no file at `proofs/Mandelbrot.MLC.lean`, `proofs/Mandelbrot.MLC.R1.H1.lean`, `proofs/Mandelbrot.MLC.R1.H2.R1.H2.lean`. Accepted proof links above were matched against that revision’s proof tree; their contributions are described from the pinned indexed declarations. Full proof source was not downloaded or rechecked with `oma.sh check`; no reuse proof is proposed. No computation was run or Lean-checked for this dossier. Pending submissions and desk availability were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/Mandelbrot.MLC)
