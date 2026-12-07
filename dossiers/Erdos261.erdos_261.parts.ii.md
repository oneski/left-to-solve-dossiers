# Erdős Problem 261 — ii

**Left to Solve ID** `Erdos261.erdos_261.parts.ii`

Show a specified two-coordinate iteration eventually meets its diagonal target. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/261.lean#L90) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos261.erdos_261.parts.ii)

## Reduction and accepted work

The frontier combines the following conditional reductions. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos261.erdos_261.parts.ii.R1.lean)

Accepted proof files on this route include [R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos261.erdos_261.parts.ii.R1.H2.lean).

## Remaining Lean goal

- `Erdos261.erdos_261.parts.ii.R1.H1` · [Lean declaration 898038](https://wiki.lefttosolve.com/api/decl/898038).

```lean
∀ n : ℕ, 0 < n → ∃ j : ℕ, 0 < j ∧ ((fun p : ℕ × ℕ => (p.1 + 1, if p.1 + 1 < p.2 then 2 * (p.2 - p.1) else 2 * p.2))^[j] (n + 1, 2 * n)).2 = n + 1 + j
```

## Proof lead

Analyze the difference between the second coordinate and the growing first coordinate on each branch. Seek a return or descent invariant for that difference; the iteration starts at (n+1,2*n), and j must be positive, so the initial state cannot serve as a witness. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Erdos261.erdos_261.parts.ii.lean`, `proofs/Erdos261.erdos_261.parts.ii.R1.H1.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos261.erdos_261.parts.ii)
