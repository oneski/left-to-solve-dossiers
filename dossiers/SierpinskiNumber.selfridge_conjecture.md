# The Sierpiński problem (Selfridge's conjecture).

**Left to Solve ID** `SierpinskiNumber.selfridge_conjecture`

## Summary

**The Sierpiński problem (Selfridge's conjecture).** Is 78557 the smallest Sierpiński number?

[Catalog declaration](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/SierpinskiNumber.lean#L87) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/SierpinskiNumber.selfridge_conjecture)

```lean
theorem selfridge_conjecture :
    IsLeast {k | k.IsSierpinskiNumber} 78557
```

## Reduction tree

- `SierpinskiNumber.selfridge_conjecture.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/SierpinskiNumber.selfridge_conjecture.R1.lean#L41-L57) [#1041396] `SierpinskiNumber.selfridge_conjecture` from `H1`, `H2`, `H3`.
  - `SierpinskiNumber.selfridge_conjecture.R1.H1.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/SierpinskiNumber.selfridge_conjecture.R1.H1.R1.lean#L60-L77) [#1041387] `SierpinskiNumber.selfridge_conjecture.R1.H1` from `H1`, `H2`, `H3`, `H4`.
    - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/proofs/SierpinskiNumber.selfridge_conjecture.R1.H1.R1.H1.lean#L417) supplies `SierpinskiNumber.selfridge_conjecture.R1.H1.R1.H1`.
    - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/proofs/SierpinskiNumber.selfridge_conjecture.R1.H1.R1.H2.lean#L349-L423) [#287030] supplies `SierpinskiNumber.selfridge_conjecture.R1.H1.R1.H2`.
    - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/proofs/SierpinskiNumber.selfridge_conjecture.R1.H1.R1.H3.lean#L218-L251) [#287068] supplies `SierpinskiNumber.selfridge_conjecture.R1.H1.R1.H3`.
  - `SierpinskiNumber.selfridge_conjecture.R1.H3.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/SierpinskiNumber.selfridge_conjecture.R1.H3.R1.lean#L128-L151) [#1041392] `SierpinskiNumber.selfridge_conjecture.R1.H3` from `H1`, `H2`, `H3`.

## Open hypotheses

- `SierpinskiNumber.selfridge_conjecture.R1.H1.R1.H4` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/SierpinskiNumber.selfridge_conjecture.R1.H1.R1.lean#L56-L58) [#1041386]

```lean
∀ k ∈ ([4847,5359,7013,19249,25819,27653,27923,28433,33661,34999,39781,44131,46157,46187,46471,
      48833,54767,59569,60443,60541,65567,69109,74269] : List ℕ), ∃ n : ℕ, (k * 2 ^ n + 1).Prime
```

- `SierpinskiNumber.selfridge_conjecture.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/SierpinskiNumber.selfridge_conjecture.R1.lean#L35-L35) [#1041394]

```lean
∃ n : ℕ, (10223 * 2 ^ n + 1).Prime
```

- `SierpinskiNumber.selfridge_conjecture.R1.H3.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/SierpinskiNumber.selfridge_conjecture.R1.H3.R1.lean#L115-L116) [#1041389]

```lean
∃ n a : ℕ, 17 ≤ n ∧ n % 4 = 0 ∧ (21181 * 2 ^ n + 1) ∣ a ^ (21181 * 2 ^ (n - 1)) + 1
```

- `SierpinskiNumber.selfridge_conjecture.R1.H3.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/SierpinskiNumber.selfridge_conjecture.R1.H3.R1.lean#L119-L121) [#1041390]

```lean
∀ k ∈ ({22699, 55459} : Finset ℕ),
    ∃ n a : ℕ, 17 ≤ n ∧ n % 4 = 2 ∧ (k * 2 ^ n + 1) ∣ a ^ (k * 2 ^ (n - 1)) + 1
```

- `SierpinskiNumber.selfridge_conjecture.R1.H3.R1.H3` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/SierpinskiNumber.selfridge_conjecture.R1.H3.R1.lean#L124-L126) [#1041391]

```lean
∀ k ∈ ({24737, 67607} : Finset ℕ),
    ∃ n a : ℕ, 17 ≤ n ∧ n % 4 = 3 ∧ (k * 2 ^ n + 1) ∣ a ^ (k * 2 ^ (n - 1)) + 1
```

## Useful lemmas

The pinned route gives the checked local lemmas and their import context.

## Attempts and obstacles

The wiki failure index returned no reports for the root or the listed open hypotheses.

### Proof lead

`SierpinskiNumber.selfridge_conjecture.R1.H2`. For a candidate n, a Proth-type certificate should prove primality of the exact integer 10223·2^n+1. Check the theorem’s inequality and odd-multiplier hypotheses for that n and certify the modular exponentiation in Lean.

### Source checks

Verified 2026-12-09 against wiki index `1a6c937364b71edcd74d25f35431fd7518557c19` and [upstream proof tree](https://github.com/lefttosolve2/open-math-agents/tree/9f353bfc6024a310b7586118040c46a0832635f4/proofs), revision `9f353bfc6024a310b7586118040c46a0832635f4`. Exact proof paths checked: `proofs/SierpinskiNumber.selfridge_conjecture.R1.H1.R1.H4.lean`, `proofs/SierpinskiNumber.selfridge_conjecture.R1.H2.lean`, `proofs/SierpinskiNumber.selfridge_conjecture.R1.H3.R1.H1.lean`, `proofs/SierpinskiNumber.selfridge_conjecture.R1.H3.R1.H2.lean`, `proofs/SierpinskiNumber.selfridge_conjecture.R1.H3.R1.H3.lean`, `proofs/SierpinskiNumber.selfridge_conjecture.lean`.
