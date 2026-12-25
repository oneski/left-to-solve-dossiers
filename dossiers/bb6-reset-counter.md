# A six-state counter with resets whose fate is unknown

**Left to Solve ID** `bb6-reset-counter`

The six-state machine `1RB1LE_0LC0LB_1RD1LC_1RD1RA_1RF0LA_---1RE`, described on the bbchallenge wiki, behaves like a counter that is periodically reset. The Lean root asks whether the abstracted reset process runs forever. The process stops both on a halt and on entering the "translated cycle" case of the source, and the module documentation stresses that the latter does not mean the original machine halts.
[Wiki problem](https://wiki.lefttosolve.com/problem/bb6-reset-counter) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/bb6-reset-counter.lean#L29-L30)

## Reduction and accepted work

There is no reduction file and no proof file. The root `OMA.S_bb6_reset_counter.main` [#3268443] is open, with two definitions encoding the reset process and `run`.

## Remaining Lean goal

The open leaf is `bb6-reset-counter`, declaration [#3268443]: `∀ n : ℕ, run n ≠ none`. The process starts from `(0, 3)`, as the module documentation indicates. Because stopping includes the translated-cycle case, a proof of `main` shows more than non-halting of the machine: it also shows that the walk never enters that case.

## Proof lead

Read the reset rule in the pinned file and simulate the process far beyond the bbchallenge bounds to see whether it settles into a provable pattern. If the counter's reset times follow a Collatz-like map, the leaf is probably as hard as known cryptid problems. That is unverified. If the process eventually enters a periodic regime, a Lean proof by an explicit invariant on `run` is feasible. Note the asymmetry: if the process provably stops, the formal answer is `¬ main`, which does not decide the machine's halting because of the translated-cycle exit.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (`/api/info` snapshots before and after the evidence fetch, built 2026-12-25T02:44:12.340Z). Evidence: `/api/brief/bb6-reset-counter`, `/api/problem/bb6-reset-counter` (files: `statements/bb6-reset-counter.lean`; 3 declarations; progress open 1, solved 0, closed false), `/api/frontier/bb6-reset-counter` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3268443`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/bb6-reset-counter` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
