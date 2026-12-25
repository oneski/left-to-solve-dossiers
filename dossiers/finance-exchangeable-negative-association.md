# Exchangeable negatively associated joint mixes

**Left to Solve ID** `finance-exchangeable-negative-association`

A joint mix with marginal `F` is a random vector with all marginals `F` and a constant sum. The question asks whether, for `n ≥ 4`, the existence of a negatively associated joint mix with marginal `F` implies the existence of an exchangeable one. The accepted result disproves this with an explicit finite counterexample.
[Wiki problem](https://wiki.lefttosolve.com/problem/finance-exchangeable-negative-association) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/finance-exchangeable-negative-association.lean) · [Accepted disproof](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/proofs/finance-exchangeable-negative-association.lean#L581-L584)

## Reduction and accepted work

There is no reduction file. The root `OMA.S_finance_exchangeable_negative_association.main` [#3313538] is closed by `OMA.disproof` [#3381997], which proves `¬ main`. The frontier marks it `disproved true`. According to the proof documentation, the counterexample has 12 rows, eight of weight 3 and four of weight 1. Each marginal has masses `(13, 7, 2, 6)/28` at `0, 1, 3, 6`, and the row sum is 7. Negative association is verified by a finite check over upper sets. Under exchangeability, both "a pair is all zero" and "a pair is at least 3" would have positive probability. These events on disjoint pairs cannot occur together, which contradicts negative association.

## Remaining Lean goal

There is no open leaf. The frontier reports `openNeeded 0` and `disproved true`. The refuted statement quantifies over all `n ≥ 4` and all probability measures `F` on `ℝ`, so a single `n` with a single `F` suffices. The documented counterexample uses events on two disjoint pairs of coordinates, which is consistent with `n = 4`. This draft did not confirm the value of `n` in the proof.

## Proof lead

The disproof settles the question as stated. A natural refinement is to ask for which marginals the implication does hold, for example continuous or unimodal `F`. The counterexample uses a four-point atomic marginal. Unverified: an atomless analogue may be obtainable by smoothing, but whether negative association survives smoothing is not checked.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (`/api/info` snapshots before and after the evidence fetch, built 2026-12-25T02:44:12.340Z). Evidence: `/api/brief/finance-exchangeable-negative-association`, `/api/problem/finance-exchangeable-negative-association` (files: `statements/finance-exchangeable-negative-association.lean`, `proofs/finance-exchangeable-negative-association.lean`; 70 declarations; progress open 0, solved 1, closed true), `/api/frontier/finance-exchangeable-negative-association` (openNeeded 0, settled true, disproved true), and declaration records `/api/decl/3313538`, `/api/decl/3381997`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/finance-exchangeable-negative-association` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
