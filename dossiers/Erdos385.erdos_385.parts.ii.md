# Erdős Problem 385 — ii

**Left to Solve ID** `Erdos385.erdos_385.parts.ii`

Find composite numbers immediately below large n whose least prime factor bridges a prescribed gap. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/385.lean#L64) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos385.erdos_385.parts.ii)

## Reduction and accepted work

The frontier combines the following conditional reductions. [R2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos385.erdos_385.parts.ii.R2.lean)

Accepted proof files on this route include [R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos385.erdos_385.parts.ii.R2.H1.lean).

## Remaining Lean goal

- `Erdos385.erdos_385.parts.ii.R2.H2` · [Lean declaration 901008](https://wiki.lefttosolve.com/api/decl/901008).

```lean
∀ M : ℕ, ∀ᶠ n in Filter.atTop, ∃ m : ℕ, m.Composite ∧ m < n ∧ n + M ≤ m + m.minFac
```

## Proof lead

Try constructing m as a product with controlled least prime factor, then prove m<n≤m+minFac m−M. The quantifier is eventual for every fixed M, so isolated products or arbitrarily large examples do not establish the required covering of all large n. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Erdos385.erdos_385.parts.ii.lean`, `proofs/Erdos385.erdos_385.parts.ii.R2.H2.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos385.erdos_385.parts.ii)
