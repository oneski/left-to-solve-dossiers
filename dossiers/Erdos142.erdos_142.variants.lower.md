# Erdős Problem 142 — lower

**Left to Solve ID** `Erdos142.erdos_142.variants.lower`

## Summary

The question concerns constructing infinite families of sets with arithmetic progression-free properties and log-scale bounds on covering parameters

Formal target `Erdos142.erdos_142.variants.lower`. [Pinned catalog Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/142.lean#L50)

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos142.erdos_142.variants.lower)

## Reduction tree

- `Erdos142.erdos_142.variants.lower.R1` gives the conditional theorem `OMA.R_Erdos142_erdos_142_variants_lower_R1.main`. [#980487] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/Erdos142.erdos_142.variants.lower.R1.lean#L87-L97)

  - The accepted solution supplies the input `Erdos142.erdos_142.variants.lower.R1.H1`. [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/Erdos142.erdos_142.variants.lower.R1.H1.lean#L17386)

  - The selected route reduces `Erdos142.erdos_142.variants.lower.R1.H2` further. [#980483]

- `Erdos142.erdos_142.variants.lower.R1.H2.R2` gives the conditional theorem `OMA.R_Erdos142_erdos_142_variants_lower_R1_H2_R2.main`. [#978630] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/Erdos142.erdos_142.variants.lower.R1.H2.R2.lean#L209-L213)

  - The selected route reduces `Erdos142.erdos_142.variants.lower.R1.H2.R2.H1` further. [#978622]

  - The accepted solution supplies the input `Erdos142.erdos_142.variants.lower.R1.H2.R2.H2`. [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/Erdos142.erdos_142.variants.lower.R1.H2.R2.H2.lean#L5)

- `Erdos142.erdos_142.variants.lower.R1.H2.R2.H1.R4` gives the conditional theorem `OMA.R_Erdos142_erdos_142_variants_lower_R1_H2_R2_H1_R4.main`. [#978621] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/Erdos142.erdos_142.variants.lower.R1.H2.R2.H1.R4.lean#L646-L661)

  - The selected route reduces `Erdos142.erdos_142.variants.lower.R1.H2.R2.H1.R4.H1` further. [#978601]

  - The accepted solution supplies the input `Erdos142.erdos_142.variants.lower.R1.H2.R2.H1.R4.H2`. [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/Erdos142.erdos_142.variants.lower.R1.H2.R2.H1.R4.H2.lean#L3156)

  - The accepted solution supplies the input `Erdos142.erdos_142.variants.lower.R1.H2.R2.H1.R4.H3`. [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/Erdos142.erdos_142.variants.lower.R1.H2.R2.H1.R4.H3.lean#L5096)

- `Erdos142.erdos_142.variants.lower.R1.H2.R2.H1.R4.H1.R3` gives the conditional theorem `OMA.R_Erdos142_erdos_142_variants_lower_R1_H2_R2_H1_R4_H1_R3.main`. [#978600] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/Erdos142.erdos_142.variants.lower.R1.H2.R2.H1.R4.H1.R3.lean#L70-L122)

  - The accepted solution supplies the input `Erdos142.erdos_142.variants.lower.R1.H2.R2.H1.R4.H1.R3.H1`. [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/Erdos142.erdos_142.variants.lower.R1.H2.R2.H1.R4.H1.R3.H1.lean#L60)

  - Input `Erdos142.erdos_142.variants.lower.R1.H2.R2.H1.R4.H1.R3.H2` stays open on this route. [#978599]

## Open hypotheses

- `Erdos142.erdos_142.variants.lower.R1.H2.R2.H1.R4.H1.R3.H2` requests `OMA.R_Erdos142_erdos_142_variants_lower_R1_H2_R2_H1_R4_H1_R3.H2`. [#978599] [Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/Erdos142.erdos_142.variants.lower.R1.H2.R2.H1.R4.H1.R3.lean#L41-L68)

```lean
∀ K : ℕ, ∃ k : ℕ, K ≤ k ∧ ∃ (s : ℕ) (ν c B D p₀ C₁ : ℝ), 0 < ν ∧ ν < 1 ∧ 0 < c ∧ 0 ≤ B ∧ 0 ≤ D ∧ ∀ (N : ℕ) (S : Finset ℕ) (p : ℝ), 2 * k ^ 2 ≤ N → S ⊆ Finset.Icc 1 N → 0 < S.card → 2 * k * S.card ≤ (2 * k - 1) * N → (¬ ∃ a d : ℕ, 0 < d ∧ ∀ i < k, a + i * d ∈ S) → p = max 2 (Real.log (2 * (N : ℝ) / (S.card : ℝ))) → p₀ ≤ p → p ^ (1 - ν / 2) + C₁ ≤ Real.log (Real.log (N : ℝ)) → ∃ (d M a q : ℕ) (U G : ℝ) (w : Fin d → ℕ) (P : (i : Fin d) → MvPolynomial (Unit ⊕ Fin i.val) ℝ) (Φ : (Fin d → ℝ) → ℝ) (L : NNReal), (∀ i, 1 ≤ w i ∧ w i ≤ s) ∧ Monotone w ∧ (∀ i, P i ∈ MvPolynomial.restrictSupport ℝ {m | Finsupp.weight (Sum.elim (fun _ : Unit ↦ (1 : ℕ)) (fun j : Fin i.val ↦ w ⟨j.val, lt_trans j.isLt i.isLt⟩)) m ≤ w i}) ∧ (∀ x, 0 ≤ Φ x ∧ Φ x ≤ 1) ∧ (∀ x, Φ x ≠ 0 → ∀ i, |x i| ≤ 1 / 4) ∧ LipschitzWith L Φ ∧ 0 < q ∧ (∀ n < M, a + q * n ∈ Finset.Icc 1 N) ∧ 1 ≤ U ∧ Real.log (N : ℝ) - U ≤ Real.log (M : ℝ) ∧ (L : ℝ) + 1 ≤ Real.exp U ∧ Real.log ((d : ℝ) + 1) ≤ B * Real.log (2 + p) ∧ Real.log U ≤ D * p ^ (1 /
```

## Useful lemmas

- The exact discharge of `Erdos142.erdos_142.variants.lower.R1.H1` fixes one input of the conditional chain. [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/Erdos142.erdos_142.variants.lower.R1.H1.lean#L17386)

- The exact discharge of `Erdos142.erdos_142.variants.lower.R1.H2.R2.H2` fixes one input of the conditional chain. [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/Erdos142.erdos_142.variants.lower.R1.H2.R2.H2.lean#L5)

- The exact discharge of `Erdos142.erdos_142.variants.lower.R1.H2.R2.H1.R4.H2` fixes one input of the conditional chain. [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/Erdos142.erdos_142.variants.lower.R1.H2.R2.H1.R4.H2.lean#L3156)

- The exact discharge of `Erdos142.erdos_142.variants.lower.R1.H2.R2.H1.R4.H3` fixes one input of the conditional chain. [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/Erdos142.erdos_142.variants.lower.R1.H2.R2.H1.R4.H3.lean#L5096)

- The exact discharge of `Erdos142.erdos_142.variants.lower.R1.H2.R2.H1.R4.H1.R3.H1` fixes one input of the conditional chain. [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/Erdos142.erdos_142.variants.lower.R1.H2.R2.H1.R4.H1.R3.H1.lean#L60)

### Proof lead

Unverified. For this leaf, construct arithmetic-free sets S using explicit constructions or probabilistic methods. Build a family of polynomials and analytic functions satisfying the Lipschitz and covering constraints. Key steps: (1) use known bounds on arithmetic progression-free sets to establish initial parameters, (2) design polynomial structures with controlled monomial support and weight properties, (3) construct Lipschitz functions with prescribed zeros and bounds. This is an unverified research lead.

## Attempts and obstacles

The indexed failure queries returned no reports for the root or selected leaves.

### Verification

Checked 2026-12-10 against wiki index `c3af89f11f062f6a645ce4b08a52d443f2152a0e` and upstream main `7e7366e4eb1c07f3c0132b5bcdcb34fd9e1f88f8`. The tree comparison included the exact root and selected leaf proof paths. The linked Lean declarations are pinned.
