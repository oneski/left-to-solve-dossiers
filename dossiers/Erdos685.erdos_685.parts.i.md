# Erdős Problem 685 — i

**Left to Solve ID** `Erdos685.erdos_685.parts.i`

Estimate the number of distinct prime factors of binomial coefficients. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/685.lean#L54) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos685.erdos_685.parts.i)

Root goal, for orientation:

```lean
theorem erdos_685.parts.i :
    ∀ ε > (0 : ℝ), ∀ δ > (0 : ℝ), ∀ᶠ n : ℕ in atTop, ∀ k : ℕ,
      (n : ℝ) ^ ε < (k : ℝ) → (k : ℝ) ≤ (n : ℝ) ^ (1 - ε) →
        |(ω (n.choose k) : ℝ) - (k : ℝ) * primeRecipSum k n| ≤
          δ * ((k : ℝ) * primeRecipSum k n)
```

## Reduction and accepted work

The selected route uses these conditional reduction records; shared prefixes indicate branches, not a single linear implication: [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos685.erdos_685.parts.i.R1.lean)

The selected route lists its open inputs below.

Indexed proved ingredients on the selected route (their signatures describe the contribution; they do not close the open inputs):

- [OMA.R_Erdos685_erdos_685_parts_i_R1.main](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Erdos685.erdos_685.parts.i.R1.lean#L24-L33): `H1 → H2 → type_of% @Erdos685.erdos_685.parts.i`.

## Remaining Lean goal

- `Erdos685.erdos_685.parts.i.R1.H1` · [Lean declaration 915475](https://wiki.lefttosolve.com/api/decl/915475).

```lean
∀ ε > (0 : ℝ), ∀ δ > (0 : ℝ), ∀ᶠ n : ℕ in atTop, ∀ k : ℕ, (n : ℝ) ^ ε < (k : ℝ) → (k : ℝ) ≤ (n : ℝ) ^ (1 - ε) → (ω (n.choose k) : ℝ) ≤ (1 + δ) * ((k : ℝ) * primeRecipSum k n)
```
- `Erdos685.erdos_685.parts.i.R1.H2` · [Lean declaration 915476](https://wiki.lefttosolve.com/api/decl/915476).

```lean
∀ ε > (0 : ℝ), ∀ δ > (0 : ℝ), ∀ᶠ n : ℕ in atTop, ∀ k : ℕ, (n : ℝ) ^ ε < (k : ℝ) → (k : ℝ) ≤ (n : ℝ) ^ (1 - ε) → (1 - δ) * ((k : ℝ) * primeRecipSum k n) ≤ (ω (n.choose k) : ℝ)
```

## Proof lead

Express ω(n.choose k) as a sum of indicators over primes and use factorial valuations to characterize each indicator. Compare that sum with k*primeRecipSum k n uniformly on n^ε<k≤n^(1-ε), proving upper and lower errors separately. The needed error is relative and uniform in k; a pointwise asymptotic is insufficient. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Erdos685.erdos_685.parts.i.lean`, `proofs/Erdos685.erdos_685.parts.i.R1.H1.lean`, `proofs/Erdos685.erdos_685.parts.i.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. Full source bodies were not downloaded; the linked declaration records and pinned reductions are the evidence used. No new computation or Lean check was run, and no pending-submission or desk-availability check was made. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos685.erdos_685.parts.i)
