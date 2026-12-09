# Transversals in odd Latin squares of order at most nine

**Left to Solve ID** `LatinSquare.oddOrderLeq9LatinSquareTransversal`

The theorem says every odd-order Latin square of order at most 9 has a transversal, a choice of one cell from each row and column with distinct symbols. The open work in the selected reduction is concentrated in normalized order-9 squares. [Lean statement in FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/Paper/LatinSquare.lean#L71) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/LatinSquare.oddOrderLeq9LatinSquareTransversal)

## Reduction and accepted work

The proved `R1` reduction separates odd orders 1, 3, 5, 7, and 9, and uses normalization to reduce the remaining cases. The index records solved reductions for the smaller orders, a completed order-7 branch, and three completed order-9 row cases. Four leaves remain, all finite order-9 statements under the same normalization branch. [R1 declaration 964150](https://wiki.lefttosolve.com/api/decl/964150)

## Remaining Lean goal

Each leaf fixes the first row and column and a specific second row; let `R = {i : Fin 9 // i ≠ 7 ∧ i ≠ 8}`.

- `LatinSquare.oddOrderLeq9LatinSquareTransversal.R1.H1.R1.H2.R1.H1` · [declaration 964139](https://wiki.lefttosolve.com/api/decl/964139): for each of five displayed second rows and every completion `P : R → Fin 9 → Fin 9` that is row- and column-injective and normalized, show no two compatible unused cells can be consistently two-colored as specified.
- `LatinSquare.oddOrderLeq9LatinSquareTransversal.R1.H1.R1.H2.R1.H2.R1.H1` · [declaration 964133](https://wiki.lefttosolve.com/api/decl/964133): for the displayed row `[1,2,3,0,5,6,4,8,7]`, prove the required reachability relation among unused cells.
- `LatinSquare.oddOrderLeq9LatinSquareTransversal.R1.H1.R1.H2.R1.H2.R1.H2` · [declaration 964134](https://wiki.lefttosolve.com/api/decl/964134): same reachability goal for row `[1,2,0,4,5,3,7,8,6]`.
- `LatinSquare.oddOrderLeq9LatinSquareTransversal.R1.H1.R1.H2.R1.H2.R1.H3` · [declaration 964135](https://wiki.lefttosolve.com/api/decl/964135): same reachability goal for row `[1,2,0,4,3,6,5,8,7]`.

The exact predicates, including the allowed permutation operations and the definition of “unused,” are in the linked declarations. No `OMA.solution` candidate was proposed.

## Proof lead

Exploit the finite domain directly. Enumerate normalized Latin-square completions consistent with each fixed row, then either extract a transversal or produce a small certificate of the reachability/coloring property required by the reductions. A Lean certificate can be checked by `decide` or a verified finite-search procedure; first count the surviving completions independently to ensure the normalization and row/column constraints match the declaration exactly. This is a proposed finite proof route, not a checked computation.

## Verification

Checked 2026-12-08. Wiki index commit `b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb` (built 21:02 UTC), indexing upstream revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Current `open-math-agents` upstream `main` revision checked: `8cd13c46b8e7a359dd0fcc51d7afb2a378f0f8b3`. Root and leaf proof paths checked and returning 404: `proofs/LatinSquare.oddOrderLeq9LatinSquareTransversal.lean`, `proofs/LatinSquare.oddOrderLeq9LatinSquareTransversal.R1.H1.R1.H2.R1.H1.lean`, `proofs/LatinSquare.oddOrderLeq9LatinSquareTransversal.R1.H1.R1.H2.R1.H2.R1.H1.lean`, `proofs/LatinSquare.oddOrderLeq9LatinSquareTransversal.R1.H1.R1.H2.R1.H2.R1.H2.lean`, `proofs/LatinSquare.oddOrderLeq9LatinSquareTransversal.R1.H1.R1.H2.R1.H2.R1.H3.lean`. The source index points to `FormalConjectures/Paper/LatinSquare.lean:71` for the root statement. Frontier had four open, unclaimed leaves and no ready reuse. Before drafting, no dossier or status-table entry existed in this repository, and the wiki dossier endpoint returned 404. No claim/submission or Lean check was made; the wiki index predates the checked `main` revision.
