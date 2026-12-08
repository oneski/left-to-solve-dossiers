# Friedland's conjecture: Generic rank bounded by critical value

**Left to Solve ID** `Arxiv.0805.3777.isGenericRank_of_le_critical`

The question concerns the maximum generic rank required to represent trivariate polynomials as tensor products [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/Arxiv.0805.3777.isGenericRank_of_le_critical.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Arxiv.0805.3777.isGenericRank_of_le_critical)

## Reduction and accepted work

The selected conditional route is Arxiv.0805.3777.isGenericRank_of_le_critical.R1. Its reduction theorem composes the hypotheses; the leaves below are the remaining inputs on this route.

No accepted sibling proof file appears in the checked upstream proof tree. The reduction remains conditional on the listed leaves.

## Remaining Lean goal

- `Arxiv.0805.3777.isGenericRank_of_le_critical.R1.H2.R3.H2.R1.H2` · [Pinned declaration record 810876](https://wiki.lefttosolve.com/api/decl/810876). For specific trilinear forms with constraints, show that tensor decomposition rank exceeds (a,b,c) bounds.
  
  ```lean
  ∀ a b c : ℕ, 3 ≤ a → a ≤ b → b ≤ c → c < (a - 1) * (b - 1) → (b = c → 6 ≤ a) → ¬(a = 3 ∧ c = b + 1) → ¬(a = 4 ∧ c = b + 1) → (∀ h k : ℕ, 2 ≤ h → h ≤ k → (a, b, c) ≠ (2 * h, 2 * k, 2 * k + 2 * h - 2)) → let r := a * b * c ⌈/⌉ (a + b + c - 2) let D := 2 * (a * b * c) + 1 ∃ x : Fin r → Fin a → Fin D, ∃ y : Fin r → Fin b → Fin D, ∃ z : Fin r → Fin c → Fin D, ∀ T : Fin a → Fin b → Fin c → ℂ, ∃ u : Fin r → Fin a → ℂ, ∃ v : Fin r → Fin b → ℂ, ∃ w : Fin r → Fin c → ℂ, ∀ i j k, T i j k = ∑ t, (u t i * (((y t j).val : ℂ) * ((z t k).val : ℂ)) + ((x t i).val : ℂ) * (v t j * ((z t k).val : ℂ)) + ((x t i).val : ℂ) * (((y t j).val : ℂ) * w t k))
  ```

## Proof lead

For this leaf, determine the minimum r required to represent arbitrary tensors T of specified dimensions using trilinear products. Prove that when (a,b,c) satisfies the given constraints, no decomposition with fewer rank-1 terms exists. Key steps: (1) exploit the tensor dimension bounds c < (a-1)(b-1) to establish non-degeneracy, (2) derive necessary conditions for generic rank via matrix-rank-like arguments in each slice, (3) use the excluded parameter tuples to rule out special low-rank cases. This is an unverified research lead.

## Verification

Checked 2026-12-07 against [wiki index](https://wiki.lefttosolve.com/api/frontier/Arxiv.0805.3777.isGenericRank_of_le_critical). The problem record was open with openNeeded=1; the repository had no dossier at this path. No accepted proof sources were found in checked upstream revisions; no computation or Lean-checking was performed. [Frontier](https://wiki.lefttosolve.com/api/frontier/Arxiv.0805.3777.isGenericRank_of_le_critical)
