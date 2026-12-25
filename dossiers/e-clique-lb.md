# An explicit superconstant lower bound in the congested clique

**Left to Solve ID** `e-clique-lb`

Is there a graph property decidable in polynomial time such that every deterministic unicast congested-clique algorithm deciding it, with `O(log n)` bandwidth per pair per round, needs `ω(1)` rounds? The source is Drucker, Kuhn and Oshman (PODC 2014), and the definitions follow the TCS500 Atlas formalization TCS-6557. The Lean root asserts that such a property exists.
[Wiki problem](https://wiki.lefttosolve.com/problem/e-clique-lb) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/e-clique-lb.lean#L216-L225)

## Reduction and accepted work

There is no reduction file and no proof file. The root `OMA.S_e_clique_lb.main` [#3417488] is open. The statement file has 36 definitions: concrete multitape Turing machines for `InP`, local procedures run by every node (`LocalProc`), message delivery by ports, and `cliqueAnswer`.

## Remaining Lean goal

The open leaf is `e-clique-lb`, declaration [#3417488]. It asserts `∃ L, InP L ∧` the following: every deterministic valid local procedure `A` that answers `L` correctly on all simple graphs has, for every `B ≥ 1`, some `N` such that every `n ≥ max 2 N` admits a simple graph on which `A` has not answered within `B` rounds. That is, `A` cannot always answer within `B` rounds. Local computation is unbounded, and only communication is limited.

## Proof lead

Drucker, Kuhn and Oshman show that this kind of lower bound is hard to obtain. Superconstant congested-clique lower bounds for explicit problems would imply new circuit lower bounds, because a bounded-round clique protocol can be simulated by bounded-depth circuits of a certain kind. A proof of the leaf is therefore expected to need a circuit-complexity breakthrough. Before working on it, check the size accounting of the pinned model: whether the `O(log n)` bandwidth is enforced as a hard bit limit per message, and whether the `B` rounds count is independent of `n`. If the bandwidth is not enforced, the statement could be easier or false. This draft did not read those definitions. A realistic contribution is the formal reduction "this lower bound implies a circuit lower bound", which would document the barrier. That reduction is not a proof of the leaf.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (nearest `/api/info` snapshot, built 2026-12-25T02:44:12.340Z). Evidence: `/api/brief/e-clique-lb`, `/api/problem/e-clique-lb` (files: `statements/e-clique-lb.lean`; 37 declarations; progress open 1, solved 0, closed false), `/api/frontier/e-clique-lb` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3417488`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/e-clique-lb` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
