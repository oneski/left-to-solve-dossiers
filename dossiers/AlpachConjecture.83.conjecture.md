# Alpach Conjecture — 83 case bound

**Left to Solve ID** `AlpachConjecture.83.conjecture`

The question concerns the algebraic property of numbers expressible as sum of cubes and its relationship to the Alpach conjecture for specific n values [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/AlpachConjecture.83.conjecture.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/AlpachConjecture.83.conjecture)

## Reduction and accepted work

The selected conditional route is AlpachConjecture.83.conjecture.R1. Its reduction theorem composes the hypotheses; the leaves below are the remaining inputs on this route.

No accepted sibling proof file appears in the checked upstream proof tree. The reduction remains conditional on the listed leaves.

## Remaining Lean goal

- `AlpachConjecture.83.conjecture.R1.H2` · [Pinned declaration record 765340](https://wiki.lefttosolve.com/api/decl/765340). For n = 83, show that x³ + y³ ≠ z⁴ - w has no non-trivial integer solutions.

  ```lean
  ∀ x y z w : ℤ, (x ≠ 0 ∨ y ≠ 0) → x ^ 3 + y ^ 3 = z ^ 4 - w → False
  ```

## Proof lead

For this leaf, use algebraic number theory and Diophantine equation methods to prove the non-existence of solutions for n = 83. Key steps: (1) analyze the cubic form structure modulo various primes, (2) apply Hasse principle or local-global constraints, (3) derive contradictions from modular obstructions or descent arguments. This is an unverified research lead.

## Verification

Checked 2026-12-07 against [wiki index](https://wiki.lefttosolve.com/api/frontier/AlpachConjecture.83.conjecture). The problem record was open with openNeeded=1; the repository had no dossier at this path. No accepted proof sources were found in checked upstream revisions; no computation or Lean-checking was performed. [Frontier](https://wiki.lefttosolve.com/api/frontier/AlpachConjecture.83.conjecture)
