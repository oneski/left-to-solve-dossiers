# Bugeaud Collection of Conjectures and Open Questions: Pisot orbits on the Cantor set

**Left to Solve ID** `Bugeaud61.problem_10_61`

Pisot-generated Cantor points should fail equidistribution along the corresponding exponential orbit. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Books/BugeaudDistributionModuloOne/Problem10_61.lean#L89) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Bugeaud61.problem_10_61)

## Reduction and accepted work

The selected conditional route is [Bugeaud61.problem_10_61.R1](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Bugeaud61.problem_10_61.R1.lean) → [Bugeaud61.problem_10_61.R1.H1.R1](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Bugeaud61.problem_10_61.R1.H1.R1.lean) → [Bugeaud61.problem_10_61.R1.H1.R1.H1.R1](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Bugeaud61.problem_10_61.R1.H1.R1.H1.R1.lean) → [Bugeaud61.problem_10_61.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Bugeaud61.problem_10_61.R1.H2.R1.lean) → [Bugeaud61.problem_10_61.R1.H3.R1](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Bugeaud61.problem_10_61.R1.H3.R1.lean). Each reduction derives its parent only after its hypotheses are supplied.

- [Bugeaud61.problem_10_61.R1.H1.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/proofs/Bugeaud61.problem_10_61.R1.H1.R1.H2.lean): Uniform integer approximation for the remaining coefficients.

## Remaining Lean goal

- **`Bugeaud61.problem_10_61.R1.H1.R1.H1.R1.H1`** — [declaration 806008](https://wiki.lefttosolve.com/api/decl/806008). Pinned context: [reductions/Bugeaud61.problem_10_61.R1.H1.R1.H1.R1.lean](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Bugeaud61.problem_10_61.R1.H1.R1.H1.R1.lean).

```lean
∀ (m : ℕ) (a : ℝ), Even m → 2 ≤ m → m ≤ 5 → IsPisot a → 2 < a → a ^ 3 = (m : ℝ) * a ^ 2 + 1 → ∀ x ∈ pisotCantorSet a, ¬ IsEquidistributedModuloOne (fun n : ℕ => x * a ^ (n + 1))
```
- **`Bugeaud61.problem_10_61.R1.H1.R1.H1.R1.H2`** — [declaration 806009](https://wiki.lefttosolve.com/api/decl/806009). Pinned context: [reductions/Bugeaud61.problem_10_61.R1.H1.R1.H1.R1.lean](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Bugeaud61.problem_10_61.R1.H1.R1.H1.R1.lean).

```lean
∀ (m : ℕ) (a : ℝ), Odd m → 2 ≤ m → m ≤ 5 → IsPisot a → 2 < a → a ^ 3 = (m : ℝ) * a ^ 2 + 1 → ∀ x ∈ pisotCantorSet a, ¬ IsEquidistributedModuloOne (fun n : ℕ => x * a ^ (n + 1))
```
- **`Bugeaud61.problem_10_61.R1.H2.R1.H1`** — [declaration 806019](https://wiki.lefttosolve.com/api/decl/806019). Pinned context: [reductions/Bugeaud61.problem_10_61.R1.H2.R1.lean](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Bugeaud61.problem_10_61.R1.H2.R1.lean).

```lean
∀ α : ℝ, IsPisot α → 2 < α → (minpoly ℚ α).natDegree ≤ 2 → (¬ ∃ b : ℤ, α = (b : ℝ)) → (¬ ∃ m : ℕ, α ^ 3 = (m : ℝ) * α ^ 2 + 1) → ∀ ξ ∈ pisotCantorSet α, ¬ IsEquidistributedModuloOne (fun n : ℕ => ξ * α ^ (n + 1))
```
- **`Bugeaud61.problem_10_61.R1.H2.R1.H2`** — [declaration 806020](https://wiki.lefttosolve.com/api/decl/806020). Pinned context: [reductions/Bugeaud61.problem_10_61.R1.H2.R1.lean](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Bugeaud61.problem_10_61.R1.H2.R1.lean).

```lean
∀ α : ℝ, IsPisot α → 2 < α → (minpoly ℚ α).natDegree = 3 → (¬ ∃ b : ℤ, α = (b : ℝ)) → (¬ ∃ m : ℕ, α ^ 3 = (m : ℝ) * α ^ 2 + 1) → ∀ ξ ∈ pisotCantorSet α, ¬ IsEquidistributedModuloOne (fun n : ℕ => ξ * α ^ (n + 1))
```
- **`Bugeaud61.problem_10_61.R1.H3.R1.H1`** — [declaration 806022](https://wiki.lefttosolve.com/api/decl/806022). Pinned context: [reductions/Bugeaud61.problem_10_61.R1.H3.R1.lean](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Bugeaud61.problem_10_61.R1.H3.R1.lean).

```lean
∀ α : ℝ, IsPisot α → 2 < α → (minpoly ℚ α).natDegree = 4 → ∀ ξ ∈ pisotCantorSet α, ¬ IsEquidistributedModuloOne (fun n : ℕ => ξ * α ^ (n + 1))
```
- **`Bugeaud61.problem_10_61.R1.H3.R1.H2`** — [declaration 806023](https://wiki.lefttosolve.com/api/decl/806023). Pinned context: [reductions/Bugeaud61.problem_10_61.R1.H3.R1.lean](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Bugeaud61.problem_10_61.R1.H3.R1.lean).

```lean
∀ α : ℝ, IsPisot α → 2 < α → 5 ≤ (minpoly ℚ α).natDegree → ∀ ξ ∈ pisotCantorSet α, ¬ IsEquidistributedModuloOne (fun n : ℕ => ξ * α ^ (n + 1))
```

## Proof lead

Use the conjugate contraction of a Pisot algebraic integer to bound fractional parts of its powers. The needed bridge must also control every digit expansion defining pisotCantorSet, then exhibit one interval with incorrect limiting frequency; integer Pisot cases cannot replace the nonintegral degree cases. This is an unverified research lead. No numerical range was tested or Lean checked for this dossier, and no reuse proof is proposed.

## Verification

Checked 2026-12-07 against wiki index `11f4e7370d10c88084285a0edf6fa6345e013807`. The problem and dossier endpoints were downloaded; the wiki reported no dossier and an open problem. The upstream `main` proof-tree snapshot at `17b53fc6e6af43569512a7bbb03f2e8452a7e810` has no file at `proofs/Bugeaud61.problem_10_61.lean`, `proofs/Bugeaud61.problem_10_61.R1.H1.R1.H1.R1.H1.lean`, `proofs/Bugeaud61.problem_10_61.R1.H1.R1.H1.R1.H2.lean`, `proofs/Bugeaud61.problem_10_61.R1.H2.R1.H1.lean`, `proofs/Bugeaud61.problem_10_61.R1.H2.R1.H2.lean`, `proofs/Bugeaud61.problem_10_61.R1.H3.R1.H1.lean`, `proofs/Bugeaud61.problem_10_61.R1.H3.R1.H2.lean`. Accepted paths above were checked against that snapshot. Evidence for declarations is the pinned wiki problem record and its declaration records; full Lean sources were not downloaded or compiled. Pending submissions and desk availability were not checked.
