# Sumner's universal tournament conjecture: every tournament on 2n − 2 vertices contains every oriented tree on n vertices

**Left to Solve ID** `SumnerUniversalTournamentConjecture.sumner_conjecture`

Sumner (1971) conjectured that for `n ≥ 2`, every tournament on `2n − 2` vertices
contains every oriented tree on `n` vertices as a subgraph. The Lean target
quantifies over an oriented tree `D` on `n` vertices and a tournament `G` on
`2n − 2` vertices and asserts `Embeds D G`.

- Lean statement:
  ```lean
  theorem sumner_conjecture :
      ∀ (n : ℕ), 2 ≤ n →
        ∀ {W : Type} [Fintype W] [DecidableEq W] (D : Digraph W) [DecidableRel D.Adj],
          Fintype.card W = n → IsOrientedTree D →
          ∀ {V : Type} [Fintype V] [DecidableEq V] (G : Digraph V) [DecidableRel G.Adj],
            Fintype.card V = 2 * n - 2 → G.IsTournament → Embeds D G
  ```
  ([upstream `FormalConjectures/Wikipedia/SumnerUniversalTournamentConjecture.lean:57`](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/SumnerUniversalTournamentConjecture.lean#L57))
- Wiki problem page: <https://wiki.lefttosolve.com/problem/SumnerUniversalTournamentConjecture.sumner_conjecture>

## Reduction and accepted work

**Closed on Left to Solve**: `settled: true`, `disproved: false`, `openNeeded: 0`,
`progress: {open: 9, solved: 45, closed: true}` over 872 declarations in 72 files —
the second largest tree in this batch. (The conjecture is known in the literature
for all sufficiently large `n` by Kühn–Mycroft–Osthus; the LTS tree is a
formalization effort organized by tree shape rather than by that asymptotic
argument.)

Three root reductions, each splitting off a family of easy tree shapes and then
grinding the rest:

- `R1`
  ([`main`](https://github.com/lefttosolve2/open-math-agents/blob/e4c44277e4b78c5dd82c9318493a8994fb840871/reductions/SumnerUniversalTournamentConjecture.sumner_conjecture.R1.lean#L4783-L4825))
  splits by local structure of `D`: `H1` for `n ≥ 6` under a
  "no vertex dominating a large set" condition, `H2` and `H3` for `n ≥ 9` under
  successively weaker structure
  ([L27–L92](https://github.com/lefttosolve2/open-math-agents/blob/e4c44277e4b78c5dd82c9318493a8994fb840871/reductions/SumnerUniversalTournamentConjecture.sumner_conjecture.R1.lean#L27-L92)).
  `H3` descends through `R1.H3.R1` (three cases, `n ≥ 9` and `n ≥ 10`, keyed on
  injective 4-tuples of vertices), then `R1.H3.R1.H3.R1` (leaf-set bookkeeping via
  `L := {w | …}`), and two further levels.
- `R2` "splits off the star case" and then closes the directed paths
  (`R2.H2.R1`), with transitive tournaments handled in
  `R2.H2.R1.H2.R1` ("Transitive tournaments in Sumner step `R2.H2.R1.H2`").
- `R3` "splits off directed …" paths in another arrangement.

The recurring pattern is: handle stars and directed paths separately (they are the
extremal shapes for the `2n − 2` bound), reduce the general oriented tree by
removing a leaf or a branch, and embed greedily using the tournament's out-degree
structure.

## Remaining Lean goal

None required. `GET /api/frontier/…` reports `settled: true`, `openNeeded: 0`, no
leaves. Nine of the 872 declarations remain `open`, scattered on sub-splits of the
`R1` branch that the closing route bypasses; 45 are `solved`.

## Proof lead

- The transferable content is the shape taxonomy. Any problem about embedding
  oriented trees, paths or spanning structures in tournaments should start from
  `R2`/`R3`: stars and directed paths are the cases that force the `2n − 2`
  bound, and their Lean statements here are reusable verbatim. The transitive
  tournament machinery under `R2.H2.R1.H2.R1` is also general.
- Genuinely open neighbours, none of which this tree closes: the conjecture for
  *all* `n` with an explicit threshold (the literature result is asymptotic);
  Sumner-type bounds for oriented trees in digraphs of large minimum semidegree;
  and the `(1 + o(1))n` versions for bounded-degree trees. A new LTS statement for
  an explicit threshold `n ≥ n₀` would be the most useful addition, and it would
  reuse `R1.H1`–`R1.H3`, which already assume `n ≥ 6` and `n ≥ 9`.
- Practical note for anyone extending this: the leaves are stated with
  `[DecidableRel D.Adj]` and `Fintype.card` equalities rather than with finsets of
  edges. Keep that interface — the 45 solved leaves depend on it, and a finset
  reformulation would make none of them reusable.

## Verification

Checked 2026-12-24 against LTS Wiki index commit
`e4c44277e4b78c5dd82c9318493a8994fb840871` (built 2026-12-24T07:01Z; upstream
formal-conjectures commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53`).
Evidence: `GET /api/problem/SumnerUniversalTournamentConjecture.sumner_conjecture`
(72 files, 872 declarations, `open 9 / solved 45`, closed),
`GET /api/frontier/…` (settled, no leaves), `GET /api/failures?target=…` (none
recorded). No Lean checkout in this session; nothing was recompiled and no
`oma.sh check` was run. Line references are the pinned GitHub ranges above.
