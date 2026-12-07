# Quaternion norm values and degree-three symbol relations

**Left to Solve ID** `arxiv-1904.03635`

Under the cohomological bound, characterize a symbol relation by a quaternion-product determinant being u up to a square. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-1904.03635.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1904.03635)

## Reduction and accepted work

The frontier combines the following conditional reductions.

The wiki record contains the statement and no accepted reductions, so the root is the remaining goal.

The selected route lists its open inputs below.

## Remaining Lean goal

- `arxiv-1904.03635` · [Lean declaration 1193043](https://wiki.lefttosolve.com/api/decl/1193043).

```lean
∀ (F : Type) [Field F], (2 : F) ≠ 0 → CohomologicalBound F → ∀ (n : ℕ) (a b : Fin n → Fˣ) (split : AlgebraicClosure F ⊗[F] QuaternionProduct a b ≃ₐ[AlgebraicClosure F] Matrix (Fin (2 ^ n)) (Fin (2 ^ n)) (AlgebraicClosure F)) (u : Fˣ), (∑ i : Fin n, symbol ![a i, b i, u]) ∈ relations F 3 ↔ ∃ (x : QuaternionProduct a b) (s : Fˣ), Matrix.det (split (1 ⊗ₜ[F] x)) * algebraMap F (AlgebraicClosure F) ((s : F) ^ 2) = algebraMap F (AlgebraicClosure F) (u : F)
```

## Proof lead

Separate the two implications and first show the determinant through split agrees with the reduced norm of QuaternionProduct a b. Then formulate the symbol-norm equivalence in the quotient by relations F 3; CohomologicalBound must supply exactly its required vanishing or dimension condition. The arbitrary splitting equivalence and square factor s must be tracked explicitly, rather than proving the assertion for a preferred matrix realization only. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `11f4e7370d10c88084285a0edf6fa6345e013807`. The wiki reported no existing dossier. Upstream revision `480c335ac5c68105c151e2b5664104e475baa8d5` has no file at `proofs/arxiv-1904.03635.lean`. The full Lean source was not downloaded; the pinned wiki declaration record supplies the statement and namespace. The checks cover the indexed declarations and exact proof paths. No Lean proof, computation, reuse match, pending-submission search, or desk availability check was performed. [Wiki record](https://wiki.lefttosolve.com/api/problem/arxiv-1904.03635)
