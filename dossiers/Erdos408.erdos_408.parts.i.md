# Erdős Problem 408 — i

**Left to Solve ID** `Erdos408.erdos_408.parts.i`

## Summary

Let $\phi(n)$ be the Euler totient function and $\phi_k(n)$ be the iterated $\phi$ function, so
that $\phi_1(n)=\phi(n)$ and $\phi_k(n)=\phi(\phi_{k-1}(n))$. Let
$$f(n) = \min\{k : \phi_k(n)=1\}.$$
Does $f(n)/\log n$ have a distribution function?

[Catalog declaration](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/408.lean#L118) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos408.erdos_408.parts.i)

```lean
theorem erdos_408.parts.i :
    ∃ F : ℝ → ℝ, Monotone F ∧ Tendsto F atBot (𝓝 0) ∧ Tendsto F atTop (𝓝 1) ∧
      ∀ c : ℝ, ContinuousAt F c →
        {n : ℕ | (f n : ℝ) / Real.log n ≤ c}.HasDensity (F c)
```

## Reduction tree

- `Erdos408.erdos_408.parts.i.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos408.erdos_408.parts.i.R1.lean#L27-L134) [#1287167] `Erdos408.erdos_408.parts.i` from `H1`, `H2`.

## Open hypotheses

- `Erdos408.erdos_408.parts.i.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos408.erdos_408.parts.i.R1.lean#L21-L22) [#1287165]

```lean
∀ q : ℚ, ∃ d : ℝ, {n : ℕ | (Erdos408.f n : ℝ) / Real.log n ≤ (q : ℝ)}.HasDensity d
```

- `Erdos408.erdos_408.parts.i.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos408.erdos_408.parts.i.R1.lean#L24-L25) [#1287166]

```lean
∃ M : ℝ, ∀ n : ℕ, 2 ≤ n → (Erdos408.f n : ℝ) ≤ M * Real.log n
```

## Useful lemmas

The pinned route gives the checked local lemmas and their import context.

## Attempts and obstacles

The wiki failure index returned no reports for the root or the listed open hypotheses.

### Proof lead

`Erdos408.erdos_408.parts.i.R1.H2`. Open the catalog definition of f and bound its admissible indices by a logarithmic function. Isolate the passage from a bound in an integer logarithm base to M times Real.log n for all n ≥ 2.

### Source checks

Verified 2026-12-09 against wiki index `9681a5ebe2166ef749bd06d97a618c3c0bc37ab1` and [upstream proof tree](https://github.com/lefttosolve2/open-math-agents/tree/adc09a23e6642f3916e3e81aecd289b2463d0dcc/proofs), revision `adc09a23e6642f3916e3e81aecd289b2463d0dcc`. Exact proof paths checked: `proofs/Erdos408.erdos_408.parts.i.R1.H1.lean`, `proofs/Erdos408.erdos_408.parts.i.R1.H2.lean`, `proofs/Erdos408.erdos_408.parts.i.lean`.
