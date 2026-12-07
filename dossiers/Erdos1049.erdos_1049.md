# Erdős Problem 1049

**Left to Solve ID** `Erdos1049.erdos_1049`

Study irrationality through a divisor-sum generating series. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1049.lean#L43) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1049.erdos_1049)

## Reduction and accepted work

The selected conditional route is [R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Erdos1049.erdos_1049.R1.lean) → [R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Erdos1049.erdos_1049.R1.H2.R1.lean). Each reduction derives its parent from its hypotheses; the remaining inputs are listed below.

- [Erdos1049.erdos_1049.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/proofs/Erdos1049.erdos_1049.R1.H1.lean): Erdős (1948): the integer case.

## Remaining Lean goal

**`Erdos1049.erdos_1049.R1.H2.R1.H1`** — [declaration 820780](https://wiki.lefttosolve.com/api/decl/820780).

A uniform one-sided tail estimate for the divisor generating series.

```lean
∀ r : ℝ, 0 < r → r < 1 → ∀ N : ℕ, let f : ℕ → ℝ := fun n => ((n + 1).divisors.card : ℝ) * r ^ (n + 1) let R := (∑' n, f n) - ∑ n ∈ Finset.range N, f n 0 ≤ R ∧ R ≤ (N + 1 : ℝ) * r ^ (N + 1) / (1 - r) ^ 2
```

**`Erdos1049.erdos_1049.R1.H2.R1.H2`** — [declaration 820782](https://wiki.lefttosolve.com/api/decl/820782).

A finite residue certificate for each candidate denominator `d`.

```lean
∀ a b : ℤ, 1 < b → b < a → a.natAbs.Coprime b.natAbs → ∀ d : ℤ, 0 < d → ∃ N : ℕ, d * (N + 1 : ℤ) * b ^ (N + 1) * a < (a - b) ^ 2 * ((-(d * scaledPartial a b N)) % a ^ N)
```

## Proof lead

Prove the tail estimate by bounding the divisor count by the index and summing a differentiated geometric series. The second leaf needs a separate modular lower bound for scaledPartial; a real tail bound alone does not ensure the displayed residue is large. This is an unverified research lead; no computation or Lean proof was run for this dossier.

## Verification

Checked 2026-12-07 against wiki index `b5e5328b95fd573da1ae6e0464c7d6c0395b071f`. The wiki reported no existing dossier, and the repository destination was absent before writing. Upstream `main` revision `1e99b5a3aec37484f26b0f846707cc3bc7f14151` has no file at `proofs/Erdos1049.erdos_1049.lean`, `proofs/Erdos1049.erdos_1049.R1.H2.R1.H1.lean`, `proofs/Erdos1049.erdos_1049.R1.H2.R1.H2.lean`. Evidence comprises the cached problem/declaration records, pinned reduction links, and the complete upstream proof-tree listing; full Lean source bodies were not downloaded or compiled. Pending submissions and desk availability were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos1049.erdos_1049)
