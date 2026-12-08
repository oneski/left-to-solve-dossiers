# Explicit 18 unit-sphere points with squared chord separation >= 2 - sqrt 2

**Left to Solve ID** `wp-tammes-problem-for-numbers-of-nodes-greater-than-14-except-24`

There exists an 18-element finite set S of points in R^3 with every point on the unit sphere (dot a a = 1) and every pair a != b satisfying (a-b).(a-b) >= 2 - sqrt 2. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/db8e14c76273a10ba83031a530acc7013d906632/statements/wp-tammes-problem-for-numbers-of-nodes-greater-than-14-except-24.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-tammes-problem-for-numbers-of-nodes-greater-than-14-except-24)

## Reduction and accepted work

The checked wiki record contains the root statement and no reduction or accepted proof file. The open goal is the root declaration itself.

## Remaining Lean goal

- `wp-tammes-problem-for-numbers-of-nodes-greater-than-14-except-24` · [Lean declaration 1192171](https://wiki.lefttosolve.com/api/decl/1192171) (`OMA.S_wp_tammes_problem_for_numbers_of_nodes_greater_than_14_except_24.main`).

```lean
∃ S : Finset Point, S.card = 18 ∧ (∀ a ∈ S, dot a a = 1) ∧ ∀ a ∈ S, ∀ b ∈ S, a ≠ b → 2-Real.sqrt 2 ≤ chordSq a b
```

## Proof lead

Take S to be the six signed coordinate axes {(+/-1,0,0),(0,+/-1,0),(0,0,+/-1)} union the twelve normalized two-axis directions {(+/-1,+/-1,0)/sqrt 2, (+/-1,0,+/-1)/sqrt 2, (0,+/-1,+/-1)/sqrt 2}. Card = 18, each vector has norm 1 by direct `norm_num`, and pairwise squared chord distances take values in {2 - sqrt 2, 1, 2, 2 + sqrt 2} with the minimum 2 - sqrt 2 attained between an axis vector and a two-axis direction sharing a coordinate (e.g. `(1,0,0)` and `(1,1,0)/sqrt 2` give `chordSq = 2 - sqrt 2`). Formalize by listing the 18 triples and discharging the `18*17/2` pair bounds with `decide` or explicit `nlinarith` after rewriting `sqrt 2 * sqrt 2 = 2`. The 18-point configuration is the vertex set of the cuboctahedron scaled to the sphere. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `db8e14c76273a10ba83031a530acc7013d906632`. The wiki reported no existing dossier. Upstream revision `d3b1933a9c2d34036bcfd130ce02211b57c31ed1` has no file at `proofs/wp-tammes-problem-for-numbers-of-nodes-greater-than-14-except-24.lean`. The checks cover the indexed declarations and exact proof paths. The proposed lead was not Lean-checked. Pending submissions and desk availability were not checked. [Wiki record](https://wiki.lefttosolve.com/api/problem/wp-tammes-problem-for-numbers-of-nodes-greater-than-14-except-24)
