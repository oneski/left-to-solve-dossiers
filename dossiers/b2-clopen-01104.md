# Rolling-die Hamiltonian cycle on a fully labelled rectangle

**Left to Solve ID** `b2-clopen-01104`

TOPP Problem 68, closed-cycle fully labelled variant: given an `a × b` grid with every cell labelled by a die face, decide whether a standard die can be rolled along a Hamiltonian cycle that shows each cell's label on top on arrival and returns to the start. Is this NP-complete? The references are Buchin et al. (2007), De Biasi (2012) and Uljaj (2026).
[Wiki problem](https://wiki.lefttosolve.com/problem/b2-clopen-01104) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/c0e3ec23f8e58645c65641185b037a5eb204880c/statements/b2-clopen-01104.lean#L145-L146)

## Reduction and accepted work

There is no reduction file and no proof file. The root `OMA.S_b2_clopen_01104.main` [#3279734] is open, and the statement file has 17 definitions encoding the board, die orientations, rolls, the language `RollCycleLang` and `IsNPComplete`.

## Remaining Lean goal

The open leaf is `b2-clopen-01104`, declaration [#3279734]: `IsNPComplete RollCycleLang`. This needs membership in NP, which is easy since a cycle is a polynomial certificate, and NP-hardness. Both are measured in the encoding fixed by the 17 definitions. No reuse candidate is listed.

## Proof lead

Membership in NP is the cheap half and should be formalized first: a certificate is the cycle, and checking it means simulating die orientations. For hardness, the published reductions for rolling-cube puzzles with blocked or partially labelled cells (Buchin et al. 2007) do not cover the fully labelled closed-cycle case. A reduction would have to simulate blocked cells by labels that force or forbid passage. Unverified idea: reduce from Hamiltonian cycle in grid graphs (Itai–Papadimitriou–Szwarcfiter), with gadgets built from label patterns that a die cannot cross in particular orientations. Before attempting a formal proof, check the gadgets by brute-force search on small boards. If the fully labelled variant turns out to be polynomial-time solvable, the statement is false.

## Verification

Checked 2026-12-24 against wiki index commit `c0e3ec23f8e58645c65641185b037a5eb204880c` (`/api/info`, built 2026-12-25T02:05:55.495Z). Evidence: `/api/brief/b2-clopen-01104`, `/api/problem/b2-clopen-01104` (files: `statements/b2-clopen-01104.lean`; 18 declarations; progress open 1, solved 0, closed false), `/api/frontier/b2-clopen-01104` (openNeeded 1, settled false, disproved false), declaration paging (18 records), and declaration records `/api/decl/3279734`. Declaration URLs are pinned at `c0e3ec23f8e58645c65641185b037a5eb204880c`. `GET /api/dossier/b2-clopen-01104` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
