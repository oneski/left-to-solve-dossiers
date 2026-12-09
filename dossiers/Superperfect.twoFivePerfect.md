# (m,k)-perfect numbers

**Left to Solve ID** `Superperfect.twoFivePerfect`

## Summary

There does not exist a $(2,5)$-perfect number

[Catalog declaration](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/Superperfectnumbers.lean#L45) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Superperfect.twoFivePerfect)

```lean
theorem twoFivePerfect : ¬ ∃ n, Nat.IsPerfectFor n 2 5
```

## Reduction tree

- `Superperfect.twoFivePerfect.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/Superperfect.twoFivePerfect.R1.lean#L21-L72) [#1042106] `Superperfect.twoFivePerfect` from `H1`, `H2`, `H3`.
  - `Superperfect.twoFivePerfect.R1.H1.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/Superperfect.twoFivePerfect.R1.H1.R1.lean#L28-L33) [#1042082] `Superperfect.twoFivePerfect.R1.H1` from `H1`, `H2`.
    - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/proofs/Superperfect.twoFivePerfect.R1.H1.R1.H1.lean#L188-L190) [#288029] supplies `Superperfect.twoFivePerfect.R1.H1.R1.H1`.
    - `Superperfect.twoFivePerfect.R1.H1.R1.H2.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/Superperfect.twoFivePerfect.R1.H1.R1.H2.R1.lean#L35-L36) [#1042079] `Superperfect.twoFivePerfect.R1.H1.R1.H2` from `H1`, `H2`.
      - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/proofs/Superperfect.twoFivePerfect.R1.H1.R1.H2.R1.H1.lean#L33-L112) [#288032] supplies `Superperfect.twoFivePerfect.R1.H1.R1.H2.R1.H1`.
      - `Superperfect.twoFivePerfect.R1.H1.R1.H2.R1.H2.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/Superperfect.twoFivePerfect.R1.H1.R1.H2.R1.H2.R1.lean#L32-L37) [#1042076] `Superperfect.twoFivePerfect.R1.H1.R1.H2.R1.H2` from `H1`, `H2`.
  - `Superperfect.twoFivePerfect.R1.H2.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/Superperfect.twoFivePerfect.R1.H2.R1.lean#L70-L122) [#1042096] `Superperfect.twoFivePerfect.R1.H2` from `H1`, `H2`.
    - `Superperfect.twoFivePerfect.R1.H2.R1.H1.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/Superperfect.twoFivePerfect.R1.H2.R1.H1.R1.lean#L33-L44) [#1042085] `Superperfect.twoFivePerfect.R1.H2.R1.H1` from `H1`, `H2`.
    - `Superperfect.twoFivePerfect.R1.H2.R1.H2.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/Superperfect.twoFivePerfect.R1.H2.R1.H2.R1.lean#L34-L41) [#1042088] `Superperfect.twoFivePerfect.R1.H2.R1.H2` from `H1`, `H2`.
  - `Superperfect.twoFivePerfect.R1.H3.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/Superperfect.twoFivePerfect.R1.H3.R1.lean#L25-L30) [#1042102] `Superperfect.twoFivePerfect.R1.H3` from `H1`, `H2`.
    - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/proofs/Superperfect.twoFivePerfect.R1.H3.R1.H1.lean#L211-L249) [#288040] supplies `Superperfect.twoFivePerfect.R1.H3.R1.H1`.
    - `Superperfect.twoFivePerfect.R1.H3.R1.H2.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/Superperfect.twoFivePerfect.R1.H3.R1.H2.R1.lean#L28-L34) [#1042099] `Superperfect.twoFivePerfect.R1.H3.R1.H2` from `H1`, `H2`.

## Open hypotheses

- `Superperfect.twoFivePerfect.R1.H1.R1.H2.R1.H2.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/Superperfect.twoFivePerfect.R1.H1.R1.H2.R1.H2.R1.lean#L19-L23) [#1042074]

```lean
∀ t u : ℕ, (10 * 1 + 1).Prime → (10 * 1 + 1).Coprime u → 1 < u →
    σ 1 (((2000 * (1 : ℕ) ^ 4 + 1000 * (1 : ℕ) ^ 3 + 200 * (1 : ℕ) ^ 2 + 20 * 1 + 1) *
      ∑ j ∈ Finset.range (t + 1), (10 * 1 + 1) ^ (5 * j)) * σ 1 u) ≠
      (10 * 1 + 1) ^ (5 * t + 4) * u
```

- `Superperfect.twoFivePerfect.R1.H1.R1.H2.R1.H2.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/Superperfect.twoFivePerfect.R1.H1.R1.H2.R1.H2.R1.lean#L26-L30) [#1042075]

```lean
∀ k t u : ℕ, 2 ≤ k → (10 * k + 1).Prime → (10 * k + 1).Coprime u → 1 < u →
    σ 1 (((2000 * k ^ 4 + 1000 * k ^ 3 + 200 * k ^ 2 + 20 * k + 1) *
      ∑ j ∈ Finset.range (t + 1), (10 * k + 1) ^ (5 * j)) * σ 1 u) ≠
      (10 * k + 1) ^ (5 * t + 4) * u
```

- `Superperfect.twoFivePerfect.R1.H2.R1.H1.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/Superperfect.twoFivePerfect.R1.H2.R1.H1.R1.lean#L17-L22) [#1042083]

```lean
∀ p u : ℕ, p.Prime → p.Coprime u → 0 < u → (p : ZMod 5) = 4 → u ≠ 1 →
    let n := (sigma 1 p / 5) * sigma 1 u
    (∀ q ∈ n.primeFactors, p ∣ sigma 1 (q ^ n.factorization q)) →
    (sigma 1 u : ZMod p) * ∏ q ∈ n.primeFactors, (q : ZMod p) = 5 →
    sigma 1 n ≠ p * u
```

- `Superperfect.twoFivePerfect.R1.H2.R1.H1.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/Superperfect.twoFivePerfect.R1.H2.R1.H1.R1.lean#L25-L31) [#1042084]

```lean
∀ p e u : ℕ, p.Prime → p.Coprime u → 0 < u → (p : ZMod 5) = 4 → 3 ≤ e → 2 ∣ e + 1 →
    (e ≠ 1 ∨ u ≠ 1) →
    let n := (sigma 1 (p ^ e) / 5) * sigma 1 u
    (∀ q ∈ n.primeFactors, p ∣ sigma 1 (q ^ n.factorization q)) →
    (sigma 1 u : ZMod p) * ∏ q ∈ n.primeFactors, (q : ZMod p) = 5 →
    sigma 1 n ≠ p ^ e * u
```

- `Superperfect.twoFivePerfect.R1.H2.R1.H2.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/Superperfect.twoFivePerfect.R1.H2.R1.H2.R1.lean#L17-L23) [#1042086]

```lean
∀ p u q : ℕ, p.Prime → p.Coprime u → 0 < u → (p : ZMod 5) = 4 →
    let n := (sigma 1 p / 5) * sigma 1 u
    let a := n.factorization q
    let s := sigma 1 (q ^ a)
    q ∈ n.primeFactors → ¬ p ∣ s → s ∣ u →
    sigma 1 (n / q ^ a) ≠ p * (u / s)
```

- `Superperfect.twoFivePerfect.R1.H2.R1.H2.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/Superperfect.twoFivePerfect.R1.H2.R1.H2.R1.lean#L26-L32) [#1042087]

```lean
∀ p e u q : ℕ, p.Prime → p.Coprime u → 0 < u → (p : ZMod 5) = 4 → 3 ≤ e → 2 ∣ e + 1 →
    let n := (sigma 1 (p ^ e) / 5) * sigma 1 u
    let a := n.factorization q
    let s := sigma 1 (q ^ a)
    q ∈ n.primeFactors → ¬ p ∣ s → s ∣ u →
    sigma 1 (n / q ^ a) ≠ p ^ e * (u / s)
```

- `Superperfect.twoFivePerfect.R1.H3.R1.H2.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/Superperfect.twoFivePerfect.R1.H3.R1.H2.R1.lean#L17-L20) [#1042097]

```lean
∀ p u : ℕ, p.Prime → p.Coprime u → 1 < u →
    ((p : ZMod 5) = 2 ∨ (p : ZMod 5) = 3) →
    sigma 1 ((sigma 1 (p ^ 3) / 5) * sigma 1 u) ≠ p ^ 3 * u
```

- `Superperfect.twoFivePerfect.R1.H3.R1.H2.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/1a6c937364b71edcd74d25f35431fd7518557c19/reductions/Superperfect.twoFivePerfect.R1.H3.R1.H2.R1.lean#L23-L26) [#1042098]

```lean
∀ p e u : ℕ, p.Prime → p.Coprime u → 1 < u →
    ((p : ZMod 5) = 2 ∨ (p : ZMod 5) = 3) → 7 ≤ e → 4 ∣ e + 1 →
    sigma 1 ((sigma 1 (p ^ e) / 5) * sigma 1 u) ≠ p ^ e * u
```

## Useful lemmas

The pinned route gives the checked local lemmas and their import context.

## Attempts and obstacles

The wiki failure index returned no reports for the root or the listed open hypotheses.

### Proof lead

`Superperfect.twoFivePerfect.R1.H3.R1.H2.R1.H1`. For p≡2 or 3 modulo 5, factor σ(p³) as (p+1)(p²+1), verify divisibility by 5 in the permitted classes and normalize the division before analyzing σ of the remaining product under p.Coprime u.

### Source checks

Verified 2026-12-09 against wiki index `1a6c937364b71edcd74d25f35431fd7518557c19` and [upstream proof tree](https://github.com/lefttosolve2/open-math-agents/tree/9f353bfc6024a310b7586118040c46a0832635f4/proofs), revision `9f353bfc6024a310b7586118040c46a0832635f4`. Exact proof paths checked: `proofs/Superperfect.twoFivePerfect.R1.H1.R1.H2.R1.H2.R1.H1.lean`, `proofs/Superperfect.twoFivePerfect.R1.H1.R1.H2.R1.H2.R1.H2.lean`, `proofs/Superperfect.twoFivePerfect.R1.H2.R1.H1.R1.H1.lean`, `proofs/Superperfect.twoFivePerfect.R1.H2.R1.H1.R1.H2.lean`, `proofs/Superperfect.twoFivePerfect.R1.H2.R1.H2.R1.H1.lean`, `proofs/Superperfect.twoFivePerfect.R1.H2.R1.H2.R1.H2.lean`, `proofs/Superperfect.twoFivePerfect.R1.H3.R1.H2.R1.H1.lean`, `proofs/Superperfect.twoFivePerfect.R1.H3.R1.H2.R1.H2.lean`, `proofs/Superperfect.twoFivePerfect.lean`.
