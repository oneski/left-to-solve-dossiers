# Green's Open Problem 64 — p sub one

**Left to Solve ID** `Green64.green_64.variants.p_sub_one`

## Summary

There should be infinitely many primes p for which Ω(p−1) is odd. The remaining branch asks for odd m with 2m+1 prime and Ω(m) even. [Pinned root](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/64.lean#L73) [Wiki problem](https://wiki.lefttosolve.com/api/problem/Green64.green_64.variants.p_sub_one)

```lean
theorem green_64.variants.p_sub_one :
    {p : ℕ | p.Prime ∧ Odd (Ω (p - 1))}.Infinite
```

## Reduction tree

- `Green64.green_64.variants.p_sub_one.R2` derives `Green64.green_64.variants.p_sub_one` from its inputs. [#962849] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Green64.green_64.variants.p_sub_one.R2.lean#L25-L35)

## Open hypotheses

[Current frontier](https://wiki.lefttosolve.com/api/frontier/Green64.green_64.variants.p_sub_one)

- `Green64.green_64.variants.p_sub_one.R2.H1` is indexed open. [#962847] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Green64.green_64.variants.p_sub_one.R2.lean#L19-L20)

```lean
{m : ℕ | Odd m ∧ (2 * m + 1).Prime ∧ Even (Ω m)}.Infinite
```

## Useful lemmas

- Accepted proof for `Green64.green_64.variants.p_sub_one.R2.H2`. [#231087] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/proofs/Green64.green_64.variants.p_sub_one.R2.H2.lean#L15-L26) `∀ m : ℕ, Odd m → Even (Ω m) → Odd (Ω ((2 * m + 1) - 1))`

## Attempts and obstacles

The root and displayed leaf failure histories returned no reports. [Failure history](https://wiki.lefttosolve.com/api/failures?target=Green64.green_64.variants.p_sub_one)

### Proof lead

Rewrite the parity selector on odd m as the indicator (1+λ(m))/2, where λ(m)=(-1)^Ω(m). The unconditional prime count in the class p≡3 mod 4 supplies the total mass; the missing estimate is a signed average at the shifted prime arguments strong enough to leave unbounded mass with λ=1. An almost-prime bound that loses parity does not establish the claim. This is a proposed approach.

### Verification

Checked 2026-12-09 against wiki index `6b0658b70e2ecb29d81e8b29ceff156f30b508ba` and upstream main `62f5512761de50b128033827dc9056b2fbf014c1`. The root and displayed frontier proof paths were absent on that main revision: `proofs/Green64.green_64.variants.p_sub_one.lean`, `proofs/Green64.green_64.variants.p_sub_one.R2.H1.lean`. The exact goals were checked against their Lean declaration records. No new Lean proof was checked.
