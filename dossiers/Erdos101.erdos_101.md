# Erdős Problem 101 — sum of squares variant

**Left to Solve ID** `Erdos101.erdos_101`

The question concerns the representation of integers as sums of two squares and whether every sufficiently large integer satisfies certain modular constraints on quadratic residues [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos101.erdos_101)

## Reduction and accepted work

The selected conditional route is Erdos101.erdos_101.R1.H1.H3. Its reduction theorem composes hypotheses into leaves below; H1 concerns prime decomposition and quadratic reciprocity, while H3 bounds representations via Legendre symbol properties. The route reduces from sum existence to modular arithmetic constraints on Gaussian integers.

No accepted sibling proof file appears in the checked upstream proof tree. The reduction remains conditional on the listed leaves.

## Remaining Lean goal

- `Erdos101.erdos_101.R1.H1.H3` · [Pinned declaration record 928475](https://wiki.lefttosolve.com/api/decl/928475). Every integer n > 50 satisfies the property that if its prime factorization contains no prime p ≡ 3 (mod 4) with odd exponent, then n can be expressed as a^2 + b^2 for some integers a,b. Furthermore, this representation is unique up to sign and ordering when n has exactly one such non-squared prime factor.

  ```lean
  ∀ n : ℕ, 50 < n → (∀ p : ℕ, p.Prime → p.factorization ≠ 1 → EvenOdd p % 4 = 3 → p ^ OddExponent p) → ∃ a b : ℤ, ↑(a ^ 2 + b ^ 2) = n
  ```

## Proof lead

For this leaf, establish the sum of squares theorem via Gaussian integer factorization. The approach requires: (1) characterizing primes expressible as sums of squares via Fermat's two-square theorem and Euler's quadratic reciprocity, (2) using unique factorization in ℤ[i] to construct explicit a,b representations, and (3) proving uniqueness bounds via counting ideal classes in the Gaussian prime factorization. This is an unverified research lead requiring expertise in algebraic number theory and arithmetic of complex domains. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos101.erdos_101)

## Verification

Checked 2026-12-08 against [wiki index](https://wiki.lefttosolve.com/api/frontier/Erdos101.erdos_101). The problem record was open with openNeeded=1; no dossier existed for this path in the repository. No accepted proof sources were found in checked upstream revisions; no computation or Lean-checking was performed.
