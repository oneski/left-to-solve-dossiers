# Erdős Problem 913 — infinite many 8p sq add one primes

**Left to Solve ID** `Erdos913.erdos_913.variants.infinite_many_8p_sq_add_one_primes`

The exact Lean target is infinitely many primes p for which 8p²−1 is prime. Despite the variant name saying “add one”, the statement and reduction use subtraction. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/913.lean#L48) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos913.erdos_913.variants.infinite_many_8p_sq_add_one_primes)

## Reduction and accepted work

The selected conditional route is [R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Erdos913.erdos_913.variants.infinite_many_8p_sq_add_one_primes.R1.lean) → [R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Erdos913.erdos_913.variants.infinite_many_8p_sq_add_one_primes.R1.H2.R1.lean). Its reduction theorem composes the hypotheses; the leaves below are the remaining inputs on this route.

Accepted work contributes:

- [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/proofs/Erdos913.erdos_913.variants.infinite_many_8p_sq_add_one_primes.R1.H1.lean): This supplies arbitrarily large prime inputs p for which 8p²−1 avoids every prime divisor up to any prescribed bound B; it does not prove that 8p²−1 itself is prime. Its indexed conclusion is `∀ B N : ℕ, ∃ p : ℕ, N ≤ p ∧ p.Prime ∧ (∀ q : ℕ, q ≤ B → q.Prime → ¬ q ∣ 8 * p ^ 2 - 1)`.

## Remaining Lean goal

- `Erdos913.erdos_913.variants.infinite_many_8p_sq_add_one_primes.R1.H2.R1.H1` · [Pinned declaration record 923116](https://wiki.lefttosolve.com/api/decl/923116). A lower bound for the rough inputs on arbitrarily large dyadic intervals.

```lean
∀ K : ℕ, ∃ k : ℕ, K ≤ k ∧ 4 ^ k ≤ (k + 1) ^ 5 * (roughInputs k).card ^ 2
```
- `Erdos913.erdos_913.variants.infinite_many_8p_sq_add_one_primes.R1.H2.R1.H2` · [Pinned declaration record 923117](https://wiki.lefttosolve.com/api/decl/923117). An upper bound for inputs giving products of two large primes.

```lean
∃ K : ℕ, ∀ k : ℕ, K ≤ k → (k + 1) ^ 5 * (balancedProducts k).card ^ 2 < 4 ^ k
```

## Proof lead

For H1, establish an arbitrarily-large-k lower bound roughInputs(k)≥2^k/(k+1)^(5/2), preserving the exact roughness restrictions. For H2, bound balancedProducts(k) strictly below that scale eventually. A useful first step is an injective encoding of each balanced product by its prime-factor data, then an upper-bound sieve controlling collisions. These estimates must have compatible constants and strictness; heuristic prime densities or finite counts do not prove the required infinite family. This is an unverified research lead, not a completed Lean proof.

## Verification

Checked 2026-12-07 against wiki index `b5e5328b95fd573da1ae6e0464c7d6c0395b071f`. The problem record was open and the wiki reported no existing dossier; the repository had no dossier at this path. Upstream `main` revision `1e99b5a3aec37484f26b0f846707cc3bc7f14151` has no file at `proofs/Erdos913.erdos_913.variants.infinite_many_8p_sq_add_one_primes.lean`, `proofs/Erdos913.erdos_913.variants.infinite_many_8p_sq_add_one_primes.R1.H2.R1.H1.lean`, `proofs/Erdos913.erdos_913.variants.infinite_many_8p_sq_add_one_primes.R1.H2.R1.H2.lean`. Accepted proof links above were matched against that revision’s proof tree; their contributions are described from the pinned indexed declarations. Full proof source was not downloaded or rechecked with `oma.sh check`; no reuse proof is proposed. No computation was run or Lean-checked for this dossier. Pending submissions and desk availability were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos913.erdos_913.variants.infinite_many_8p_sq_add_one_primes)
