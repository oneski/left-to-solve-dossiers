# Multiplicative order of 2 mod $2n+1$ — conjecture2

**Left to Solve ID** `OeisA2326.conjecture2`

## Summary

The root concerns the multiplicative order of 2 modulo odd moduli and its behavior across prime powers.

Formal target `OeisA2326.conjecture2`. [Pinned catalog Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OEIS/2326.lean#L96)

The root is imported by the checked reduction, which identifies the external declaration with `type_of%`. [#1035627] [Pinned Lean reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/OeisA2326.conjecture2.R2.lean#L42-L48) [Wiki problem](https://wiki.lefttosolve.com/api/problem/OeisA2326.conjecture2)

## Reduction tree

- `OeisA2326.conjecture2.R2` gives the conditional theorem `OMA.R_OeisA2326_conjecture2_R2.main`. [#1035627] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/OeisA2326.conjecture2.R2.lean#L42-L48)

  - The accepted solution supplies the input `OeisA2326.conjecture2.R2.H1`. [#268883] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/OeisA2326.conjecture2.R2.H1.lean#L117-L126)

  - The selected route reduces `OeisA2326.conjecture2.R2.H2` further. [#1035626]

- `OeisA2326.conjecture2.R2.H2.R1` gives the conditional theorem `OMA.R_OeisA2326_conjecture2_R2_H2_R1.main`. [#1035624] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/OeisA2326.conjecture2.R2.H2.R1.lean#L343-L354)

  - The accepted solution supplies the input `OeisA2326.conjecture2.R2.H2.R1.H1`. [#268906] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/OeisA2326.conjecture2.R2.H2.R1.H1.lean#L106-L124)

  - Input `OeisA2326.conjecture2.R2.H2.R1.H2` stays open on this route. [#1035623]

## Open hypotheses

- `OeisA2326.conjecture2.R2.H2.R1.H2` requests `OMA.R_OeisA2326_conjecture2_R2_H2_R1.H2`. [#1035623] [Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/OeisA2326.conjecture2.R2.H2.R1.lean#L340-L341)

```lean
∀ p : ℕ, p.Prime → 10 ^ 6 < p → p ^ 2 ∣ 2 ^ (p - 1) - 1 → ¬ p ^ 3 ∣ 2 ^ (p - 1) - 1
```

## Useful lemmas

- The exact discharge of `OeisA2326.conjecture2.R2.H1` fixes one input of the conditional chain. [#268883] [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/OeisA2326.conjecture2.R2.H1.lean#L117-L126)

- The exact discharge of `OeisA2326.conjecture2.R2.H2.R1.H1` fixes one input of the conditional chain. [#268906] [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/OeisA2326.conjecture2.R2.H2.R1.H1.lean#L106-L124)

### Proof lead

Unverified. The remaining claim excludes primes above a million at which the base-two Fermat quotient vanishes to order at least three. Analyze the mod-p³ lift directly, retaining the mod-p² antecedent. A finite search for such primes cannot settle the universal tail.

## Attempts and obstacles

The indexed failure queries returned no reports for the root or selected leaves.

### Verification

Checked 2026-12-10 against wiki index `c3af89f11f062f6a645ce4b08a52d443f2152a0e` and upstream main `ca3e2b6abc740cdcd591064dace6b33e4c102ae2`. The tree comparison included the exact root and selected leaf proof paths. The linked Lean declarations are pinned.
