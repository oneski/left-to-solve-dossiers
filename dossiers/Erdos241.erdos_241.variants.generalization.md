# Erdős Problem 241 — generalization

**Left to Solve ID** `Erdos241.erdos_241.variants.generalization`

Obtain sharp asymptotic upper bounds for the generalized extremal function f(N,r). [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/241.lean#L114) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos241.erdos_241.variants.generalization)

## Reduction and accepted work

The selected conditional route is [R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Erdos241.erdos_241.variants.generalization.R1.lean) → [R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Erdos241.erdos_241.variants.generalization.R1.H2.R1.lean). Each reduction derives its parent only after all of its inputs are proved; the route is not an unconditional proof.

- [Erdos241.erdos_241.variants.generalization.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/proofs/Erdos241.erdos_241.variants.generalization.R1.H1.lean): Lower bound: for every `r ≥ 2`, `(1 + o(1)) N^(1/r) ≤ f N r`. [Input declaration](https://wiki.lefttosolve.com/api/decl/897793).

```lean
∀ r : ℕ, 2 ≤ r → ∃ ε : ℕ → ℝ, ε =o[atTop] (fun _ ↦ (1 : ℝ)) ∧ ∀ᶠ N in atTop, (1 + ε N) * (N : ℝ) ^ ((1 : ℝ) / r) ≤ (Erdos241.f N r : ℝ)
```

## Remaining Lean goal

- **`Erdos241.erdos_241.variants.generalization.R1.H2.R1.H1`**: [declaration 897785](https://wiki.lefttosolve.com/api/decl/897785). The upper bound for `r = 3`: `f N 3 ≤ (1 + o(1)) N ^ (1 / 3)`.

```lean
∃ ε : ℕ → ℝ, ε =o[atTop] (fun _ ↦ (1 : ℝ)) ∧ ∀ᶠ N in atTop, (Erdos241.f N 3 : ℝ) ≤ (1 + ε N) * (N : ℝ) ^ ((1 : ℝ) / 3)
```

- **`Erdos241.erdos_241.variants.generalization.R1.H2.R1.H2`**: [declaration 897786](https://wiki.lefttosolve.com/api/decl/897786). The upper bound for every `r ≥ 4`: `f N r ≤ (1 + o(1)) N ^ (1 / r)`.

```lean
∀ r : ℕ, 4 ≤ r → ∃ ε : ℕ → ℝ, ε =o[atTop] (fun _ ↦ (1 : ℝ)) ∧ ∀ᶠ N in atTop, (Erdos241.f N r : ℝ) ≤ (1 + ε N) * (N : ℝ) ^ ((1 : ℝ) / r)
```

## Proof lead

Formalize the combinatorial packing inequality that bounds f(N,r)^r by N plus lower-order boundary terms. Convert the error into an explicit ε(N) tending to zero. Handle r=3 separately from each fixed r≥4, and inspect the definition of f before applying any generalized Sidon-set counting argument. This is an unverified research lead. No new computation or Lean check was run for this dossier.

## Verification

Checked 2026-12-07 against wiki index `b5e5328b95fd573da1ae6e0464c7d6c0395b071f`. The problem record remains open and the wiki dossier endpoint reported no dossier. Upstream `main` snapshot `1e99b5a3aec37484f26b0f846707cc3bc7f14151` was checked for these exact absent proof paths: `proofs/Erdos241.erdos_241.variants.generalization.lean`, `proofs/Erdos241.erdos_241.variants.generalization.R1.H2.R1.H1.lean`, `proofs/Erdos241.erdos_241.variants.generalization.R1.H2.R1.H2.lean`. Accepted links above were checked against that proof-tree snapshot. The pinned declaration records supply goal evidence where full Lean source was not downloaded. Pending submissions and desk availability were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos241.erdos_241.variants.generalization)
