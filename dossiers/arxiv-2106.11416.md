# A linear bound on finite planar equilibrium sets

**Left to Solve ID** `arxiv-2106.11416`

Bound the number of equilibria of positive planar point masses by a universal constant times the number of masses whenever that equilibrium set is finite. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2106.11416.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2106.11416)

## Reduction and accepted work

The frontier combines the following conditional reductions.

The wiki record contains the statement and no accepted reductions, so the root is the remaining goal.

The selected route lists its open inputs below.

## Remaining Lean goal

- `arxiv-2106.11416` · [Lean declaration 1028369](https://wiki.lefttosolve.com/api/decl/1028369).

```lean
∃ C : ℝ, ∀ n : ℕ, 1 ≤ n → ∀ (z : Fin n → EuclideanSpace ℝ (Fin 2)) (m : Fin n → ℝ), (∀ i, 0 < m i) → (equilibria n z m).Finite → ((equilibria n z m).ncard : ℝ) ≤ C * n
```

## Proof lead

Expand equilibria and express the force equation as a rational or algebraic planar system away from its singular sites. A naive degree bound may be quadratic in n, so the missing lemma must exploit positivity or the special force structure to obtain a linear count. The finiteness hypothesis allows degenerate configurations only when their solution set stays finite; any counting argument must handle multiplicities and coincident sites explicitly. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `11f4e7370d10c88084285a0edf6fa6345e013807`. The wiki reported no existing dossier. Upstream revision `480c335ac5c68105c151e2b5664104e475baa8d5` has no file at `proofs/arxiv-2106.11416.lean`. The full Lean source was not downloaded; the pinned wiki declaration record supplies the statement and namespace. The checks cover the indexed declarations and exact proof paths. No Lean proof, computation, reuse match, pending-submission search, or desk availability check was performed. [Wiki record](https://wiki.lefttosolve.com/api/problem/arxiv-2106.11416)
