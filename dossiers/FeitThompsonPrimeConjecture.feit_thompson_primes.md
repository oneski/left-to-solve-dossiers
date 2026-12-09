# Feit-Thompson conjecture on primes

**Left to Solve ID** `FeitThompsonPrimeConjecture.feit_thompson_primes`

## Summary

For primes p<q, the first geometric quotient in the Feit–Thompson prime conjecture should fail to divide the second. The remaining branch assumes every prime factor of the first sum is 1 modulo q. [Pinned root](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/FeitThompsonPrimeConjecture.lean#L34) [Wiki problem](https://wiki.lefttosolve.com/api/problem/FeitThompsonPrimeConjecture.feit_thompson_primes)

```lean
theorem feit_thompson_primes (p q : ℕ) (hp : p.Prime) (hq : q.Prime) (h : p < q) :
    ¬ (q ^ p - 1) / (q - 1) ∣ (p ^ q - 1) / (p - 1)
```

## Reduction tree

- `FeitThompsonPrimeConjecture.feit_thompson_primes.R1` derives `FeitThompsonPrimeConjecture.feit_thompson_primes` from its inputs. [#958855] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/FeitThompsonPrimeConjecture.feit_thompson_primes.R1.lean#L30-L36)
- `FeitThompsonPrimeConjecture.feit_thompson_primes.R1.H3.R1` derives `FeitThompsonPrimeConjecture.feit_thompson_primes.R1.H3` from its inputs. [#958839] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/FeitThompsonPrimeConjecture.feit_thompson_primes.R1.H3.R1.lean#L26-L33)
- `FeitThompsonPrimeConjecture.feit_thompson_primes.R1.H3.R1.H2.R1` derives `FeitThompsonPrimeConjecture.feit_thompson_primes.R1.H3.R1.H2` from its inputs. [#958836] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/FeitThompsonPrimeConjecture.feit_thompson_primes.R1.H3.R1.H2.R1.lean#L32-L33)

## Open hypotheses

[Current frontier](https://wiki.lefttosolve.com/api/frontier/FeitThompsonPrimeConjecture.feit_thompson_primes)

- `FeitThompsonPrimeConjecture.feit_thompson_primes.R1.H3.R1.H2.R1.H2` is indexed open. [#958835] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/FeitThompsonPrimeConjecture.feit_thompson_primes.R1.H3.R1.H2.R1.lean#L26-L30)

```lean
∀ (p q : ℕ), 3 ≤ p → p.Prime → q.Prime → p < q → q % p ≠ 1 → ¬ (p % 4 = 3 ∧ q % 4 = 1) → (∀ r : ℕ, r.Prime → r ∣ ∑ i ∈ Finset.range p, q ^ i → q ∣ r - 1) → ¬ (∑ i ∈ Finset.range p, q ^ i) ∣ (∑ j ∈ Finset.range q, p ^ j)
```

## Useful lemmas

- Accepted proof for `FeitThompsonPrimeConjecture.feit_thompson_primes.R1.H1`. [#1312762] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/proofs/FeitThompsonPrimeConjecture.feit_thompson_primes.R1.H1.lean#L38-L39) The case q % p = 1: then p divides the first quotient but not the second.
- Accepted proof for `FeitThompsonPrimeConjecture.feit_thompson_primes.R1.H2`. [#220465] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/proofs/FeitThompsonPrimeConjecture.feit_thompson_primes.R1.H2.lean#L72-L74) The case q % p ≠ 1, p % 4 = 3, q % 4 = 1: excluded by Jacobi reciprocity.
- Accepted proof for `FeitThompsonPrimeConjecture.feit_thompson_primes.R1.H3.R1.H1`. [#220468] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/proofs/FeitThompsonPrimeConjecture.feit_thompson_primes.R1.H3.R1.H1.lean#L54-L56) Class S: N has a prime factor r with q not dividing r - 1.
- Accepted proof for `FeitThompsonPrimeConjecture.feit_thompson_primes.R1.H3.R1.H2.R1.H1`. [#1312763] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/proofs/FeitThompsonPrimeConjecture.feit_thompson_primes.R1.H3.R1.H2.R1.H1.lean#L8-L15)

## Attempts and obstacles

- 2026-12-09 gap. Quadratic reciprocity gives (-1)^(((p-1)/2) ((N-1)/2)) = 1, and N = 3 mod 4 exactly in the already-proved case (p = 3 mod 4 and q = 1 mod 4). In the remaining leaf N = 1 mod 4, so the sign is automatically +1 and the Jacobi obstruction vanishes; no contradiction follows from the order data. [Failure history](https://wiki.lefttosolve.com/api/failures?target=FeitThompsonPrimeConjecture.feit_thompson_primes)

### Proof lead

For a prime factor r of the first sum, formalize the possible orders of q in ZMod r and, under the competing divisibility, of p. Separate r=p or r=q before extracting orders exactly p and q. The missing step is a contradiction or valuation excess under the branch restrictions q≢1 mod p and the excluded mod-four configuration. The order conditions alone are compatible with r≡1 mod pq. This is a proposed approach.

### Verification

Checked 2026-12-09 against wiki index `6b0658b70e2ecb29d81e8b29ceff156f30b508ba` and upstream main `62f5512761de50b128033827dc9056b2fbf014c1`. The root and displayed frontier proof paths were absent on that main revision: `proofs/FeitThompsonPrimeConjecture.feit_thompson_primes.lean`, `proofs/FeitThompsonPrimeConjecture.feit_thompson_primes.R1.H3.R1.H2.R1.H2.lean`. The exact goals were checked against their Lean declaration records. No new Lean proof was checked.
