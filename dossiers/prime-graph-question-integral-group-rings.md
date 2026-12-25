# The Prime Graph Question for integral group rings

**Left to Solve ID** `prime-graph-question-integral-group-rings`

Let `G` be a finite group and `V(ℤG)` the normalized units of its integral group ring. The Prime Graph Question of Kimmerle, as stated by Bächle and Margolis (arXiv:1305.7419), asks the following. If `V(ℤG)` contains an element of order `pq` for distinct primes `p` and `q`, must `G` itself contain an element of order `pq`?
[Wiki problem](https://wiki.lefttosolve.com/problem/prime-graph-question-integral-group-rings) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/c0e3ec23f8e58645c65641185b037a5eb204880c/statements/prime-graph-question-integral-group-rings.lean#L56-L59)

## Reduction and accepted work

There is no reduction file and no proof file. The only theorem is the root `OMA.S_prime_graph_question_integral_group_rings.main` [#3218802], status open, with two definitions, among them `normalizedUnits`.

## Remaining Lean goal

The open leaf is `prime-graph-question-integral-group-rings`, declaration [#3218802]:

```lean
∀ (G : Type*) [Group G] [Fintype G] (p q : ℕ), p.Prime → q.Prime → p ≠ q →
  (∃ u ∈ normalizedUnits G, orderOf u = p * q) → ∃ g : G, orderOf g = p * q
```

The leaf ranges over every finite group, and no reuse candidate is listed.

## Proof lead

The question is open in general. It is known for solvable groups (Kimmerle) and for many almost simple groups, via Kimmerle–Konovalov's reduction to almost simple groups and the HeLP method. A formal route starts with special cases. One option is abelian `G`, where torsion units of `ℤG` are trivial by Higman's theorem, so `V(ℤG)` torsion lies in `±G`. Another is groups of order `pq` itself. Both need the Higman trivial-unit theorem, which Mathlib does not have. Unverified: Kimmerle's solvable-group argument, which uses Hertweck's partial augmentation results and the Weiss/Cliff results for nilpotent groups, is the most substantial published result that could be adapted.

## Verification

Checked 2026-12-24 against wiki index commit `c0e3ec23f8e58645c65641185b037a5eb204880c` (`/api/info`, built 2026-12-25T02:05:55.495Z). Evidence: `/api/brief/prime-graph-question-integral-group-rings`, `/api/problem/prime-graph-question-integral-group-rings` (files: `statements/prime-graph-question-integral-group-rings.lean`; 3 declarations; progress open 1, solved 0, closed false), `/api/frontier/prime-graph-question-integral-group-rings` (openNeeded 1, settled false, disproved false), and declaration records `/api/decl/3218802`. Declaration URLs are pinned at `c0e3ec23f8e58645c65641185b037a5eb204880c`. `GET /api/dossier/prime-graph-question-integral-group-rings` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
