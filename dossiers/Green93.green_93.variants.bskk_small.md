# Ben Green's Open Problem 93 — bskk small

**Left to Solve ID** `Green93.green_93.variants.bskk_small`

## Summary

Find a positive eventual lower bound for the irreducibility probability of the indexed small-coefficient random monic polynomials, uniformly for M from one to 33. [Pinned root](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/93.lean#L123) [Wiki problem](https://wiki.lefttosolve.com/api/problem/Green93.green_93.variants.bskk_small)

```lean
theorem green_93.variants.bskk_small :
    ∃ δ : ℝ, 0 < δ ∧ ∃ n₀ : ℕ, ∀ M n : ℕ, 1 ≤ M → M ≤ 33 → n₀ ≤ n →
      δ ≤ irreducibleProb M n
```

## Reduction tree

- `Green93.green_93.variants.bskk_small.R1` derives `Green93.green_93.variants.bskk_small` from its inputs. [#963386] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Green93.green_93.variants.bskk_small.R1.lean#L1060-L1063)
- `Green93.green_93.variants.bskk_small.R1.H2.R1` derives `Green93.green_93.variants.bskk_small.R1.H2` from its inputs. [#963366] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Green93.green_93.variants.bskk_small.R1.H2.R1.lean#L98-L136)

## Open hypotheses

[Current frontier](https://wiki.lefttosolve.com/api/frontier/Green93.green_93.variants.bskk_small)

- `Green93.green_93.variants.bskk_small.R1.H2.R1.H2` is indexed open. [#963364] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Green93.green_93.variants.bskk_small.R1.H2.R1.lean#L45-L67) BSKK23 Proposition 2.3 for the uniform law on `{0, …, M}` and `𝒫 = {2, 3, 5, 7}`:
the Fourier condition gives `Δ_𝒫(n; (γ/s)n + n^{0.88}) ≤ n^{-30}` for all large `n`.
- `Green93.green_93.variants.bskk_small.R1.H2.R1.H3` is indexed open. [#963365] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Green93.green_93.variants.bskk_small.R1.H2.R1.lean#L72-L96) BSKK23 Proposition 2.2 for the uniform law on `{0, …, M}` and `𝒫 = {2, 3, 5, 7}`, restricted
to divisors of degree in `(√n, θn]`: eventual `Δ_𝒫(n; θn + n^{0.88}) ≤ n^{-30}` gives a
proportion at most `C n^{-c}` of such polynomials, for all large `n`.

## Useful lemmas

- Accepted proof for `Green93.green_93.variants.bskk_small.R1.H1`. [#963367] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/62f5512761de50b128033827dc9056b2fbf014c1/proofs/Green93.green_93.variants.bskk_small.R1.H1.lean#L5397) `∀ M : ℕ, 1 ≤ M → M ≤ 33 → ∀ ε : ℝ, 0 < ε → ∃ n₀ : ℕ, ∀ n : ℕ, n₀ ≤ n → (({a : Fin n → Fin (M + 1) | (Green93.monicPoly fun j ↦ (a j : ℕ)).coeff 0 ≠ 0 ∧ ∃ g : ℤ[X], g.Monic ∧ 1 ≤ g.natDegree ∧ g.natDegree ^ 2 ≤ n ∧ g ∣ Green93.monicPoly fun j ↦ (a j : ℕ)}.ncard : ℝ) ≤ ε * ((M * (M + 1) ^ (n - 1) : ℕ) : ℝ))`
- Accepted proof for `Green93.green_93.variants.bskk_small.R1.H2.R1.H1`. [#1295531] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/proofs/Green93.green_93.variants.bskk_small.R1.H2.R1.H1.lean#L87-L111) The Fourier condition of BSKK23 Theorem 1(b) for the uniform law on `{0, …, M}`, `1 ≤ M ≤ 33`, with `P = 210`: `e(k/Q + l/R) = exp(iπ/105)^(kR + lQ)`.

## Attempts and obstacles

The root and displayed leaf failure histories returned no reports. [Failure history](https://wiki.lefttosolve.com/api/failures?target=Green93.green_93.variants.bskk_small)

### Proof lead

Apply the accepted finite Fourier-norm certificate to H2. There prove joint remainder equidistribution for primes 2, 3, 5 and 7, aggregating the worst-case errors over the tuples of monic moduli and retaining the n^(−30) budget with nonzero constant coefficient. In H3 apply the resulting equidistribution to the sieve for monic integer factors whose degrees exceed √n and are at most θn. Match the conditional sample size M(M+1)^(n−1) exactly. This is a proposed approach.

### Verification

Checked 2026-12-09 against wiki index `6b0658b70e2ecb29d81e8b29ceff156f30b508ba` and upstream main `62f5512761de50b128033827dc9056b2fbf014c1`. The root and displayed frontier proof paths were absent on that main revision: `proofs/Green93.green_93.variants.bskk_small.lean`, `proofs/Green93.green_93.variants.bskk_small.R1.H2.R1.H2.lean`, `proofs/Green93.green_93.variants.bskk_small.R1.H2.R1.H3.lean`. The exact goals were checked against their Lean declaration records. No new Lean proof was checked.
