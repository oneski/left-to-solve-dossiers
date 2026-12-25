# A reversible 3-state Turing machine with fewer than 600 symbols and undecidable halting

**Left to Solve ID** `reversible-3-states-fewer-600`

Is there a deterministic reversible Turing machine with 3 states and 599 symbols whose halting problem, on valid finite configurations, is undecidable? The statement asserts that such a machine exists. The accepted proof builds a 3-state, 576-symbol machine.
[Wiki problem](https://wiki.lefttosolve.com/problem/reversible-3-states-fewer-600) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/reversible-3-states-fewer-600.lean#L76-L78) · [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/proofs/reversible-3-states-fewer-600.lean#L9781-L9783)

## Reduction and accepted work

There is no reduction file. The root `OMA.S_reversible_3_states_fewer_600.main` [#3409533] is solved by `OMA.solution` [#3434565], which combines `OMAPfURTM576.T_576_size` and `OMAPfURTM576.T_576_undecidable`. The proof file is very large: the wiki reports 1084 skipped declarations. According to its documentation, the construction proceeds in three steps:
1. Morita's 32-state, 3-symbol universal reversible machine URTM(32,3) simulates cyclic tag systems with halting.
2. Yokoyama (arXiv:2611.00153) converts it into a 3-state, 600-symbol reversible machine with 1572 rules.
3. Pruning a 24-symbol island, six dead marker symbols times four derived symbols each, leaves 576 symbols.

## Remaining Lean goal

There is no open leaf. The frontier reports `openNeeded 0` and `settled true`. `Valid 3 599 c` restricts inputs to the machine's own states and symbols, which the statement documentation explains is needed to prevent an extra symbol outside the alphabet.

## Proof lead

The root is closed with a 576-symbol witness. The natural next question is how small the alphabet of a 3-state reversible machine with undecidable halting can be. Further pruning would need a new encoding of tag-system configurations rather than dead-symbol removal. A formal re-check is cheap relative to the construction: the size claim `T_576_size` is decidable and can be confirmed with `decide` on the rule list.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (`/api/info` snapshots before and after the evidence fetch, built 2026-12-25T02:44:12.340Z). Evidence: `/api/brief/reversible-3-states-fewer-600`, `/api/problem/reversible-3-states-fewer-600` (files: `statements/reversible-3-states-fewer-600.lean`, `proofs/reversible-3-states-fewer-600.lean`; 11 declarations; progress open 0, solved 1, closed true), `/api/frontier/reversible-3-states-fewer-600` (openNeeded 0, settled true, disproved false), and declaration records `/api/decl/3409533`, `/api/decl/3434565`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/reversible-3-states-fewer-600` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
