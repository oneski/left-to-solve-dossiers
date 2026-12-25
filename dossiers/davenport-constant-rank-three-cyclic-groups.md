# Normalized Davenport constant of the groups C_n³

**Left to Solve ID** `davenport-constant-rank-three-cyclic-groups`

For a finite abelian group `G`, the Davenport constant `D(G)` is the least `l` such that every sequence of `l` elements of `G` has a non-empty zero-sum subsequence. Tao's optimization-constants page defines `C₅₃ = sup_{n≥2} (D(C_n³) − 1)/(n − 1)`. It is known that `3 ≤ C₅₃ ≤ 4`. The conjecture of Gao and Geroldinger (Expositiones Mathematicae 24, 2006) that `D(C_n³) = 3n − 2` is equivalent to `C₅₃ = 3`, which is what the Lean root asserts.
[Wiki problem](https://wiki.lefttosolve.com/problem/davenport-constant-rank-three-cyclic-groups) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/davenport-constant-rank-three-cyclic-groups.lean)

## Reduction and accepted work

There is no reduction file and no proof file. The root `OMA.S_davenport_constant_rank_three_cyclic_groups.main` [#3218225] is open, with two definitions: the Davenport constant and `C53` as a supremum.

## Remaining Lean goal

The open leaf is `davenport-constant-rank-three-cyclic-groups`, declaration [#3218225]: `C53 = 3`. Because `C53` is a supremum over all `n ≥ 2`, the leaf is equivalent to `D(C_n³) ≤ 3n − 2` for every `n`, given the known lower bound.

## Proof lead

`D(C_n³) = 3n − 2` is known when `n` is a prime power (Olson's theorem for `p`-groups), and Olson-type and multiplicativity arguments extend it to some `n` with few prime factors. As recalled here without a check, the general case is open because the inductive method of Gao–Geroldinger loses a constant at each composite step. A natural intermediate leaf is `n = pq` with distinct primes. The formal first step is a split of the root into the lower bound `D(C_n³) ≥ 3n − 2` (an explicit sequence, easy) and the upper bound. Then the upper bound for `p`-groups via Olson's theorem would be the first proved case. Mathlib has the Erdős–Ginzburg–Ziv theorem but not Olson's `p`-group Davenport theorem, as far as this draft knows.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (`/api/info` snapshots before and after the evidence fetch, built 2026-12-25T02:44:12.340Z). Evidence: `/api/brief/davenport-constant-rank-three-cyclic-groups`, `/api/problem/davenport-constant-rank-three-cyclic-groups` (files: `statements/davenport-constant-rank-three-cyclic-groups.lean`; 3 declarations; progress open 1, solved 0, closed false), `/api/frontier/davenport-constant-rank-three-cyclic-groups` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3218225`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/davenport-constant-rank-three-cyclic-groups` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
