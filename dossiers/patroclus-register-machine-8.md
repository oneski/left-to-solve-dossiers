# Patroclus: an eight-instruction register machine nobody can decide

**Left to Solve ID** `patroclus-register-machine-8`

"Patroclus" is an 8-instruction register machine, listed on the bbchallenge register-machine page, whose halting is unknown. The Lean root asserts that it never halts: `∀ n, run n ≠ none`. The module documentation describes the machine's behaviour in Collatz-like terms involving odd parts of integers, for example `5 ↦ 7` and `10 ↦ 14`.
[Wiki problem](https://wiki.lefttosolve.com/problem/patroclus-register-machine-8) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/patroclus-register-machine-8.lean)

## Reduction and accepted work

There is no reduction file and no proof file. The root `OMA.S_patroclus_register_machine_8.main` [#3261834] is open, with three definitions encoding the machine and `run`.

## Remaining Lean goal

The open leaf is `patroclus-register-machine-8`, declaration [#3261834]: `∀ n : ℕ, run n ≠ none`.

## Proof lead

The documentation's analysis reduces the machine to an arithmetic map on positive integers. Writing `n = 2^k(2a+1)`, the map acts on the odd part, and halving even inputs strictly decreases them. Formalize that reduction first, as a lemma equating `run` with iterations of the map, because it is the step most likely to be correct and reusable. Non-halting then becomes a statement that the arithmetic orbit avoids the halting configuration forever. Unverified: if the map is of `3x+1` type, as the name and source suggest, the leaf is likely out of reach, and the useful contribution is the verified reduction plus numerical evidence.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (`/api/info` snapshots before and after the evidence fetch, built 2026-12-25T02:44:12.340Z). Evidence: `/api/brief/patroclus-register-machine-8`, `/api/problem/patroclus-register-machine-8` (files: `statements/patroclus-register-machine-8.lean`; 4 declarations; progress open 1, solved 0, closed false), `/api/frontier/patroclus-register-machine-8` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3261834`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/patroclus-register-machine-8` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
