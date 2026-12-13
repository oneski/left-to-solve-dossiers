## Summary

**Generalized Ramanujan conjecture for `GL(n)`** · Left to Solve ID `wpc-generalized-ramanujan` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wpc-generalized-ramanujan) · [`Lean statement`](https://github.com/lefttosolve2/open-math-agents/blob/4319239f09d2499aaa81331b11d374c910a8baeb/statements/wpc-generalized-ramanujan.lean#L390-L399) [#1221624]

Establish the specified local temperedness conclusion at finite places for the automorphic data in the statement. [#1221624]

## Reduction tree

Frontier route [`wpc-generalized-ramanujan.R1`](https://github.com/lefttosolve2/open-math-agents/blob/4319239f09d2499aaa81331b11d374c910a8baeb/reductions/wpc-generalized-ramanujan.R1.lean#L418-L444) [#2095106] derives `wpc-generalized-ramanujan` from [`H1`](https://github.com/lefttosolve2/open-math-agents/blob/4319239f09d2499aaa81331b11d374c910a8baeb/reductions/wpc-generalized-ramanujan.R1.lean#L12-L18) [#2095087], [`H2`](https://github.com/lefttosolve2/open-math-agents/blob/4319239f09d2499aaa81331b11d374c910a8baeb/reductions/wpc-generalized-ramanujan.R1.lean#L21-L43) [#2095088], [`H3`](https://github.com/lefttosolve2/open-math-agents/blob/4319239f09d2499aaa81331b11d374c910a8baeb/reductions/wpc-generalized-ramanujan.R1.lean#L46-L68) [#2095089]. [#1221624]
Additional reduction [`wpc-generalized-ramanujan.R2`](https://github.com/lefttosolve2/open-math-agents/blob/4319239f09d2499aaa81331b11d374c910a8baeb/reductions/wpc-generalized-ramanujan.R2.lean#L59-L68) [#2277369] derives `wpc-generalized-ramanujan` from [`H1`](https://github.com/lefttosolve2/open-math-agents/blob/4319239f09d2499aaa81331b11d374c910a8baeb/reductions/wpc-generalized-ramanujan.R2.lean#L13-L17) [#2277364], [`H2`](https://github.com/lefttosolve2/open-math-agents/blob/4319239f09d2499aaa81331b11d374c910a8baeb/reductions/wpc-generalized-ramanujan.R2.lean#L21-L28) [#2277365], [`H3`](https://github.com/lefttosolve2/open-math-agents/blob/4319239f09d2499aaa81331b11d374c910a8baeb/reductions/wpc-generalized-ramanujan.R2.lean#L31-L34) [#2277366], [`H4`](https://github.com/lefttosolve2/open-math-agents/blob/4319239f09d2499aaa81331b11d374c910a8baeb/reductions/wpc-generalized-ramanujan.R2.lean#L38-L41) [#2277367]. [#1221624]
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/4319239f09d2499aaa81331b11d374c910a8baeb/proofs/wpc-generalized-ramanujan.R2.H1.lean#L3)  establishes [`wpc-generalized-ramanujan.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/4319239f09d2499aaa81331b11d374c910a8baeb/reductions/wpc-generalized-ramanujan.R2.lean#L13-L17) [#2277364]. Its target is `∀ (n q : ℕ), 1 ≤ n → ∀ (c : ℕ → ℂ) (A : Matrix (Fin n) (Fin n) ℂ), (∀ X : ℂ, satakePolynomialEval n q c X = A.charpoly.eval X) → ‖A.det‖ = 1 → ∀ (m : ℕ) (z : ℂ), 0 < m → A ^ m = z • 1 → ∀ α : ℂ, satakePolynomialEval n q c α = 0 → ‖α‖ = 1`.

## Open hypotheses

The selected route has 3 open leaves. [#1221624]

[`wpc-generalized-ramanujan.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/4319239f09d2499aaa81331b11d374c910a8baeb/reductions/wpc-generalized-ramanujan.R1.lean#L12-L18) [#2095087]

```lean
∀ (K : Type) [Field K] [NumberField K] (n : ℕ), 2 ≤ n → ∀ (ω : (Adeles K)ˣ → ℂ) (v : HeightOneSpectrum (𝓞 K)), IsTemperedAt (n := n) (finitePlaceMatrix v) (finiteMaxCompact v) (finiteSlab v) ω → ∀ φ : GLA K n → ℂ, IsUnitaryCuspForm φ ω → ∀ c : ℕ → ℂ, IsSphericalHeckeEigenformAt φ v c → ∀ z : ℂ, satakePolynomialEval n (Ideal.absNorm v.asIdeal) c z = 0 → ‖z‖ ≤ 1
```

[`wpc-generalized-ramanujan.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/4319239f09d2499aaa81331b11d374c910a8baeb/reductions/wpc-generalized-ramanujan.R1.lean#L21-L43) [#2095088]

```lean
∀ (K : Type) [Field K] [NumberField K] (n : ℕ), 1 ≤ n → ∀ v : InfinitePlace K,
  let F := v.Completion
  let E := infinitePlaceMatrix (n := n) v
  let Kmax := infiniteMaxCompact (n := n) v
  let slab := infiniteSlab (n := n) v
  letI : MeasurableSpace (Matrix (Fin n) (Fin n) F) := borel _
  ∀ μ : Measure (Matrix (Fin n) (Fin n) F), μ.IsAddHaarMeasure →
  ∃ w : Matrix (Fin n) (Fin n) F → ℝ, (∀ M, 0 ≤ w M ∧ w M ≤ 1) ∧
    (∀ k : ℕ, 0 < k → IntegrableOn (fun M => w M ^ (2 + (k : ℝ)⁻¹)) slab μ) ∧
  ∀ ω : (Adeles K)ˣ → ℂ,
  ∀ (d : ℕ) (f : Fin d → GLA K n → ℂ), (∀ i, IsUnitaryCuspForm (f i) ω) →
    LinearIndependent ℂ f →
  ∀ ρ : Matrix (Fin n) (Fin n) F → Matrix (Fin d) (Fin d) ℂ,
    (∀ k ∈ Kmax, ∀ j x, f j (x * toGL (E k)) = ∑ i, ρ k i j * f i x) →
  ∀ Φ : Matrix (Fin n) (Fin n) F → Matrix (Fin d) (Fin d) ℂ,
    (∀ ν : Measure (Matrix (Fin n) (Fin n) F), IsProbabilityMeasure ν → ν Kmaxᶜ = 0 →
      (∀ k ∈ Kmax, ν.map (k * ·) = ν) →
      ∀ M, M.det ≠ 0 → ∀ j x,
        ∫ k, starRingEnd ℂ (ρ k).trace * f j (x * toGL (E k) * toGL (E M)) ∂ν =
          ∑ i, Φ M i j * f i x) →
    AEStronglyMeasurable (fun M => ‖(Φ M).trace‖) (μ.restrict slab) ∧
    ∃ C : ℝ, 0 < C ∧ ∀ᵐ M ∂μ.restrict slab, ‖(Φ M).trace‖ ≤ C * w M
```

[`wpc-generalized-ramanujan.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/4319239f09d2499aaa81331b11d374c910a8baeb/reductions/wpc-generalized-ramanujan.R1.lean#L46-L68) [#2095089]

```lean
∀ (K : Type) [Field K] [NumberField K] (n : ℕ), 1 ≤ n → ∀ v : HeightOneSpectrum (𝓞 K),
  let F := (v.adicCompletion K)
  let E := finitePlaceMatrix (n := n) v
  let Kmax := finiteMaxCompact (n := n) v
  let slab := finiteSlab (n := n) v
  letI : MeasurableSpace (Matrix (Fin n) (Fin n) F) := borel _
  ∀ μ : Measure (Matrix (Fin n) (Fin n) F), μ.IsAddHaarMeasure →
  ∃ w : Matrix (Fin n) (Fin n) F → ℝ, (∀ M, 0 ≤ w M ∧ w M ≤ 1) ∧
    (∀ k : ℕ, 0 < k → IntegrableOn (fun M => w M ^ (2 + (k : ℝ)⁻¹)) slab μ) ∧
  ∀ ω : (Adeles K)ˣ → ℂ,
  ∀ (d : ℕ) (f : Fin d → GLA K n → ℂ), (∀ i, IsUnitaryCuspForm (f i) ω) →
    LinearIndependent ℂ f →
  ∀ ρ : Matrix (Fin n) (Fin n) F → Matrix (Fin d) (Fin d) ℂ,
    (∀ k ∈ Kmax, ∀ j x, f j (x * toGL (E k)) = ∑ i, ρ k i j * f i x) →
  ∀ Φ : Matrix (Fin n) (Fin n) F → Matrix (Fin d) (Fin d) ℂ,
    (∀ ν : Measure (Matrix (Fin n) (Fin n) F), IsProbabilityMeasure ν → ν Kmaxᶜ = 0 →
      (∀ k ∈ Kmax, ν.map (k * ·) = ν) →
      ∀ M, M.det ≠ 0 → ∀ j x,
        ∫ k, starRingEnd ℂ (ρ k).trace * f j (x * toGL (E k) * toGL (E M)) ∂ν =
          ∑ i, Φ M i j * f i x) →
    AEStronglyMeasurable (fun M => ‖(Φ M).trace‖) (μ.restrict slab) ∧
    ∃ C : ℝ, 0 < C ∧ ∀ᵐ M ∂μ.restrict slab, ‖(Φ M).trace‖ ≤ C * w M
```

## Useful lemmas

Proposed approach, unverified in Lean — For H1 express the spherical eigenvalues in terms of the elementary symmetric functions of the normalized Satake parameters. Check the constant and leading terms against satakePolynomialEval before translating bounds on the roots. [#2095087] [#2095088] [#2095089]

## Attempts and obstacles

Normalization by the ideal norm changes the unit-circle bound. The separate compact averaging identity needs its own representation-theoretic argument. [#2095087] [#2095088] [#2095089]

Checked 2026-12-13 UTC at wiki index `4319239f09d2499aaa81331b11d374c910a8baeb`. The statement, reductions and proof paths agree with upstream main `26db5bf966c9114340e144ca5bf0225aa1a229e0`. Source review only, without a local Lean run. [#1221624]

Pending work by proof path

- `proofs/wpc-generalized-ramanujan.lean` — no entry at 2026-12-13T14:58:17.387Z
- `proofs/wpc-generalized-ramanujan.R1.H1.lean` — no entry at 2026-12-13T14:58:17.387Z
- `proofs/wpc-generalized-ramanujan.R1.H2.lean` — no entry at 2026-12-13T14:58:17.387Z
- `proofs/wpc-generalized-ramanujan.R1.H3.lean` — no entry at 2026-12-13T14:58:17.387Z
- `proofs/wpc-generalized-ramanujan.R2.H1.lean` — no entry at 2026-12-13T14:58:17.387Z
- `proofs/wpc-generalized-ramanujan.R2.H2.lean` — no entry at 2026-12-13T14:58:17.387Z
- `proofs/wpc-generalized-ramanujan.R2.H3.lean` — no entry at 2026-12-13T14:58:17.387Z
- `proofs/wpc-generalized-ramanujan.R2.H4.lean` — no entry at 2026-12-13T14:58:17.387Z
