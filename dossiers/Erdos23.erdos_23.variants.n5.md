# Erdős Problem 23 — n5 variant

**Left to Solve ID** `Erdos23.erdos_23.variants.n5`

The question concerns graphs with clique-free constraints and chromatic number bounds [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/Erdos23.erdos_23.variants.n5.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos23.erdos_23.variants.n5)

## Reduction and accepted work

The selected conditional route is Erdos23.erdos_23.variants.n5.R3. Its reduction theorem composes the hypotheses; the leaves below are the remaining inputs on this route.

No accepted sibling proof file appears in the checked upstream proof tree. The reduction remains conditional on the listed leaves.

## Remaining Lean goal

- `Erdos23.erdos_23.variants.n5.R3.H2.R2.H2` · [Pinned declaration record 907307](https://wiki.lefttosolve.com/api/decl/907307). For G on 25 vertices with clique-free and degree constraints, show that no proper 5-coloring exists between consecutive pairs.
  
  ```lean
  ∀ G : SimpleGraph (Fin 25), G.CliqueFree 3 → (∀ v, G.degree v ≤ 11) → (∀ x : Fin 25, ¬ ∃ g : Fin 25 → Fin 5, ∀ u v, u ≠ x → v ≠ x → G.Adj u v → g u + 1 = g v ∨ g v + 1 = g u) → ∃ f : Fin 25 → Bool, (∑ u, ∑ v, if G.Adj u v ∧ f u = f v then 1 else 0) ≤ (50 : ℕ)
  ```

## Proof lead

For this leaf, construct a 25-vertex graph satisfying the clique-free and degree constraints that admits no proper edge coloring by consecutive integers modulo 5. Then build an unbalanced 5-coloring with at most 50 monochromatic edges. Key steps: (1) design graphs avoiding G+1=G adjacency patterns for all x, (2) verify clique-free and degree bounds hold in construction, (3) estimate maximum cut under the Boolean assignment constraint using Turán-type arguments. This is an unverified research lead.

## Verification

Checked 2026-12-07 against [wiki index](https://wiki.lefttosolve.com/api/frontier/Erdos23.erdos_23.variants.n5). The problem record was open with openNeeded=1; the repository had no dossier at this path. No accepted proof sources were found in checked upstream revisions; no computation or Lean-checking was performed. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos23.erdos_23.variants.n5)
