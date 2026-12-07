# Erdős Problem 456 — ii

**Left to Solve ID** `Erdos456.erdos_456.parts.ii`

Does $p_n/m_n \to \infty$ for almost all $n$?

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos456.erdos_456.parts.ii) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/statements/Erdos456.erdos_456.parts.ii.lean)

## Reduction and accepted work

The selected frontier route is [`Erdos456.erdos_456.parts.ii.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos456.erdos_456.parts.ii.R1.lean). Each reduction derives its parent from its hypotheses; these are conditional implications, not proofs of the open leaf.

- Accepted indexed proof [`Erdos456.erdos_456.parts.ii.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos456.erdos_456.parts.ii.R1.H1.lean) closes that named sibling obligation; its indexed conclusion is `Pure-ℕ density-1 diagonalization and 0 < m n bridge: density-zero bounds on every sublevel set {n | p n < K * m n} imply Erdos456.erdos_456.parts.ii.`. It does not close the remaining leaf below.

## Remaining Lean goal

For every K and every density denominator D, the exceptional integers with p(n)<K*m(n) eventually have counting function at most N/D.

Open leaf: [`Erdos456.erdos_456.parts.ii.R1.H2`](https://wiki.lefttosolve.com/api/decl/908937) in [pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos456.erdos_456.parts.ii.R1.lean).

```lean
∀ K D : ℕ, 1 ≤ K → 1 ≤ D → ∃ N0 : ℕ, ∀ N : ℕ, N0 ≤ N → D * Nat.count (fun n => Erdos456.p n < K * Erdos456.m n) N ≤ N
```

The displayed quantifiers and side conditions are part of the obligation. Definitions and namespace context must be taken from the linked declaration/source. The frontier marks no ready reuse proof for this leaf; no downloaded `OMA.solution` is proposed and `oma.sh check` was not run.

## Proof lead

Show the exceptional set p(n)<K*m(n) has density zero using a uniform counting estimate for each K; then convert the asymptotic statement into D*Nat.count≤N for arbitrary D. This is a proposed, unverified route; no computation or Lean proof was performed for this dossier.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built `2026-12-07T18:41:45.201Z`). The wiki problem and dossier endpoints were fetched; no existing wiki dossier was returned. The supplied upstream `main` proof-tree snapshot at `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95` was checked for exact paths `proofs/Erdos456.erdos_456.parts.ii.lean` and `proofs/Erdos456.erdos_456.parts.ii.R1.H2.lean`: all absent. This is a path-presence check, not a source compilation or an exhaustive search of alternate proof routes. The root catalog statement and pinned leaf declaration above are the statement evidence; full reduction sources were not downloaded. Pending submissions and desk availability were not checked.
