# Bonus Cryptid: stopping of an arithmetic walk

**Left to Solve ID** `bonus-cryptid-bb25`

"Bonus Cryptid" is a busy-beaver "cryptid", a small Turing machine whose behaviour reduces to a Collatz-like arithmetic walk; it is described on the bbchallenge wiki. The Lean root asks whether the walk started from the configuration `(1287547464911049659, 10)` eventually stops, that is, reaches `none` by attempting a decrement at zero. The module documentation notes that leaving the given rules at `A(3q+2, 0)` does not assert that the underlying machine halts.
[Wiki problem](https://wiki.lefttosolve.com/problem/bonus-cryptid-bb25) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/bonus-cryptid-bb25.lean#L29-L31)

## Reduction and accepted work

There is no reduction file and no proof file. The root `OMA.S_bonus_cryptid_bb25.main` [#3231628] is open. The only definition is `advanceWalk : Option (ℕ × ℕ) → Option (ℕ × ℕ)`.

## Remaining Lean goal

The open leaf is `bonus-cryptid-bb25`, declaration [#3231628]: `∃ t : ℕ, advanceWalk^[t] (some (1287547464911049659, 10)) = none`. A proof needs an explicit `t`, or an argument that the walk must stop. A disproof needs an invariant showing that it never stops.

## Proof lead

Cryptids are, by definition, machines whose halting is equivalent to a Collatz-type problem believed hard. If the walk stops within a feasible number of steps, a witness `t` can be checked in Lean by evaluating `advanceWalk` with kernel-efficient arithmetic, so the first step is to simulate the walk numerically with big integers and see whether it terminates in practice. If it runs on indefinitely, expect the problem to be as hard as a Collatz-type question, which is unverified and is the reason this machine is called a cryptid. Read `advanceWalk` in the pinned file to get the exact affine rules, which are not reproduced here.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (nearest `/api/info` snapshot, built 2026-12-25T02:44:12.340Z). Evidence: `/api/brief/bonus-cryptid-bb25`, `/api/problem/bonus-cryptid-bb25` (files: `statements/bonus-cryptid-bb25.lean`; 2 declarations; progress open 1, solved 0, closed false), `/api/frontier/bonus-cryptid-bb25` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3231628`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/bonus-cryptid-bb25` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
