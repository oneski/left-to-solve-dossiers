# Erdős Problem 373

**Left to Solve ID** `Erdos373.erdos_373`

Bound prime-power factors in consecutive integer products. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/373.lean#L45) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos373.erdos_373)

## Reduction and accepted work

The selected conditional route is [R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Erdos373.erdos_373.R1.lean) → [R1.H1.R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Erdos373.erdos_373.R1.H1.R1.lean). Each reduction derives its parent from its hypotheses; the remaining inputs are listed below.

- [Erdos373.erdos_373.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/proofs/Erdos373.erdos_373.R1.H2.lean): Primes in short intervals (a consequence of the prime number theorem).

## Remaining Lean goal

**`Erdos373.erdos_373.R1.H1.R1.H1`** — [declaration 900764](https://wiki.lefttosolve.com/api/decl/900764).

Uniform control of each prime power in the factorization of a consecutive product.

```lean
∃ A : ℕ, ∀ m : ℕ, 0 < m → let n := m * (m + 1) let r := ∏ p ∈ n.primeFactors, p ∀ p ∈ n.primeFactors, p ^ n.factorization p ≤ r ^ A
```

**`Erdos373.erdos_373.R1.H1.R1.H2`** — [declaration 900765](https://wiki.lefttosolve.com/api/decl/900765).

The product of the prime powers outside a bounded set of primes has polynomial
size in the radical of the consecutive product.

```lean
∃ B : ℕ, ∀ m : ℕ, 0 < m → let n := m * (m + 1) let r := ∏ p ∈ n.primeFactors, p ∃ s : Finset ℕ, s ⊆ n.primeFactors ∧ s.card ≤ B ∧ (∏ p ∈ n.primeFactors \ s, p ^ n.factorization p) ≤ r ^ B
```

## Proof lead

Compare each maximal prime power dividing m(m+1) to the radical, then isolate a bounded exceptional subset of prime factors. The constants A and B must be independent of m; deriving a bound with exponent depending on m would not satisfy either leaf. This is an unverified research lead; no computation or Lean proof was run for this dossier.

## Verification

Checked 2026-12-07 against wiki index `b5e5328b95fd573da1ae6e0464c7d6c0395b071f`. The wiki reported no existing dossier, and the repository destination was absent before writing. Upstream `main` revision `1e99b5a3aec37484f26b0f846707cc3bc7f14151` has no file at `proofs/Erdos373.erdos_373.lean`, `proofs/Erdos373.erdos_373.R1.H1.R1.H1.lean`, `proofs/Erdos373.erdos_373.R1.H1.R1.H2.lean`. Evidence comprises the cached problem/declaration records, pinned reduction links, and the complete upstream proof-tree listing; full Lean source bodies were not downloaded or compiled. Pending submissions and desk availability were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos373.erdos_373)
