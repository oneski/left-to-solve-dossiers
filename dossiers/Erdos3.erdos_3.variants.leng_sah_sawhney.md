## Summary

**Erdős Problem 3 — leng sah sawhney** · Left to Solve ID `Erdos3.erdos_3.variants.leng_sah_sawhney`. [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos3.erdos_3.variants.leng_sah_sawhney)

For every $k \geq 5$ there is $c_k > 0$ such that $r_k(N) \ll_k N \exp(-(\log \log N)^{c_k})$.

Proved by Leng, Sah and Sawhney [LSS24].

The target is displayed below. The current index/frontier status is **open**. [#931579]

```lean
theorem erdos_3.variants.leng_sah_sawhney (k : ℕ) (hk : 5 ≤ k) : ∃ c > (0 : ℝ),
    (fun N ↦ (r k N : ℝ)) ≪
      fun N : ℕ ↦ (N : ℝ) * Real.exp (-Real.log (Real.log N) ^ c)
```

[Root statement evidence](https://wiki.lefttosolve.com/api/problem/Erdos3.erdos_3.variants.leng_sah_sawhney)

The root text is the catalogue statement returned by the problem endpoint, rather than a separately indexed root declaration. The citation identifies the reduction that names this target.

## Reduction tree

The frontier selects the following route. Each reduction theorem is conditional on its displayed inputs; a proved reduction does not establish those inputs.

`OMA.R_Erdos3_erdos_3_variants_leng_sah_sawhney_R1.main` — **proved**, `reductions/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.lean`. [#931579] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/9ce0bb038571b8ff573cf09d6765a983ab676c87/reductions/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.lean#L40-L95)

```lean
H1 → H2 → type_of% @Erdos3.erdos_3.variants.leng_sah_sawhney
```

`OMA.R_Erdos3_erdos_3_variants_leng_sah_sawhney_R1_H1_R1.main` — **proved**, `reductions/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.H1.R1.lean`. [#931576] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/9ce0bb038571b8ff573cf09d6765a983ab676c87/reductions/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.H1.R1.lean#L193-L264)

```lean
H1 → H2 → OMA.R_Erdos3_erdos_3_variants_leng_sah_sawhney_R1.H1
```

`OMA.R_Erdos3_erdos_3_variants_leng_sah_sawhney_R1_H1_R1_H1_R1.main` — **proved**, `reductions/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.H1.R1.H1.R1.lean`. [#931565] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/9ce0bb038571b8ff573cf09d6765a983ab676c87/reductions/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.H1.R1.H1.R1.lean#L493-L630)

```lean
H1 → H2 → OMA.R_Erdos3_erdos_3_variants_leng_sah_sawhney_R1_H1_R1.H1
```

These inputs on the selected route are now marked **solved** by the index:

`OMA.R_Erdos3_erdos_3_variants_leng_sah_sawhney_R1.H2` — **solved**, `reductions/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.lean`. [#931578] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/9ce0bb038571b8ff573cf09d6765a983ab676c87/reductions/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.lean#L32-L38)

A fixed decrease in the gap allows only linearly many steps. The accumulated
loss in the level is therefore at most polynomial in the initial gap.

```lean
Prop := ∀ (State : Type) (gap level : State → ℝ) (η C : ℝ) (D : ℕ), 0 < η → 0 < C → (∀ s, 0 ≤ gap s) → (∀ s, level s ≤ C * (1 + gap s) ^ D ∨ ∃ t, gap t ≤ gap s - η ∧ level s ≤ level t + C * (1 + gap s) ^ D) → ∃ c K : ℝ, 0 < c ∧ 0 < K ∧ ∀ s, Real.exp (-gap s) ≤ K * Real.exp (-(max (level s) 0) ^ c)
```

`OMA.R_Erdos3_erdos_3_variants_leng_sah_sawhney_R1_H1_R1.H2` — **solved**, `reductions/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.H1.R1.lean`. [#931575] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/9ce0bb038571b8ff573cf09d6765a983ab676c87/reductions/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.H1.R1.lean#L182-L191)

Diagonal progressions in a free set are separated from the interval model.

```lean
Prop := ∀ (N k : ℕ) (A : Finset ℕ), 2 ≤ k → 2 * k ≤ N → A ⊆ Icc 1 N → (A : Set ℕ).IsAPOfLengthFree k → let count (B : Finset ℕ) := ((range (N + 1) ×ˢ range (N + 1)).filter (fun p => ∀ i < k, p.1 + i * p.2 ∈ B)).card let δ := (A.card : ℝ) / N let total := ((N : ℝ) + 1) ^ 2 128 * (k : ℝ) ≤ N * δ ^ (k - 1) → δ ^ k / (128 * (k : ℝ)) ≤ |(count A : ℝ) / total - δ ^ k * count (Icc 1 N) / total|
```

`OMA.R_Erdos3_erdos_3_variants_leng_sah_sawhney_R1_H1_R1_H1_R1.H2` — **solved**, `reductions/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.H1.R1.H1.R1.lean`. [#931560] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/9ce0bb038571b8ff573cf09d6765a983ab676c87/reductions/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.H1.R1.H1.R1.lean#L406-L416)

Generalized von Neumann for two bounded inputs with the same support.

```lean
Prop := ∀ k : ℕ, 5 ≤ k → ∃ C : ℝ, 0 < C ∧ ∀ (N : ℕ) (f g : ℕ → ℝ), 3 ≤ N → (∀ x, (0 ≤ f x ∧ f x ≤ 1) ∧ (0 ≤ g x ∧ g x ≤ 1)) → (∀ x ∉ Icc 1 N, f x = 0 ∧ g x = 0) → let L := 2^k * N + 1 let r := k-1 let count (h : ℕ → ℝ) := ∑ d ∈ range (N+1), ∑ a ∈ range (N+1), ∏ i ∈ range k, h (a+i*d) |count f / ((N : ℝ)+1)^2 - count g / ((N : ℝ)+1)^2|^(2^r) ≤ C * ((∑ x : ZMod L, ∑ t : Fin r → ZMod L, ∏ ω : Fin r → Bool, (f-g) (x + ∑ i : Fin r, if ω i then t i else 0).val) / ((L : ℝ)^k))
```

The solved-input statuses are index evidence; where a large proof was not indexed as an `OMA.solution` declaration, consult its exact proof file rather than infer a new statement from a sibling proof.

Accepted proof declarations (their conclusions show exactly what they supply):

`OMA.solution` — **proved**, `proofs/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.H1.R1.H1.R1.H2.lean`. [#155261] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/9ce0bb038571b8ff573cf09d6765a983ab676c87/proofs/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.H1.R1.H1.R1.H2.lean#L1129-L1130)

```lean
OMA.R_Erdos3_erdos_3_variants_leng_sah_sawhney_R1_H1_R1_H1_R1.H2
```

`OMA.solution` — **proved**, `proofs/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.H1.R1.H2.lean`. [#155263] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/9ce0bb038571b8ff573cf09d6765a983ab676c87/proofs/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.H1.R1.H2.lean#L48-L152)

```lean
OMA.R_Erdos3_erdos_3_variants_leng_sah_sawhney_R1_H1_R1.H2
```

`OMA.solution` — **proved**, `proofs/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.H2.lean`. [#155265] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/9ce0bb038571b8ff573cf09d6765a983ab676c87/proofs/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.H2.lean#L43-L93)

```lean
OMA.R_Erdos3_erdos_3_variants_leng_sah_sawhney_R1.H2
```

## Open hypotheses

The selected route still requires these exact leaves. They are obligations, not established lemmas.

### `Erdos3.erdos_3.variants.leng_sah_sawhney.R1.H1.R1.H1.R1.H1`

`OMA.R_Erdos3_erdos_3_variants_leng_sah_sawhney_R1_H1_R1_H1_R1.H1` — **open**, `reductions/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.H1.R1.H1.R1.lean`. [#931559] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/9ce0bb038571b8ff573cf09d6765a983ab676c87/reductions/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.H1.R1.H1.R1.lean#L382-L403)

A count-approximating factor together with long progression pieces on which
the factor is constant. The fibres have the same indicator and factor masses.

```lean
Prop := ∀ k : ℕ, 5 ≤ k → ∀ θ β : ℝ, 0 < θ → 0 < β → ∃ C : ℝ, 0 < C ∧ ∃ D : ℕ, ∀ (N : ℕ) (A : Finset ℕ), 3 ≤ N → 0 < A.card → A ⊆ Icc 1 N → let S := Icc 1 N let δ := (A.card : ℝ) / N let loss := C * (1 + Real.log ((N : ℝ) / A.card)) ^ D let f (x : ℕ) : ℝ := if x ∈ A then 1 else 0 let L := 2^k * N + 1 let r := k-1 let ap (p : ℕ × ℕ × ℕ) := (range p.2.2).image (fun i => p.1 + i*p.2.1) Real.exp (Real.exp loss) < (N : ℝ) → ∃ (g : ℕ → ℝ) (P : Finset (ℕ × ℕ × ℕ)), (∀ x, 0 ≤ g x ∧ g x ≤ 1) ∧ (∀ x ∉ S, g x = 0) ∧ (∀ V : Set ℝ, ∑ x ∈ S.filter (fun x => g x ∈ V), f x = ∑ x ∈ S.filter (fun x => g x ∈ V), g x) ∧ (P : Set (ℕ × ℕ × ℕ)).PairwiseDisjoint ap ∧ P.biUnion ap ⊆ S ∧ ((S \ P.biUnion ap).card : ℝ) ≤ β * δ^(k+1) * N ∧ (∀ p ∈ P, 0 < p.2.1 ∧ (N : ℝ)^Real.exp (-loss) ≤ (p.2.2 : ℝ) ∧ ∀ x ∈ ap p, ∀ y ∈ ap p, g x = g y) ∧ (∑ x : ZMod L, ∑ t : Fin r → ZMod L, ∏ ω : Fin r → Bool, (f - g) (x + ∑ i : Fin r, if ω i then t i else 0).val) / ((L : ℝ)^k) ≤ θ * δ^(k * 2^r)
```

## Useful lemmas

`OMA.Erdos3CubeCyclicLift.cyclic_cube_sum_eq_interval` — **proved**, `proofs/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.H1.R1.H1.R1.H2.lean`. [#155216] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/9ce0bb038571b8ff573cf09d6765a983ab676c87/proofs/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.H1.R1.H1.R1.H2.lean#L390-L406)

The unnormalized cube sum is independent of the ambient modulus once the
interval and all possible signed cube vertices fit without wrapping.

```lean
{M N r : ℕ} [NeZero M] (hM : (r+1)*N < M) (f : ℕ → ℝ) (hsupp : ∀ n ∉ Icc 1 N, f n = 0) : (∑ x : ZMod M, ∑ t : Fin r → ZMod M, cyclicCubeTerm M r f (x,t)) = ∑ p : Fin N × (Fin r → Fin N), intervalCubeTerm N r f p
```

`OMA.Erdos3CubeCyclicLift.short_coeff_isUnit` — **proved**, `proofs/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.H1.R1.H1.R1.H2.lean`. [#155217] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/9ce0bb038571b8ff573cf09d6765a983ab676c87/proofs/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.H1.R1.H1.R1.H2.lean#L409-L419)

All coefficients of size at most k become units in the auxiliary modulus.

```lean
(k L i : ℕ) (hi : 0 < i) (hik : i ≤ k) : IsUnit (i : ZMod (k.factorial * L + 1))
```

`OMA.Erdos3GeneralGVN.pow_corr_le_box` — **proved**, `proofs/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.H1.R1.H1.R1.H2.lean`. [#155248] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/9ce0bb038571b8ff573cf09d6765a983ab676c87/proofs/Erdos3.erdos_3.variants.leng_sah_sawhney.R1.H1.R1.H1.R1.H2.lean#L750-L769)

Remove one affine factor per Cauchy–Schwarz round to bound a multilinear
progression correlation by the cube mean of its distinguished factor.

```lean
(s : Finset I) (f : R → ℝ) (c : I → R) (g : I → R → ℝ) (hc : ∀ j ∈ s, IsUnit (c j)) (hg : ∀ j ∈ s, ∀ x, |g j x| ≤ 1) : (corr s f c g)^(2^s.card) ≤ cubeMean s.card f
```

## Attempts and obstacles

No recorded failure was returned by the problem's failure endpoint at this check. [Failure records](https://wiki.lefttosolve.com/api/failures?target=Erdos3.erdos_3.variants.leng_sah_sawhney)

**Earlier mathematical proposal (unverified):** Build the quantitative bounded model decomposition with a Gowers-uniform error of order k−1, then partition its structured component into disjoint long arithmetic progressions. Preserve the conditional-expectation identity for every set V and the double-exponential size threshold. These quantitative uniformity and progression-length estimates are the substantive missing ingredients. This lead is unverified; no new computation or Lean proof was performed for this dossier.

This remains a proposal; the refresh did not run Lean or establish the missing implication.

**Current status correction:** `OMA.R_Erdos3_erdos_3_variants_leng_sah_sawhney_R1.H2`, `OMA.R_Erdos3_erdos_3_variants_leng_sah_sawhney_R1_H1_R1.H2`, `OMA.R_Erdos3_erdos_3_variants_leng_sah_sawhney_R1_H1_R1_H1_R1.H2` are already solved (see the route evidence above). Any steps proposed for those inputs in the earlier route are background. The next proof work is restricted to `Erdos3.erdos_3.variants.leng_sah_sawhney.R1.H1.R1.H1.R1.H1`.

Verified 2026-12-09 against wiki index `9ce0bb038571b8ff573cf09d6765a983ab676c87`. Reviewed the prior public dossier, claim brief, full indexed declarations, frontier and recorded failures. Pinned Lean links above identify the evidence used; upstream main, pending submissions and LTS desk availability were not checked, and `oma.sh check` was not run.
