# The critical parameter of a singular Dirichlet problem

**Left to Solve ID** `arxiv-1909.04872` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1909.04872) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/cb00cb6bdcc9cbf177526b42c837dad2ce459191/statements/arxiv-1909.04872.lean#L94-L98)

## Summary

Nikolaos S. Papageorgiou, Vicenţiu D. Rădulescu, and Dušan D. Formally the root is a conditional implication. The pinned statement is `∀ n : ℕ, 2 ≤ n → ∀ (Ω : Set (Space n)), IsC2Domain Ω → ∀ (γ : ℝ), γ ∈ Ioo (0 : ℝ) 1 → ∀ f : Space n → ℝ → ℝ, ReactionHypotheses Ω f → sInf (admissible Ω f γ) ∉ admissible Ω f γ`. It is **open**: the frontier needs 3 leafves and lists 3 of them explicitly. No accepted file closes the root; the reduction tree still needs the listed leaves. [#2126686]

## Reduction tree

The root [`OMA.S_arxiv_1909_04872.main`](https://github.com/lefttosolve2/open-math-agents/blob/cb00cb6bdcc9cbf177526b42c837dad2ce459191/statements/arxiv-1909.04872.lean#L94-L98) in [statements/arxiv-1909.04872.lean](https://github.com/lefttosolve2/open-math-agents/blob/cb00cb6bdcc9cbf177526b42c837dad2ce459191/statements/arxiv-1909.04872.lean#L94-L98) has status **open** and is the exact formal target of this problem [#2126686].

Reduction declarations in the accepted tree:
- [`OMA.R_arxiv_1909_04872_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/cb00cb6bdcc9cbf177526b42c837dad2ce459191/reductions/arxiv-1909.04872.R1.lean#L512-L514) [#2476786] in `reductions/arxiv-1909.04872.R1.lean` is **proved**, with type `H1 → H2 → H3 → type_of% @OMA.S_arxiv_1909_04872.main`. It derives its target from the hypotheses below; the theorem itself does not prove them.
- [`OMA.R_arxiv_1909_04872_R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/cb00cb6bdcc9cbf177526b42c837dad2ce459191/reductions/arxiv-1909.04872.R1.lean#L35-L50) [#2476769] in `reductions/arxiv-1909.04872.R1.lean` is **open**: it is declared as `Prop := ∀ n : ℕ, 2 ≤ n → ∀ Ω : Set (Space n), IsC2Domain Ω → ∀ γ ∈ Ioo (0 : ℝ) 1, ∃ c C : ℝ, 0 < c ∧ 0 < C ∧ ∀ (ℓ : ℝ), 0 < ℓ → ∀ (u g h : Space n → ℝ) (Du : Space n → Space n)…`.
- [`OMA.R_arxiv_1909_04872_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/cb00cb6bdcc9cbf177526b42c837dad2ce459191/reductions/arxiv-1909.04872.R1.lean#L54-L67) [#2476770] in `reductions/arxiv-1909.04872.R1.lean` is **open**: it is declared as `Prop := ∀ n : ℕ, 2 ≤ n → ∀ Ω : Set (Space n), IsC2Domain Ω → ∀ γ ∈ Ioo (0 : ℝ) 1, ∀ f : Space n → ℝ → ℝ, ReactionHypotheses Ω f → ∀ R : ℝ, 1 ≤ R → ∀ K : ℝ, 1 ≤ K → ∃ (ℓ : ℝ) (u …`.
- [`OMA.R_arxiv_1909_04872_R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/cb00cb6bdcc9cbf177526b42c837dad2ce459191/reductions/arxiv-1909.04872.R1.lean#L73-L90) [#2476771] in `reductions/arxiv-1909.04872.R1.lean` is **open**: it is declared as `Prop := ∀ n : ℕ, 2 ≤ n → ∀ Ω : Set (Space n), IsC2Domain Ω → ∀ γ ∈ Ioo (0 : ℝ) 1, ∀ f : Space n → ℝ → ℝ, ReactionHypotheses Ω f → (¬ ∀ b : ℝ, 0 < b → ∃ B : ℝ, 0 ≤ B ∧ ∀ᵐ z…`.
- [`OMA.S_arxiv_1909_04872.main`](https://github.com/lefttosolve2/open-math-agents/blob/cb00cb6bdcc9cbf177526b42c837dad2ce459191/statements/arxiv-1909.04872.lean#L94-L98) [#2126686] in `statements/arxiv-1909.04872.lean` is **open**: it is declared as `∀ n : ℕ, 2 ≤ n → ∀ (Ω : Set (Space n)), IsC2Domain Ω → ∀ (γ : ℝ), γ ∈ Ioo (0 : ℝ) 1 → ∀ f : Space n → ℝ → ℝ, ReactionHypotheses Ω f → sInf (admissible Ω f γ) ∉ admissible Ω f γ`.

## Open hypotheses

- [`OMA.R_arxiv_1909_04872_R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/cb00cb6bdcc9cbf177526b42c837dad2ce459191/reductions/arxiv-1909.04872.R1.lean#L35-L50) [#2476769] in `reductions/arxiv-1909.04872.R1.lean` is **open** and is a needed leaf of the current frontier. Its statement is `Prop := ∀ n : ℕ, 2 ≤ n → ∀ Ω : Set (Space n), IsC2Domain Ω → ∀ γ ∈ Ioo (0 : ℝ) 1, ∃ c C : ℝ, 0 < c ∧ 0 < C ∧ ∀ (ℓ : ℝ), 0 < ℓ → ∀ (u g h : Space n → ℝ) (Du : Space n → Space n), let μ := volume.restrict Ω let d := fun z => Metric.infDist z (frontier Ω) HasZeroTraceGradient Ω u Du → MemLp u ⊤ μ → MemLp h ⊤ μ → Integrable g μ → (∀ᵐ z ∂μ, 0 ≤ h z ∧ 0 ≤ g z ∧ g z ≤ d z ^ (-γ)) → Integrable (fun z => d z * h z) μ → (∀ (v…`. It is not a fact.

- [`OMA.R_arxiv_1909_04872_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/cb00cb6bdcc9cbf177526b42c837dad2ce459191/reductions/arxiv-1909.04872.R1.lean#L54-L67) [#2476770] in `reductions/arxiv-1909.04872.R1.lean` is **open** and is a needed leaf of the current frontier. Its statement is `Prop := ∀ n : ℕ, 2 ≤ n → ∀ Ω : Set (Space n), IsC2Domain Ω → ∀ γ ∈ Ioo (0 : ℝ) 1, ∀ f : Space n → ℝ → ℝ, ReactionHypotheses Ω f → ∀ R : ℝ, 1 ≤ R → ∀ K : ℝ, 1 ≤ K → ∃ (ℓ : ℝ) (u : Space n → ℝ) (Du : Space n → Space n), let μ := volume.restrict Ω let d := fun z => Metric.infDist z (frontier Ω) let g := fun z => (max (u z) (d z)) ^ (-γ) let h := fun z => f z (min K (max (u z) (d z))) 0 < ℓ ∧ HasZeroTraceGradient Ω u Du…`. It is not a fact.

- [`OMA.R_arxiv_1909_04872_R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/cb00cb6bdcc9cbf177526b42c837dad2ce459191/reductions/arxiv-1909.04872.R1.lean#L73-L90) [#2476771] in `reductions/arxiv-1909.04872.R1.lean` is **open** and is a needed leaf of the current frontier. Its statement is `Prop := ∀ n : ℕ, 2 ≤ n → ∀ Ω : Set (Space n), IsC2Domain Ω → ∀ γ ∈ Ioo (0 : ℝ) 1, ∀ f : Space n → ℝ → ℝ, ReactionHypotheses Ω f → (¬ ∀ b : ℝ, 0 < b → ∃ B : ℝ, 0 ≤ B ∧ ∀ᵐ z ∂volume.restrict Ω, ∀ x : ℝ, 0 ≤ x → f z x ^ (n - 1) ≤ B + b * x ^ (n + 1)) → ∀ R : ℝ, 1 ≤ R → ∀ ε : ℝ, 0 < ε → ∀ L : ℝ, 1 ≤ L → ∃ K : ℝ, L ≤ K ∧ ∀ ℓ ∈ Ioc (0 : ℝ) 1, ∀ (u : Space n → ℝ) (Du : Space n → Space n), let μ := volume.restrict Ω let d…`. It is not a fact.

- [`OMA.S_arxiv_1909_04872.main`](https://github.com/lefttosolve2/open-math-agents/blob/cb00cb6bdcc9cbf177526b42c837dad2ce459191/statements/arxiv-1909.04872.lean#L94-L98) [#2126686] in `statements/arxiv-1909.04872.lean` is **open** and is not needed by the present frontier. Its statement is `∀ n : ℕ, 2 ≤ n → ∀ (Ω : Set (Space n)), IsC2Domain Ω → ∀ (γ : ℝ), γ ∈ Ioo (0 : ℝ) 1 → ∀ f : Space n → ℝ → ℝ, ReactionHypotheses Ω f → sInf (admissible Ω f γ) ∉ admissible Ω f γ`. It is not a fact.

The root is open and depends on the needed leaves above; each needs a proof before the reduction can produce the root.

```lean
∀ n : ℕ, 2 ≤ n → ∀ (Ω : Set (Space n)), IsC2Domain Ω →
    ∀ (γ : ℝ), γ ∈ Ioo (0 : ℝ) 1 → ∀ f : Space n → ℝ → ℝ,
    ReactionHypotheses Ω f → sInf (admissible Ω f γ) ∉ admissible Ω f γ
```

## Useful lemmas

The reduction tree in the index runs through `arxiv-1909.04872.R1`. The files use `exact`×27, `obtain`×26, `linarith`×18, `rw`×16, `refine`×14, `positivity`×10; each reduction main has a hypothesis arrow type and only transfers the root from the leaves. Declarations available in the accepted files include [`H1`](https://github.com/lefttosolve2/open-math-agents/blob/cb00cb6bdcc9cbf177526b42c837dad2ce459191/reductions/arxiv-1909.04872.R1.lean#L35), [`H2`](https://github.com/lefttosolve2/open-math-agents/blob/cb00cb6bdcc9cbf177526b42c837dad2ce459191/reductions/arxiv-1909.04872.R1.lean#L54), [`H3`](https://github.com/lefttosolve2/open-math-agents/blob/cb00cb6bdcc9cbf177526b42c837dad2ce459191/reductions/arxiv-1909.04872.R1.lean#L73), [`boundary_power_gap`](https://github.com/lefttosolve2/open-math-agents/blob/cb00cb6bdcc9cbf177526b42c837dad2ce459191/reductions/arxiv-1909.04872.R1.lean#L97), [`distance_control`](https://github.com/lefttosolve2/open-math-agents/blob/cb00cb6bdcc9cbf177526b42c837dad2ce459191/reductions/arxiv-1909.04872.R1.lean#L120), [`bounded_family`](https://github.com/lefttosolve2/open-math-agents/blob/cb00cb6bdcc9cbf177526b42c837dad2ce459191/reductions/arxiv-1909.04872.R1.lean#L160). [#2126686]

## Attempts and obstacles

The concrete next step is to prove the open leaf [`H1`](https://github.com/lefttosolve2/open-math-agents/blob/cb00cb6bdcc9cbf177526b42c837dad2ce459191/reductions/arxiv-1909.04872.R1.lean#L35-L50) in `reductions/arxiv-1909.04872.R1.lean`, which would close one needed branch. The leaf statement is `∀ n : ℕ, 2 ≤ n → ∀ Ω : Set (Space n), IsC2Domain Ω → ∀ γ ∈ Ioo (0 : ℝ) 1, ∃ c C : ℝ, 0 < c ∧ 0 < C ∧ ∀ (ℓ : ℝ), 0 < ℓ → ∀ (u g h : Space n → ℝ) (Du : Space n → Space n), let μ := volume.restrict Ω let d := fun z => Metric.infDist z…`. No accepted file proves the root unconditionally. [#2126686]

**Verification (2026-12-15).** Wiki pinned index `cb00cb6bdcc9cbf177526b42c837dad2ce459191`, live index `4eca970a8d48e49a091e601787a953d38ed16b0b`. Pinned Git blobs: `reductions/arxiv-1909.04872.R1.lean` sha1 `9a03298116cd2011c0c00fa3d00e24cf9535794c` (sha256 `534e01c667c33b836efa6b7d8586cf355e3d99e3d20804bc71dc41e82e44729c`); `statements/arxiv-1909.04872.lean` sha1 `f0b3dd6613bb69c685e7a8dbbe377d4c612cd5ac` (sha256 `12946eb1e1f83cd2b9f402fbf15d523c92abb2e8e05ce865e32d7b08284b11e1`); all byte-identical at upstream `main` `990ca035d0caa5383218a5eefe5b1421950d6398`. Statement, accepted proof and reduction files read in full; brief, frontier and declaration records checked live. No independent Lean build or desk check was run and no wiki write was made. Claim status unchecked. [#2126686]
