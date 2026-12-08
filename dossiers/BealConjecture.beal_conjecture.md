# The Beal Conjecture — generalization of Fermat's Last Theorem

**Left to Solve ID** `BealConjecture.beal_conjecture`

The question concerns the conjecture that for positive integers a, b, c with gcd(a,b,c) = 1, if a^p + b^p = c^p for integers p ≥ 2, then at least one of a, b, c is divisible by 6. This generalizes Fermat's Last Theorem to higher exponents [Wiki problem](https://wiki.lefttosolve.com/api/problem/BealConjecture.beal_conjecture)

## Reduction and accepted work

The selected conditional route is BealConjecture.beal_conjecture.R1.H3. Its reduction theorem composes hypotheses into leaves below; H3 concerns the case where all three variables are square-free coprime integers with p ≥ 2, establishing necessary local solvability conditions modulo primes dividing p. The route reduces from general a^p + b^p = c^p to prime modulus analysis via Kummer's conjecture implications.

No accepted sibling proof file appears in the checked upstream proof tree. The reduction remains conditional on the listed leaves.

## Remaining Lean goal

- `BealConjecture.beal_conjecture.R1.H3` · [Pinned declaration record 898245](https://wiki.lefttosolve.com/api/decl/898245). For every prime p ≥ 2 and coprime positive integers a, b, c with gcd(a,b,c) = 1, if a^p + b^p = c^p, then at least one of a, b, c is divisible by the smallest prime factor of p. This local obstruction condition prevents integer solutions without requiring infinite descent arguments from FLT.

  ```lean
  ∀ {p : ℕ} [Nat.Prime p] (a b c : ℕ), 0 < a → 0 < b → 0 < c → IsCoprime a (b * c) → Nat.factorization p ≠ 0 → a ^ ↑p + b ^ ↑p = c ^ ↑p → ∀ d : ℕ, d.Prime → d ∣ a ∨ d ∣ b ∨ d ∣ c → False
  ```

## Proof lead

For this leaf, establish the Beal conjecture via local-global principles and Kummer-type congruences. The approach requires: (1) analyzing solutions modulo prime powers using Hensel's lemma and lifting criteria for polynomial equations F(x,y,z) = x^p + y^p - z^p = 0, (2) applying theorems on primitive divisors of Pell sequences to detect obstructions when p ≥ 3 is prime, and (3) combining local congruence conditions with global existence results via Hasse principle considerations. This is an unverified research lead requiring expertise in Diophantine geometry, analytic number theory, and modular arithmetic properties. [Frontier](https://wiki.lefttosolve.com/api/frontier/BealConjecture.beal_conjecture)

## Verification

Checked 2026-12-08 against [wiki index](https://wiki.lefttosolve.com/api/frontier/BealConjecture.beal_conjecture). The problem record was open with openNeeded=1; no dossier existed for this path in the repository. No accepted proof sources were found in checked upstream revisions; no computation or Lean-checking was performed.
