# Grand Riemann hypothesis

**Left to Solve ID** `wp-grand-riemann-hypothesis`

Establish zero exclusion to the right of the critical line for the encoded unitary cuspidal L-functions. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/statements/wp-grand-riemann-hypothesis.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-grand-riemann-hypothesis)

## Reduction and accepted work

The root is conditional on the listed reduction inputs; each further reduction replaces its parent hypothesis by the displayed leaves. Follow the linked route in order. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/wp-grand-riemann-hypothesis.R1.lean)

The selected route lists its open inputs below.

## Remaining Lean goal

- `wp-grand-riemann-hypothesis.R1.H1` · [Lean declaration 1022511](https://wiki.lefttosolve.com/api/decl/1022511). The full declaration is long; its exact quantified goal is recorded below.

```lean
∀ (K : Type) [Field K] [NumberField K] (φ : GLA K 1 → ℂ) (ω : (Adeles K)ˣ → ℂ), IsUnitaryCuspForm φ ω → ∀ (S : Finset (HeightOneSpectrum (𝓞 K))) (c : HeightOneSpectrum (𝓞 K) → ℕ → ℂ), (∀ v, v ∉ S → IsSphericalHeckeEigenformAt φ v (c v)) → (∀ v, v ∉ S → c v 0 = 1 ∧ ‖c v 1‖ = 1) → ∀ (F : ℂ → ℂ) (E : Finset ℂ), DifferentiableOn ℂ F (↑E)ᶜ → (∀ z : ℂ, 1 < z.re → F z = ∏' v : {v : HeightOneSpectrum (𝓞 K) // v ∉ S}, (1 - c v.1 1 * (Ideal.absNorm v.1.asIdeal : ℂ) ^ (-z))⁻¹) → ∀ s : ℂ, s ∉ E → 1 / 2 < s.re → F s = 0 → (∀ (F' : ℂ → ℂ) (E' : Finset ℂ), DifferentiableOn ℂ F' (↑E')ᶜ → (∀ z : ℂ, 1 < z.re → F' z = partialLFunction K 1 S c z) → s ∉ E' → F' s = 0) → False
```
- `wp-grand-riemann-hypothesis.R1.H2` · [Lean declaration 1022512](https://wiki.lefttosolve.com/api/decl/1022512). The full declaration is long; its exact quantified goal is recorded below.

```lean
∀ (K : Type) [Field K] [NumberField K] (n : ℕ), 2 ≤ n → ∀ (φ : GLA K n → ℂ) (ω : (Adeles K)ˣ → ℂ), IsUnitaryCuspForm φ ω → ∀ (S : Finset (HeightOneSpectrum (𝓞 K))) (c : HeightOneSpectrum (𝓞 K) → ℕ → ℂ), (∀ v, v ∉ S → IsSphericalHeckeEigenformAt φ v (c v)) → (∀ v, v ∉ S → c v 0 = 1 ∧ ‖c v n‖ = 1) → ∀ (F : ℂ → ℂ) (E : Finset ℂ), DifferentiableOn ℂ F (↑E)ᶜ → (∀ z : ℂ, 1 < z.re → F z = partialLFunction K n S c z) → ∀ s : ℂ, s ∉ E → 1 / 2 < s.re → F s = 0 → (∀ (F' : ℂ → ℂ) (E' : Finset ℂ), DifferentiableOn ℂ F' (↑E')ᶜ → (∀ z : ℂ, 1 < z.re → F' z = partialLFunction K n S c z) → s ∉ E' → F' s = 0) → False
```

## Proof lead

First audit analytic continuation uniqueness: prove agreement on Re(s)>1 forces agreement off the finite exceptional sets on the relevant connected domain. This simplifies the repeated F-prime quantifier, but does not prove zero-freeness. Separate the degree-one unitary Euler product case from the higher-rank generalized Riemann assertion. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/wp-grand-riemann-hypothesis.lean`, `proofs/wp-grand-riemann-hypothesis.R1.H1.lean`, `proofs/wp-grand-riemann-hypothesis.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. Full Lean source was not downloaded for this dossier; the pinned index declaration records supply the goals. Pending submissions and desk availability were not checked. No reuse proof was proposed or checked with `oma.sh check`. [Frontier](https://wiki.lefttosolve.com/api/frontier/wp-grand-riemann-hypothesis)
