# wp-crossing-number

**Left to Solve ID** `wp-crossing-number` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-crossing-number)

## Summary

A general-position configuration minimizing rectilinear crossings at its cardinality should maximize the number of halving lines. [`OMA.S_wp_crossing_number.main`](https://github.com/lefttosolve2/open-math-agents/blob/e65e281a08172d8a31428bcd8764e2d6d08fb510/statements/wp-crossing-number.lean#L52-L56) [#1220072]

## Reduction tree

The current route uses wp-crossing-number.R1. Its remaining leaves are listed below.

[`wp-crossing-number.R1`](https://github.com/lefttosolve2/open-math-agents/blob/e65e281a08172d8a31428bcd8764e2d6d08fb510/reductions/wp-crossing-number.R1.lean#L40-L49) [#1059442] is conditional on `H1 → H2 → H3 → type_of% @OMA.S_wp_crossing_number.main`.
[Proof of wp-crossing-number.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/e65e281a08172d8a31428bcd8764e2d6d08fb510/proofs/wp-crossing-number.R1.H1.lean#L496-L497) [#1059439]
[Proof of wp-crossing-number.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/e65e281a08172d8a31428bcd8764e2d6d08fb510/proofs/wp-crossing-number.R1.H2.lean#L2226-L2227) [#1059440]

## Open hypotheses

- [`wp-crossing-number.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/e65e281a08172d8a31428bcd8764e2d6d08fb510/reductions/wp-crossing-number.R1.lean#L30-L38) [#1059441]

  `let score := fun A : Finset P => ∑ p ∈ A, ∑ q ∈ A, (A.filter (fun r => 0 < side p q r)).card * (A.filter (fun r => side p q r < 0)).card ∀ A B : Finset P, GeneralPosition A → GeneralPosition B → B.card = A.card → (∃ T ⊆ A, T.card ≤ 3 ∧ (A : Set P) ⊆ convexHull ℝ (T : Set P)) → halvingLines A < halvingLines B → ∃ C : Finset P, GeneralPosition C ∧ C.card = A.card ∧ score A < score C`

## Useful lemmas

The accepted crossing_identity makes minimizing crossings equivalent to maximizing the side-count score. The accepted hull_theorem confines a minimizer to the convex hull of at most three of its points. H3 asks for a strict score improvement given a competitor with more halving lines.

- [`wp-crossing-number.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/e65e281a08172d8a31428bcd8764e2d6d08fb510/reductions/wp-crossing-number.R1.lean#L13-L18) [#1059439] (solved) `∀ A : Finset P, GeneralPosition A → 2 * rectCross A + (∑ p ∈ A, ∑ q ∈ A, (A.filter (fun r => 0 < side p q r)).card * (A.filter (fun r => side p q r < 0)).card) = 6 * A.card.choose 4`
- [`wp-crossing-number.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/e65e281a08172d8a31428bcd8764e2d6d08fb510/reductions/wp-crossing-number.R1.lean#L22-L25) [#1059440] (solved) `∀ A : Finset P, GeneralPosition A → (∀ B : Finset P, GeneralPosition B → B.card = A.card → rectCross A ≤ rectCross B) → ∃ T ⊆ A, T.card ≤ 3 ∧ (A : Set P) ⊆ convexHull ℝ (T : Set P)`

## Attempts and obstacles

For H3 group the ordered pairs by the smaller side count j. Each contributes j(n − 2 − j), with successive gain n − 3 − 2j. Try to control lower bins as well as the central one. A gain at the center alone does not imply a gain in total score.

Reviewed 2026-12-16 at wiki index `e65e281a08172d8a31428bcd8764e2d6d08fb510` against upstream main `e65e281a08172d8a31428bcd8764e2d6d08fb510`. Checked paths `proofs/wp-crossing-number.R1.H1.lean` `proofs/wp-crossing-number.R1.H2.lean` `proofs/wp-crossing-number.R1.H3.lean` `proofs/wp-crossing-number.lean` `reductions/wp-crossing-number.R1.lean` `statements/wp-crossing-number.lean`. Root and frontier proof paths are absent at both revisions. Listed sources match. Source review only, without a local Lean run.
