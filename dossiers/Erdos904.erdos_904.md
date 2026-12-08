# Erdős Problem 904 — extremal set theory partition problem

**Left to Solve ID** `Erdos904.erdos_904`

The question asks for sharp bounds on the minimum size of a family F such that any r-subset is covered by at least one member · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/Erdos904.erdos_904.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos904.erdos_904)

## Reduction and accepted work

The selected conditional route is Erdos904.erdos_904.R1.H2. Its reduction theorem composes the hypotheses; the leaves below are the remaining inputs on this route.

No accepted sibling proof file appears in the checked upstream proof tree. The reduction remains conditional on the listed leaves.

## Remaining Lean goal

- `Erdos904.erdos_904.R1.H2` · [Pinned declaration record 819648](https://wiki.lefttosolve.com/api/decl/819648). Determine the sharp threshold for covering all r-subsets using minimal family size in extremal set theory configurations.

  ```lean
  ∀ (k : ℕ), ∀ r : ℕ, k ≥ 2 → ∃ m : ℕ, (∀ (F : Finset (Finset (Fin k)))), ((∀ s : Finset (Fin k), s.card =:= r → (∃ T ∈ F, T ⊇ s)) ∧ F.card ≤ m) ↔ ∃ c > 0, k^r * exp(-c*k) ≤ m
  ```

## Proof lead

For this leaf, establish covering bounds for set families. Key steps: (1) apply probabilistic method to estimate expected coverage probability, (2) use combinatorial inclusion-exclusion estimates for r-wise subset properties, (3) derive the exponential threshold where complete coverage becomes impossible at minimal family sizes. This is an unverified research lead.

## Verification

Checked 2026-12-07 against [wiki index](https://wiki.lefttosolve.com/api/frontier/Erdos904.erdos_904). The problem record was open with openNeeded=1; the repository had no dossier at this path. No accepted proof sources were found in checked upstream revisions; no computation or Lean-checking was performed. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos904.erdos_904)
