# Is Positivity decidable for integer linear recurrences of order 6?

**Left to Solve ID** `positivity-order-6`

The Positivity Problem asks, given an integer linear recurrence, whether all of its terms are nonnegative (or positive, depending on convention). The question here, from arXiv:2612.20630, is whether this is decidable for recurrences of order 6. The Lean root asserts `ComputablePred Positive`, with the encoding fixed in the statement file.
[Wiki problem](https://wiki.lefttosolve.com/problem/positivity-order-6) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/positivity-order-6.lean#L35-L36)

## Reduction and accepted work

There is no reduction file and no proof file. The root `OMA.S_positivity_order_6.main` [#3323225] is open, with three definitions, among them the encoding of order-6 integer recurrences and `Positive`.

## Remaining Lean goal

The open leaf is `positivity-order-6`, declaration [#3323225]: `ComputablePred Positive`. Read the pinned definition of `Positive` for the precise convention: strict or non-strict positivity, all terms or the terms from index 0, and the encoding of coefficients and initial values. The answer may depend on these details only through trivial reductions.

## Proof lead

Ouaknine and Worrell proved Positivity decidable up to order 5. They also showed that decidability at order 6 would yield effective bounds on Diophantine approximation, specifically on the Lagrange constants of certain transcendental numbers, that are currently out of reach. A proof of `ComputablePred Positive` is therefore expected to need a Diophantine breakthrough, while a disproof would require showing undecidability, which nobody expects. Partial results that could be formalized: the decidability of Positivity for simple recurrences (no repeated characteristic roots) up to order 9, as recalled here without a check, and the order-≤5 algorithm. Those are separate statements, not reductions of this leaf.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (nearest `/api/info` snapshot, built 2026-12-25T02:44:12.340Z). Evidence: `/api/brief/positivity-order-6`, `/api/problem/positivity-order-6` (files: `statements/positivity-order-6.lean`; 4 declarations; progress open 1, solved 0, closed false), `/api/frontier/positivity-order-6` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3323225`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/positivity-order-6` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
