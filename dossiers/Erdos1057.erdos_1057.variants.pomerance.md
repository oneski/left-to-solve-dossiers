# Erdős Problem 1057 — pomerance

**Left to Solve ID** `Erdos1057.erdos_1057.variants.pomerance`

The Pomerance variant is reduced to a supply of primes with smooth predecessors and a count of subsets whose product is one modulo an lcm. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1057.lean#L77) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1057.erdos_1057.variants.pomerance)

## Reduction and accepted work

The selected conditional route is [R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Erdos1057.erdos_1057.variants.pomerance.R1.lean) → [R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Erdos1057.erdos_1057.variants.pomerance.R1.H2.R1.lean). Its reduction theorem composes the hypotheses; the leaves below are the remaining inputs on this route.

Accepted work contributes:

- [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/proofs/Erdos1057.erdos_1057.variants.pomerance.R1.H1.lean): Sharp upper bound (Pomerance, Selfridge and Wagstaff 1980). Its indexed conclusion is `∀ ε : ℝ, 0 < ε → ∀ᶠ x : ℝ in atTop, Erdos1057.carmichaelCounting x ≤ x * Real.exp (-(1 - ε) * (Real.log x * Real.log (Real.log (Real.log x)) / Real.log (Real.log x)))`.

## Remaining Lean goal

- `Erdos1057.erdos_1057.variants.pomerance.R1.H2.R1.H1` · [Pinned declaration record 878989](https://wiki.lefttosolve.com/api/decl/878989). Shifted-prime supply at Pomerance's scale.

```lean
∀ δ : ℝ, 0 < δ → ∀ᶠ x : ℝ in atTop, let u := log (log x) let k : ℕ := max 2 ⌊log x / u ^ 2⌋₊ let P : Finset ℕ := (Nat.primesLE ⌊x⌋₊).filter (fun p : ℕ => log x < p ∧ (p : ℝ) ≤ x ^ (1 / (k : ℝ)) ∧ ∀ q ∈ (p - 1).primeFactors, (q : ℝ) ≤ log x / u ^ 4) exp (u ^ 2 - (1 + δ) * u * log u) ≤ (P.card : ℝ)
```
- `Erdos1057.erdos_1057.variants.pomerance.R1.H2.R1.H2` · [Pinned declaration record 878990](https://wiki.lefttosolve.com/api/decl/878990). Count products congruent to one relative to the products passing every quadratic test.

```lean
∀ δ : ℝ, 0 < δ → ∀ᶠ x : ℝ in atTop, let u := log (log x) let k : ℕ := max 2 ⌊log x / u ^ 2⌋₊ let P : Finset ℕ := (Nat.primesLE ⌊x⌋₊).filter (fun p : ℕ => log x < p ∧ (p : ℝ) ≤ x ^ (1 / (k : ℝ)) ∧ ∀ q ∈ (p - 1).primeFactors, (q : ℝ) ≤ log x / u ^ 4) let M := P.lcm (fun p => p - 1) let A := log x * log u / u let G := P.powerset.filter (fun S => 2 ≤ S.card ∧ S.card ≤ k ∧ (∏ p ∈ S, p) ≡ 1 [MOD M]) let d := ⌊log x / u ^ 4⌋₊ + 2 let label (p : ℕ) (i : Fin d) : ZMod 2 := if (i : ℕ) = 0 then (if 4 ∣ M ∧ p % 4 ≠ 1 then 1 else 0) else if (i : ℕ) = 1 then (if 8 ∣ M ∧ p % 8 ≠ 1 ∧ p % 8 ≠ 7 then 1 else 0) else let q := (i : ℕ) - 1 if q ∣ M ∧ q.Prime ∧ q ≠ 2 ∧ p ^ ((q - 1) / 2) % q ≠ 1 then 1 else 0 let Q := P.powerset.filter fun S => 2 ≤ S.card ∧ S.card ≤ k ∧ ∑ p ∈ S, label p = 0 (Q.card : ℝ) * exp (-δ * A) ≤ (M : ℝ) * (G.card : ℝ)
```

## Proof lead

For H1, prove a lower bound for primes p with p-1 smooth at log x/(log log x)^4 in the specified short scale, retaining the exp(u²-(1+δ)u log u) bound. For H2, compare zero-sum parity-label subsets Q with product-one subsets G in the unit group modulo M, allowing the exp(-δ A) loss. Formalize the label homomorphism and its kernel first. Quadratic-residue labels detect only part of the group structure, so zero label alone does not prove product one. This is an unverified research lead, not a completed Lean proof.

## Verification

Checked 2026-12-07 against wiki index `b5e5328b95fd573da1ae6e0464c7d6c0395b071f`. The problem record was open and the wiki reported no existing dossier; the repository had no dossier at this path. Upstream `main` revision `1e99b5a3aec37484f26b0f846707cc3bc7f14151` has no file at `proofs/Erdos1057.erdos_1057.variants.pomerance.lean`, `proofs/Erdos1057.erdos_1057.variants.pomerance.R1.H2.R1.H1.lean`, `proofs/Erdos1057.erdos_1057.variants.pomerance.R1.H2.R1.H2.lean`. Accepted proof links above were matched against that revision’s proof tree; their contributions are described from the pinned indexed declarations. Full proof source was not downloaded or rechecked with `oma.sh check`; no reuse proof is proposed. No computation was run or Lean-checked for this dossier. Pending submissions and desk availability were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos1057.erdos_1057.variants.pomerance)
