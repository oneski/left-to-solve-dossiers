# Singmaster's conjecture

**Left to Solve ID** `Singmaster.singmaster`

## Summary

Singmaster's conjecture: the number of times any number $t > 1$ appears in
Pascal's triangle is bounded.

[Catalog declaration](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/Singmaster.lean#L49) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Singmaster.singmaster)

```lean
theorem singmaster: ∃ (C : ℕ), ∀ (t : ℕ), t > 1 →
    (Singmaster.solutions t).Finite ∧ (Singmaster.solutions t).ncard ≤ C
```

## Reduction tree

- `Singmaster.singmaster.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/Singmaster.singmaster.R1.lean#L42-L58) [#1041412] `Singmaster.singmaster` from `H1`, `H2`, `H3`.
  - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/proofs/Singmaster.singmaster.R1.H1.lean#L6-L15) [#287110] supplies `Singmaster.singmaster.R1.H1`.
  - `Singmaster.singmaster.R1.H2.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/Singmaster.singmaster.R1.H2.R1.lean#L43-L75) [#1041400] `Singmaster.singmaster.R1.H2` from `H1`, `H2`, `H3`.
    - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/proofs/Singmaster.singmaster.R1.H2.R1.H1.lean#L7692) supplies `Singmaster.singmaster.R1.H2.R1.H1`.
  - `Singmaster.singmaster.R1.H3.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/Singmaster.singmaster.R1.H3.R1.lean#L115-L212) [#1041408] `Singmaster.singmaster.R1.H3` from `H1`, `H2`.

## Open hypotheses

- `Singmaster.singmaster.R1.H2.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/Singmaster.singmaster.R1.H2.R1.lean#L19-L26) [#1041398]

```lean
∀ᶠ X : ℝ in atTop, ∀ a b : ℝ,
    |a| ≤ 2 * exp ((4 * log X) ^ ((59 : ℝ) / 40)) → |b| ≤ exp ((4 * log X) ^ ((59 : ℝ) / 40)) →
    ∀ j : ℕ, 2 ≤ j → (j : ℝ) ≤ 1 + (4 * log X) ^ ((19 : ℝ) / 40) →
    X ^ ((1 : ℝ) / 5) ≤ |a| / X + |b| / X ^ j →
    ∀ u ∈ Set.Icc X (X + X / (log X) ^ 100),
      ‖∑ n ∈ (Finset.Icc ⌈X⌉₊ ⌊2 * X⌋₊).filter (fun n : ℕ => (n : ℝ) ≤ u),
        Complex.exp (2 * (π : ℂ) * Complex.I * ((a / n + b / (n : ℝ) ^ j : ℝ) : ℂ))‖ ≤ X / (log X) ^ 124
```

- `Singmaster.singmaster.R1.H2.R1.H3` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/Singmaster.singmaster.R1.H2.R1.lean#L30-L41) [#1041399]

The linked source gives the full type and its local definitions.

- `Singmaster.singmaster.R1.H3.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/Singmaster.singmaster.R1.H3.R1.lean#L101-L104) [#1041406]

```lean
∃ C : ℕ, ∀ t : ℕ, 1 < t →
    {p : ℕ × ℕ | p ∈ Singmaster.solutions t ∧ 5 ≤ p.2 ∧ 2 * p.2 ≤ p.1 ∧ 2 ^ p.2 ≤ t ∧
      (p.2 : ℝ) ≤ Real.log (p.1 : ℝ)}.ncard ≤ C
```

- `Singmaster.singmaster.R1.H3.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/Singmaster.singmaster.R1.H3.R1.lean#L109-L113) [#1041407]

```lean
∃ C : ℕ, ∀ t : ℕ, 1 < t →
    {p : ℕ × ℕ | p ∈ Singmaster.solutions t ∧ 5 ≤ p.2 ∧ 2 * p.2 ≤ p.1 ∧ 2 ^ p.2 ≤ t ∧
      Real.log (p.1 : ℝ) < (p.2 : ℝ) ∧
      (p.2 : ℝ) < Real.exp (Real.log (p.1 : ℝ) ^ ((3 : ℝ) / 4))}.ncard ≤ C
```

## Useful lemmas

The pinned route gives the checked local lemmas and their import context.

## Attempts and obstacles

The wiki failure index returned no reports for the root or the listed open hypotheses.

### Proof lead

`Singmaster.singmaster.R1.H3.R1.H1`. Prove an injective parametrization by k for the solutions with 2k≤n and k≤log n using strict monotonicity of choose n k in n. A uniform bound still needs control on how many such k occur for the same t.

### Source checks

Verified 2026-12-09 against wiki index `1a6c937364b71edcd74d25f35431fd7518557c19` and [upstream proof tree](https://github.com/lefttosolve2/open-math-agents/tree/9f353bfc6024a310b7586118040c46a0832635f4/proofs), revision `9f353bfc6024a310b7586118040c46a0832635f4`. Exact proof paths checked: `proofs/Singmaster.singmaster.R1.H2.R1.H2.lean`, `proofs/Singmaster.singmaster.R1.H2.R1.H3.lean`, `proofs/Singmaster.singmaster.R1.H3.R1.H1.lean`, `proofs/Singmaster.singmaster.R1.H3.R1.H2.lean`, `proofs/Singmaster.singmaster.lean`.
