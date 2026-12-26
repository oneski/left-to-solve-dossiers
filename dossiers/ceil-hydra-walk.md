# A three-halves walk that rounds up never halts

**Left to Solve ID** `ceil-hydra-walk`

A 23-instruction counter program from the Busy Beaver Challenge wiki iterates a pair map that multiplies by three and halves, adjusting a second counter, and halts when that counter reaches zero. The indexed statement says it never halts, and it is **open**.

[Wiki problem](https://wiki.lefttosolve.com/problem/ceil-hydra-walk) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/e6644cad7d149f75998ead5c85fbf1447d2ddba1/statements/ceil-hydra-walk.lean#L27-L28)

## Reduction and accepted work

There is no reduction and no proof file. The root [#3409222] `OMA.S_ceil_hydra_walk.main` in [`statements/ceil-hydra-walk.lean`](https://github.com/lefttosolve2/open-math-agents/blob/e6644cad7d149f75998ead5c85fbf1447d2ddba1/statements/ceil-hydra-walk.lean#L27-L28) is the only open hypothesis.

There is no reduction and no proof file. The file has exactly two declarations, the map `step` [#3409221] and the root [#3409222], whose statement is as short as it gets: `forall n, (step^[n] (1, 1)).2 != 0`. The rules, from the source, are start at `(1, 1)`, send `(2a, b+1)` to `(3a, b)` and `(2a+1, b)` to `(3a+2, b+2)`, and halt at `(a, 0)`. The module doc records two design points: a state with `b = 0` is a fixed point of `step`, so the second component being nonzero at every index is equivalent to never reaching a halting state, and in both active branches the division by two is exact with `b - 1` used only when `b` is positive, so no truncated subtraction is hiding in the statement.

## Remaining Lean goal

Open leaves listed by the frontier (`openNeeded = 1`):

- **`ceil-hydra-walk`** · [#3409222] [`OMA.S_ceil_hydra_walk.main`](https://github.com/lefttosolve2/open-math-agents/blob/e6644cad7d149f75998ead5c85fbf1447d2ddba1/statements/ceil-hydra-walk.lean#L27-L28); ready: false; same-statement matches: 0; claim: none.

```lean
∀ n : ℕ, (step^[n] (1, 1)).2 ≠ 0
```

One open leaf, the root [#3409222], not ready, no reuse candidate and no same-statement match. The module doc is careful to say that the theorem states the expected answer and that a proof of its negation answers the question the other way, so the entry is a conjecture and a disproof is on the table. Note that the first component evolves by `a` going to `3a/2` when even and to `(3a+1)/2` when odd, which is a three-halves walk of the kind that Collatz-style problems are made of, and the counter `b` is a ledger on its parities.

## Proof lead

Restate the leaf as a parity-density condition, which is a short piece of bookkeeping and makes the problem legible. The counter starts at one, loses one on every even step and gains two on every odd step, so after any prefix `b = 1 + 2 (number of odd steps) - (number of even steps)`, and since `b` changes by at most one downward at a time, never reaching zero is exactly the statement that in every prefix the even steps number at most twice the odd steps. Proving that for the orbit of `(1, 1)` requires controlling the parity sequence of a three-halves walk, which is the same obstruction that makes Collatz hard: the parities behave like fair coin flips, so the expected odd fraction is one half and the inequality has enormous slack, but no method is known to force the parity statistics of a single orbit. So the leaf should be treated as currently unprovable and the useful work is twofold. First, run the orbit far out, record the minimum of `b` and the running odd fraction, and put the data in the index; that is cheap, it would confirm or refute the conjecture in practice, and it was not done for this dossier. Second, formalize the equivalence above as a separate lemma, since it is elementary, it is reusable for the other counter-program entries from the same source, and it replaces an iterated-map statement with a combinatorial one that a later argument can attack.

## Verification

Checked 2026-12-26 against wiki index commit `e6644cad7d149f75998ead5c85fbf1447d2ddba1` (`/api/info` read immediately before the evidence fetch). Evidence: `/api/brief/ceil-hydra-walk`, `/api/problem/ceil-hydra-walk` (files: `statements/ceil-hydra-walk.lean`; 2 declarations; progress open 1, solved 0, closed false), `/api/frontier/ceil-hydra-walk` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3409222`. Declaration URLs are pinned at `e6644cad7d149f75998ead5c85fbf1447d2ddba1`. `GET /api/dossier/ceil-hydra-walk` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. Immediately before this draft was written (2026-12-26), `GET /api/dossier/ceil-hydra-walk` returned HTTP 404 at index commit `e6644cad7d149f75998ead5c85fbf1447d2ddba1`. The problem was listed as `missing` and unclaimed in `/api/tasks?state=missing` at index commit `66133fdf2542e894b9f2490854d1f8662e0ff349`. This file is a local draft only.
