# The Erdős discrepancy problem (complex variant)

**Left to Solve ID** `Erdos67.erdos_67.variants.complex`

The complex discrepancy problem asks for unbounded homogeneous progression sums for unit complex values. The remaining leaf is an inverse theorem for logarithmic correlations of completely multiplicative functions.

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos67.erdos_67.variants.complex) · [Lean statement record](https://wiki.lefttosolve.com/api/problem/Erdos67.erdos_67.variants.complex)

```lean
theorem erdos_67.variants.complex (f : ℕ → Metric.sphere (0 : ℂ) 1) (C : ℝ) (hC : 0 < C) :
    ∃ᵉ (d ≥ 1) (m ≥ 1), C < ‖∑ k ∈ Finset.Icc 1 m, (f (k * d)).1‖
```

Original statement location: `FormalConjectures/ErdosProblems/67.lean:54` (as recorded by the wiki).

## Reduction and accepted work

- [Erdos67.erdos_67.variants.complex.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos67.erdos_67.variants.complex.R1.lean): `H1 → H2 → type_of% @Erdos67.erdos_67.variants.complex`.

- [Erdos67.erdos_67.variants.complex.R1.H2.R2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos67.erdos_67.variants.complex.R1.H2.R2.lean): the selected frontier uses this conditional reduction; consult the pinned file for its hypothesis wiring.

- Accepted sibling [Erdos67.erdos_67.variants.complex.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos67.erdos_67.variants.complex.R1.H1.lean) discharges the parent hypothesis `∀ (f : ℕ → Metric.sphere (0 : ℂ) 1) (C : ℝ), 0 < C → (∀ d ≥ 1, ∀ m ≥ 1, ‖∑ k ∈ Finset.Icc 1 m, (f (k * d)).1‖ ≤ C) → ∃ B : ℝ, ∀ N : ℕ, ∃ μ : ProbabilityMeasure (ℕ → Metric.sphere (0 : ℂ) 1), ∀ n ≤ N, (∫ z : (ℕ → Metric.sphere (0 : ℂ) 1), ‖∑ j ∈ Finset.Icc 1 n, ∏ p ∈ j.primeFactors, (z p).1 ^ j.factorization p‖ ^ 2 ∂(μ : Measure (ℕ → Metric.sphere (0 : ℂ) 1))) ≤ B`.

- Accepted sibling [Erdos67.erdos_67.variants.complex.R1.H2.R2.H2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos67.erdos_67.variants.complex.R1.H2.R2.H2.lean) discharges that named hypothesis of its parent reduction.

These reductions prove implications from their hypotheses; their `main` declarations are not unconditional proofs of the root.

## Remaining Lean goal

**`Erdos67.erdos_67.variants.complex.R1.H2.R2.H1`** — [OMA.R_Erdos67_erdos_67_variants_complex_R1_H2_R2.H1](https://wiki.lefttosolve.com/api/decl/915258).

```lean
∀ (g : ℕ → ℂ) (d : ℕ), 1 ≤ d → g 1 = 1 → (∀ n : ℕ, 1 ≤ n → ‖g n‖ = 1) → (∀ a b : ℕ, 1 ≤ a → 1 ≤ b → g (a * b) = g a * g b) → ¬ Filter.Tendsto (fun X : ℕ => ((1 / (∑ m ∈ Finset.Icc 1 X, (1 / (m : ℝ)))) : ℂ) * ∑ m ∈ Finset.Icc 1 X, ((1 / (m : ℝ)) : ℂ) * (g m * star (g (m + d)))) Filter.atTop (nhds 0) → ∃ (q : ℕ) (χ : ℕ → ℂ) (t M : ℝ), 1 ≤ q ∧ χ 1 = 1 ∧ (∀ a b : ℕ, χ (a * b) = χ a * χ b) ∧ (∀ n : ℕ, χ (n + q) = χ n) ∧ (∀ n : ℕ, Nat.Coprime n q → ‖χ n‖ = 1) ∧ (∀ n : ℕ, ¬ Nat.Coprime n q → χ n = 0) ∧ ∀ X : ℕ, ∑ p ∈ (Finset.Icc 1 X).filter Nat.Prime, (1 - (g p * star (χ p * Complex.exp (Complex.I * t * Real.log (p : ℝ)))).re) / (p : ℝ) ≤ M
```

The quantifiers and side conditions above are part of the remaining obligation. Shared symbols must be interpreted in the linked declaration’s namespace and definitions. No reuse candidate is proposed here; no adapted `OMA.solution` was downloaded or run through `oma.sh check`.

## Proof lead

Prove a logarithmic two-point correlation inverse lemma: failure of decay for a completely multiplicative unit-modulus function forces bounded prime pretentious distance to a character times n^(it). The Lean bridge must produce the exact periodic character, including zeros on non-coprime inputs and a bound for every X. This is a proposed, unverified route. No new computational range or Lean proof was checked for this dossier.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built 2026-12-07T18:41:45.201Z); original-source index revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. The downloaded problem and dossier API records were inspected; no existing wiki dossier was returned.

Upstream `main` proof inventory at `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`: checked exact `proofs/Erdos67.erdos_67.variants.complex.lean` and `proofs/Erdos67.erdos_67.variants.complex.R1.H2.R2.H1.lean`; none present. This checks file presence, not compilation or unpublished submissions. Full Lean files were not downloaded; pinned declaration records, frontier statements and indexed signatures are the source evidence. The problem API declaration list may be paginated; no claim of exhaustive alternative-route coverage is made. Pending submissions and desk availability were not checked. No claim or submission was made.
