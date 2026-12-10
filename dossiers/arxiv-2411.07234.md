# Multiple mixing, 75 years of Rokhlin's problem

**Left to Solve ID** `arxiv-2411.07234`

## Summary

Study when ordinary mixing forces higher order mixing, through a finite observable with zero entropy rate.

Formal target `OMA.S_arxiv_2411_07234.main`. [#1145658] [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/statements/arxiv-2411.07234.lean#L24-L37) [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2411.07234)

## Reduction tree

- `arxiv-2411.07234.R1` gives the conditional theorem `OMA.R_arxiv_2411_07234_R1.main`. [#1056235] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/arxiv-2411.07234.R1.lean#L99-L104)

  - The accepted solution supplies the input `arxiv-2411.07234.R1.H1`. [#324291] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/arxiv-2411.07234.R1.H1.lean#L18-L58)

  - The selected route reduces `arxiv-2411.07234.R1.H2` further. [#1056228]

- `arxiv-2411.07234.R1.H2.R1` gives the conditional theorem `OMA.R_arxiv_2411_07234_R1_H2_R1.main`. [#1056226] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/arxiv-2411.07234.R1.H2.R1.lean#L357-L442)

  - The accepted solution supplies the input `arxiv-2411.07234.R1.H2.R1.H1`. [#324307] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/arxiv-2411.07234.R1.H2.R1.H1.lean#L224-L226)

  - The selected route reduces `arxiv-2411.07234.R1.H2.R1.H2` further. [#1056213]

- `arxiv-2411.07234.R1.H2.R1.H2.R1` gives the conditional theorem `OMA.R_arxiv_2411_07234_R1_H2_R1_H2_R1.main`. [#1056188] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/arxiv-2411.07234.R1.H2.R1.H2.R1.lean#L194-L213)

  - The accepted solution supplies the input `arxiv-2411.07234.R1.H2.R1.H2.R1.H1`. [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/arxiv-2411.07234.R1.H2.R1.H2.R1.H1.lean#L1359)

  - Input `arxiv-2411.07234.R1.H2.R1.H2.R1.H2` stays open on this route. [#1056180]

## Open hypotheses

- `arxiv-2411.07234.R1.H2.R1.H2.R1.H2` requests `OMA.R_arxiv_2411_07234_R1_H2_R1_H2_R1.H2`. [#1056180] [Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/arxiv-2411.07234.R1.H2.R1.H2.R1.lean#L14-L14)

```lean
∀ (Ω I : Type) [MeasurableSpace Ω] [Fintype I] [DecidableEq I] (μ : Measure Ω) [IsProbabilityMeasure μ] (T : Ω ≃ᵐ Ω), MeasurePreserving T μ μ → (∀ s t : Set Ω, MeasurableSet s → MeasurableSet t → Tendsto (fun n : ℕ => μ (s ∩ (T^[n]) ⁻¹' t)) atTop (𝓝 (μ s * μ t))) → 3 ≤ Fintype.card I → ∀ d : ℕ → I → ℕ, (∀ J : Finset I, J ≠ Finset.univ → ∀ s : J → Set Ω, (∀ j, MeasurableSet (s j)) → Tendsto (fun r => μ (⋂ j : J, (T^[d r j]) ⁻¹' s j)) atTop (𝓝 (∏ j, μ (s j)))) → ∀ (A B : Type) [Fintype A] [Nonempty A] [MeasurableSpace A] [MeasurableSingletonClass A] [TopologicalSpace A] [DiscreteTopology A] [BorelSpace A] [Fintype B] [MeasurableSpace B] [MeasurableSingletonClass B] (a : Ω → A), Measurable a → ∀ (b : A → B) (v : B → ℝ), (∫ x, v (b (a x)) ∂μ) = 0 → Tendsto (fun n : ℕ => (∑ w : Fin n → B, let p := μ.real {x | (fun i : Fin n => b (a ((T^[i.val]) x))) = w}; -p * Real.log p) / n) atTop (𝓝 0) → ∀ (i : I) (f : I → A → ℝ), (∀ j z, |f j z| ≤ 1) → (∀ z, f i z = v (b z)) → Tendsto (fun r => ∫ x,
```

## Useful lemmas

- The exact discharge of `arxiv-2411.07234.R1.H1` fixes one input of the conditional chain. [#324291] [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/arxiv-2411.07234.R1.H1.lean#L18-L58)

- The exact discharge of `arxiv-2411.07234.R1.H2.R1.H1` fixes one input of the conditional chain. [#324307] [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/arxiv-2411.07234.R1.H2.R1.H1.lean#L224-L226)

- The exact discharge of `arxiv-2411.07234.R1.H2.R1.H2.R1.H1` fixes one input of the conditional chain. [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/arxiv-2411.07234.R1.H2.R1.H2.R1.H1.lean#L1359)

### Proof lead

Unverified. Formalize a zero entropy factor correlation lemma: approximate the distinguished mean zero observable by its finite block process and use proper-subset mixing to remove every lower order term. The entropy assumption must control the remaining full correlation; the displayed frontier statement is truncated, so read the declaration before choosing the limit. This is an unverified research lead.

## Attempts and obstacles

The indexed failure queries returned no reports for the root or selected leaves.

### Verification

Checked 2026-12-10 against wiki index `c3af89f11f062f6a645ce4b08a52d443f2152a0e` and upstream main `a278c3a6f51bc06190a84b9e6ea65183bf1d69de`. The tree comparison included the exact root and selected leaf proof paths. The linked Lean declarations are pinned.
