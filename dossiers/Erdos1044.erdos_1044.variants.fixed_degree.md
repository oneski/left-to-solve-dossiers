# Erdős Problem 1044 — fixed degree

**Left to Solve ID** `Erdos1044.erdos_1044.variants.fixed_degree`

Compare polynomial lemniscate boundary lengths with the model polynomial X^n-1 at fixed degree. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1044.lean#L90) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1044.erdos_1044.variants.fixed_degree)

## Reduction and accepted work

The selected conditional route is [Erdos1044.erdos_1044.variants.fixed_degree.R1](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Erdos1044.erdos_1044.variants.fixed_degree.R1.lean) → [Erdos1044.erdos_1044.variants.fixed_degree.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Erdos1044.erdos_1044.variants.fixed_degree.R1.H2.R1.lean). Each reduction derives its parent only after its hypotheses are supplied.

- [Erdos1044.erdos_1044.variants.fixed_degree.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/proofs/Erdos1044.erdos_1044.variants.fixed_degree.R1.H1.lean): Attainment: for every `n > 0` the polynomial `X ^ n - 1` is admissible of degree `n`, so its
`maxBoundaryLength` is one of the values realised by admissible polynomials of degree `n`.

## Remaining Lean goal

- **`Erdos1044.erdos_1044.variants.fixed_degree.R1.H2.R1.H1`** — [declaration 820772](https://wiki.lefttosolve.com/api/decl/820772). Pinned context: [reductions/Erdos1044.erdos_1044.variants.fixed_degree.R1.H2.R1.lean](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Erdos1044.erdos_1044.variants.fixed_degree.R1.H2.R1.lean).

```lean
∀ (n : ℕ), 0 < n → n ≤ 4 → ∀ p : ℂ[X], IsAdmissible p → p.natDegree = n → maxBoundaryLength (X^n-1) ≤ maxBoundaryLength p
```
- **`Erdos1044.erdos_1044.variants.fixed_degree.R1.H2.R1.H2`** — [declaration 820773](https://wiki.lefttosolve.com/api/decl/820773). Pinned context: [reductions/Erdos1044.erdos_1044.variants.fixed_degree.R1.H2.R1.lean](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Erdos1044.erdos_1044.variants.fixed_degree.R1.H2.R1.lean).

```lean
∀ (n : ℕ), 5 ≤ n → ∀ p : ℂ[X], IsAdmissible p → p.natDegree = n → let S := {z : ℂ | ‖p.eval z‖ < 1} (p.roots.Nodup ∧ InjOn (connectedComponentIn S) (p.rootSet ℂ)) → maxBoundaryLength p = maxBoundaryLength (X^n-1)
```
- **`Erdos1044.erdos_1044.variants.fixed_degree.R1.H2.R1.H3`** — [declaration 820774](https://wiki.lefttosolve.com/api/decl/820774). Pinned context: [reductions/Erdos1044.erdos_1044.variants.fixed_degree.R1.H2.R1.lean](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Erdos1044.erdos_1044.variants.fixed_degree.R1.H2.R1.lean).

```lean
∀ (n : ℕ), 5 ≤ n → ∀ p : ℂ[X], IsAdmissible p → p.natDegree = n → let S := {z : ℂ | ‖p.eval z‖ < 1} let T := (2:ℝ)^(1/(n:ℝ))*(1+1/(n:ℝ)) maxBoundaryLength p < maxBoundaryLength (X^n-1) → (¬ (∃ v : ℂ, ‖v‖ = 1 ∧ ∃ b : ℝ, ∀ z : ℂ, p.IsRoot z → (z/v).im = b)) ∧ (∀ x ∈ S, ∀ y ∈ connectedComponentIn S x, ‖y-x‖ < T) ∧ (∀ c : ℂ, ∀ r : ℝ, 0 < r → Metric.closedBall c r ⊆ S → 2*Real.sqrt (r^2+r^2) < T)
```
- **`Erdos1044.erdos_1044.variants.fixed_degree.R1.H2.R1.H4`** — [declaration 820775](https://wiki.lefttosolve.com/api/decl/820775). Pinned context: [reductions/Erdos1044.erdos_1044.variants.fixed_degree.R1.H2.R1.lean](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/Erdos1044.erdos_1044.variants.fixed_degree.R1.H2.R1.lean).

```lean
∀ (n : ℕ), 5 ≤ n → ∀ p : ℂ[X], IsAdmissible p → p.natDegree = n → let S := {z : ℂ | ‖p.eval z‖ < 1} let T := (2:ℝ)^(1/(n:ℝ))*(1+1/(n:ℝ)) ¬ (p.roots.Nodup ∧ InjOn (connectedComponentIn S) (p.rootSet ℂ)) → ((¬ (∃ v : ℂ, ‖v‖ = 1 ∧ ∃ b : ℝ, ∀ z : ℂ, p.IsRoot z → (z/v).im = b)) ∧ (∀ x ∈ S, ∀ y ∈ connectedComponentIn S x, ‖y-x‖ < T) ∧ (∀ c : ℂ, ∀ r : ℝ, 0 < r → Metric.closedBall c r ⊆ S → 2*Real.sqrt (r^2+r^2) < T)) → maxBoundaryLength (X^n-1) ≤ maxBoundaryLength p
```

## Proof lead

First formalize boundary length for separated simple-root components, where H2 predicts equality. For colliding roots H4 needs a geometric lower bound under explicit diameter and inradius restrictions. The low-degree leaf may be isolated using explicit normal forms. This is an unverified research lead. No numerical range was tested or Lean checked for this dossier, and no reuse proof is proposed.

## Verification

Checked 2026-12-07 against wiki index `11f4e7370d10c88084285a0edf6fa6345e013807`. The problem and dossier endpoints were downloaded; the wiki reported no dossier and an open problem. The upstream `main` proof-tree snapshot at `17b53fc6e6af43569512a7bbb03f2e8452a7e810` has no file at `proofs/Erdos1044.erdos_1044.variants.fixed_degree.lean`, `proofs/Erdos1044.erdos_1044.variants.fixed_degree.R1.H2.R1.H1.lean`, `proofs/Erdos1044.erdos_1044.variants.fixed_degree.R1.H2.R1.H2.lean`, `proofs/Erdos1044.erdos_1044.variants.fixed_degree.R1.H2.R1.H3.lean`, `proofs/Erdos1044.erdos_1044.variants.fixed_degree.R1.H2.R1.H4.lean`. Accepted paths above were checked against that snapshot. Evidence for declarations is the pinned wiki problem record and its declaration records; full Lean sources were not downloaded or compiled. Pending submissions and desk availability were not checked.
