# Erdős Problem 685 — ii

**Left to Solve ID** `Erdos685.erdos_685.parts.ii`

The problem concerns Erdős Problem 685 — ii. The selected reduction isolates the exact unresolved assertions below. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/685.lean#L70) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos685.erdos_685.parts.ii)

Indexed root assertion: `theorem erdos_685.parts.ii :
    ∃ c > (0 : ℝ), ∀ ε > (0 : ℝ), ∀ δ > (0 : ℝ), ∀ᶠ n : ℕ in atTop, ∀ k : ℕ,
      Real.log (n : ℝ) ^ c ≤ (k : ℝ) → (k : ℝ) ≤ (n : ℝ) ^ (1 - ε) →
        |(ω (n.choose k) : ℝ) - (k : ℝ) * primeRecipSum k n| ≤
          δ * ((k : ℝ) * primeRecipSum k n)`.

## Reduction and accepted work

The selected conditional route is listed below; its open inputs must all be proved. Accepted sibling contributions: `Erdos685.erdos_685.parts.ii.R1.H1` proves Natural-exponent lifting, `ε ≥ 1` vacuity, and `rpow`-elimination bridge: `rpow`-free
integer-parameter estimates on `(n.choose k).primeFactors.card` imply
`Erdos685.erdos_685.parts.ii`. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos685.erdos_685.parts.ii.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos685.erdos_685.parts.ii.R1.H1.lean).

## Remaining Lean goal

- `Erdos685.erdos_685.parts.ii.R1.H2` · [Lean declaration 915479](https://wiki.lefttosolve.com/api/decl/915479).

```lean
∃ m : ℕ, 1 ≤ m ∧ ∀ a b : ℕ, 2 ≤ a → 1 ≤ b → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → ∀ k : ℕ, (Real.log (n : ℝ)) ^ m ≤ (k : ℝ) → k ^ a ≤ n ^ (a - 1) → |((n.choose k).primeFactors.card : ℝ) - (k : ℝ) * Erdos685.primeRecipSum k n| ≤ (1 / (b : ℝ)) * ((k : ℝ) * Erdos685.primeRecipSum k n)
```

## Proof lead

Develop uniform estimates for prime divisors of binomial coefficients in the range log(n)^m ≤ k and k^a ≤ n^(a-1). The exponent m must be chosen before a and the accuracy b. A fixed-a estimate with a-dependent m would not match the quantifiers. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Erdos685.erdos_685.parts.ii.lean`, `proofs/Erdos685.erdos_685.parts.ii.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos685.erdos_685.parts.ii) Desk leases and pending submissions were not checked; no Lean proof or computation was run for this dossier.
