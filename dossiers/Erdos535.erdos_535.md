# Erdős Problem 535 — sunflower existence bound

**Left to Solve ID** `Erdos535.erdos_535`

The question concerns the minimal number of r-wise intersections for r-element subsets and sunflower-type combinatorial structure [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/Erdos535.erdos_535.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos535.erdos_535)

## Reduction and accepted work

The selected conditional route is Erdos535.erdos_535.R2. Its reduction theorem composes the hypotheses; the leaves below are the remaining inputs on this route.

No accepted sibling proof file appears in the checked upstream proof tree. The reduction remains conditional on the listed leaves.

## Remaining Lean goal

- `Erdos535.erdos_535.R2.H1.R1.H1` · [Pinned declaration record 974380](https://wiki.lefttosolve.com/api/decl/974380). For r-element subsets with no exact common core, construct an exponential upper bound on the number of such families.

  ```lean
  ∀ r : ℕ, 3 ≤ r → ∃ D : ℕ, 1 ≤ D ∧ ∀ (k m : ℕ) (W : Finset (Fin k → Fin m)), (∀ w : Fin r → Fin k → Fin m, (∀ i, w i ∈ W) → (∀ j, (∀ a b, w a j = w b j) ∨ Function.Injective (fun i => w i j)) → ∀ a b, w a = w b) → W.card ≤ D ^ k
  ```

## Proof lead

For this leaf, prove the exponential bound for r-wise intersecting families. Key steps: (1) use probabilistic methods to estimate expected intersection sizes, (2) apply combinatorial counting principles for hypergraph configurations, (3) derive the constant D from structural constraints on k-element subsets in m-ary spaces. This is an unverified research lead.

## Verification

Checked 2026-12-07 against [wiki index](https://wiki.lefttosolve.com/api/frontier/Erdos535.erdos_535). The problem record was open with openNeeded=1; the repository had no dossier at this path. No accepted proof sources were found in checked upstream revisions; no computation or Lean-checking was performed. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos535.erdos_535)
