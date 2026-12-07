# Shanks's asymptotic conjecture for maximal prime gaps — record indices

**Left to Solve ID** `MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices`

Prove the proposed logarithm-squared asymptotic for maximal prime gaps at record indices. The route requires both an eventual upper bound and sufficiently frequent near-extremal gaps. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/MaximalPrimeGap.lean#L104) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices)

## Reduction and accepted work

The selected route is conditional: its reduction theorems derive the parent from the listed hypotheses; they do not prove those hypotheses. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices.R1.lean)

The selected route lists its open inputs below.

## Remaining Lean goal

- `MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices.R1.H1` · [Lean declaration 933736](https://wiki.lefttosolve.com/api/decl/933736).

```lean
∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, (primeGap n : ℝ) ≤ (1 + ε) * (Real.log (Nat.nth Nat.Prime n : ℝ)) ^ 2
```
- `MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices.R1.H2` · [Lean declaration 933737](https://wiki.lefttosolve.com/api/decl/933737).

```lean
∀ θ : ℝ, 0 < θ → θ < 1 → ∀ δ : ℝ, 0 < δ → δ < 1 → ∀ᶠ x : ℝ in atTop, ∃ n : ℕ, x ^ θ ≤ (Nat.nth Nat.Prime n : ℝ) ∧ (Nat.nth Nat.Prime n : ℝ) ≤ x ∧ (1 - δ) * (Real.log (Nat.nth Nat.Prime n : ℝ)) ^ 2 ≤ (primeGap n : ℝ)
```

## Proof lead

H1 asks for an eventual upper bound of (1+ε)log²(p) for every prime gap. H2 asks for near-log² gaps in every power-length multiplicative window [x^θ,x]. Prove a record-selection lemma only after obtaining these two quantitative inputs; neither ordinary unbounded gaps nor a global limsup statement supplies H2. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices.lean`, `proofs/MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices.R1.H1.lean`, `proofs/MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices)
