# Bugeaud Collection of Conjectures and Open Questions: $p$-adic Littlewood Conjecture

**Left to Solve ID** `Bugeaud08.problem_10_8`

The p-adic Littlewood conjecture asks for arbitrarily small products of real and p-adic approximation errors for every real ξ and prime p. The remaining branch assumes ξ is badly approximable. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Books/BugeaudDistributionModuloOne/Problem10_8.lean#L49) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Bugeaud08.problem_10_8)

## Reduction and accepted work

The frontier combines the following conditional reductions. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Bugeaud08.problem_10_8.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Bugeaud08.problem_10_8.R1.H1.lean).

These accepted inputs discharge the following parts of the route:

- [Bugeaud08.problem_10_8.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Bugeaud08.problem_10_8.R1.H1.lean): The case of a `ξ` that is not badly approximable.

## Remaining Lean goal

- `Bugeaud08.problem_10_8.R1.H2` · [Lean declaration 805953](https://wiki.lefttosolve.com/api/decl/805953).

```lean
∀ (ξ : ℝ) (p : ℕ), p.Prime → (∃ ε : ℝ, 0 < ε ∧ ∀ q : ℕ, 1 ≤ q → ε ≤ (q : ℝ) * distToNearestInt (q * ξ)) → sInf {x : ℝ | ∃ q : ℕ, 1 ≤ q ∧ x = q * padicNorm p q * distToNearestInt (q * ξ)} = 0
```

## Proof lead

Replace the sInf goal by explicit positive-integer witnesses with product below every ε>0, proving nonnegativity and nonemptiness of the value set. The difficult step is simultaneous real and p-adic approximation under bad approximability; ordinary Dirichlet approximation does not provide the extra p-adic gain. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Bugeaud08.problem_10_8.lean`, `proofs/Bugeaud08.problem_10_8.R1.H2.lean`. The checks cover the indexed declaration records and exact proof paths; full Lean sources were not compiled. No `oma.sh check`, computation, desk lease, or pending-submission check was performed. [Frontier](https://wiki.lefttosolve.com/api/frontier/Bugeaud08.problem_10_8)
