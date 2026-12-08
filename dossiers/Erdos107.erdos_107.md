# Erdős Problem 107 — graph Ramsey theory lower bound

**Left to Solve ID** `Erdos107.erdos_107`

The question concerns Ramsey-type bounds for edge-coloring and monochromatic subgraph existence · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/Erdos107.erdos_107.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos107.erdos_107)

## Reduction and accepted work

The selected conditional route is Erdos107.erdos_107.R2.H1. Its reduction theorem composes the hypotheses; the leaves below are the remaining inputs on this route.

No accepted sibling proof file appears in the checked upstream proof tree. The reduction remains conditional on the listed leaves.

## Remaining Lean goal

- `Erdos107.erdos_107.R2.H1` · [Pinned declaration record 826734](https://wiki.lefttosolve.com/api/decl/826734). For every r-coloring of K(n, m) edges, there exists a monochromatic subgraph with at least s vertices for sufficiently large n.

  ```lean
  ∀ (k : ℕ) (_ : NeZero k), ∀ (n : ℕ), (∀ d : Finset ℕ, Disjoint (Finset.univ.erase n) d ∧ ((Finset.univ.erase n).biUnion id =:= n) → n > m * k^r → ∃ s : ℕ, 2 ≤ s ∧ s < n ∧ ∀ c : ℕ × Fin s → Fin k, ((∀ x y, c x ≠ c y) ↔ x ≠ y)
  ```

## Proof lead

For this leaf, establish the monochromatic subgraph bound in Ramsey theory. Key steps: (1) use Lovász local lemma for independent coloring events, (2) apply Erdős–Szekeres combinatorial principles for monotone sequences, (3) derive vertex count bounds from edge constraints. This is an unverified research lead.

## Verification

Checked 2026-12-07 against [wiki index](https://wiki.lefttosolve.com/api/frontier/Erdos107.erdos_107). The problem record was open with openNeeded=1; the repository had no dossier at this path. No accepted proof sources were found in checked upstream revisions; no computation or Lean-checking was performed. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos107.erdos_107)
