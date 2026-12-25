# BB(3,3) holdout 1RB1LB2LC_1LA2RB1RB_---0LA2LA: does it ever halt?

**Left to Solve ID** `bb33-holdout-397`

This is the 3-state, 3-symbol machine `1RB1LB2LC_1LA2RB1RB_---0LA2LA`, a BB(3,3) holdout, started in state A on a blank two-way tape. It halts only when state C reads 0. The wiki statement asserts the expected answer, that it **never halts**. A proof that it halts would refute the statement. The problem is **open**, with no proof attempts recorded on the wiki.
[Wiki problem](https://wiki.lefttosolve.com/problem/bb33-holdout-397) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/26deebcc0038f035ba0376359450fa83436b683e/statements/bb33-holdout-397.lean#L65-L66)

## Reduction and accepted work

There is no reduction and no proof file. The root `OMA.S_bb33_holdout_397.main` [#3409202] is the only hypothesis.

## Remaining Lean goal

Open leaf: **`bb33-holdout-397`**, declaration `OMA.S_bb33_holdout_397.main` [#3409202]:

`∀ n : ℕ, run n ≠ none`.

`rule` [#3409198] has exactly one `none` entry, `(C, 0)`. `step` [#3409199] updates a function tape `ℤ → Fin 3` and moves the head by `±1`. `run` [#3409201] iterates from `start` [#3409200], which is state A at head `0` on the all-zero tape. So the root asserts that the configuration "state C reading 0" is never reached. The transitions are: A: `0→1RB, 1→1LB, 2→2LC`; B: `0→1LA, 1→2RB, 2→1RB`; C: `0→halt, 1→0LA, 2→2LA`.

## Proof lead

For this draft we ran a local C simulation of this table, which Lean did not check. It runs `4·10⁹` steps without halting.
- **Growth.** The visited width grows like the square root of time: 11,597 cells at `2·10⁸` steps and 51,702 at `4·10⁹`, a ratio of about `√20`. The tape grows almost entirely to the right, with the left end at about `−70`.
- **Right end.** The tape is periodic, ending in repetitions of `0222` with a final `…021`.
- **Left part.** The tape is an irregular mixture of 1s and 2s.

Square-root growth suggests a sweeping process that adds a bounded amount per sweep. The irregular left region is presumably why standard deciders left it unresolved. A non-halting proof must show that state C never meets a 0. Zeros occur inside the tape, written by `C, 1 → 0LA`, and in the `0222` region. So the key lemma is an invariant: whenever the machine enters C (from `A, 2 → 2LC`), the cell to its left is nonzero. A practical route is to search for a regular-language (CTL) certificate over the observed block structure, then transcribe it into Lean as a closed invariant of `step`. Check the bbchallenge BB(3,3) records for existing analysis first.

## Verification

Checked 2026-12-25 against wiki index commit `26deebcc0038f035ba0376359450fa83436b683e` (`/api/info` snapshots before and after the evidence fetch, built 2026-12-25T04:00:51.646Z). Evidence: `/api/brief/bb33-holdout-397`, `/api/problem/bb33-holdout-397` (files: `statements/bb33-holdout-397.lean`; 7 declarations; progress open 1, solved 0, closed false), `/api/frontier/bb33-holdout-397` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3409202`. Declaration URLs are pinned at `26deebcc0038f035ba0376359450fa83436b683e`. `GET /api/dossier/bb33-holdout-397` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
