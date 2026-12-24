# Levine's conjecture: Langford sequences of triplets L(3, n) exist for all admissible n ≥ 9

**Left to Solve ID** `levine-conjecture-langford-triplet-sequences`

A Langford sequence of triplets `L(3, n)` is a sequence of length `3n` in which each symbol `j ∈ {1, …, n}` occurs exactly three times, and consecutive occurrences of `j` have exactly `j` entries between them. Levine proved that such a sequence can exist only if `n ≡ 0, 1, 8 (mod 9)`, and conjectured that the condition is also sufficient for `n ≥ 9`.

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/f7239b762482fd2a64e09494420a69cd03eea23d/statements/levine-conjecture-langford-triplet-sequences.lean#L62-L64) · [Wiki problem](https://wiki.lefttosolve.com/problem/levine-conjecture-langford-triplet-sequences)

## Reduction and accepted work

The wiki index lists only `statements/levine-conjecture-langford-triplet-sequences.lean`. There is no reduction file and no accepted proof. Progress is open 1, solved 0, closed false.

The module documentation cites arXiv:2612.27446, Problem 8.2, first part, with Levine’s 1968 paper as the origin of the conjecture. The same documentation records that Corollary 1.5 of the source proves existence for all sufficiently large admissible `n`, with no explicit threshold. That published asymptotic result is catalogue context; it is not an indexed Lean theorem on this problem. The second part of Problem 8.2, concerning `L(4, n)`, is explicitly not stated here.

The Lean predicate `IsLangfordTriplet n s` uses 0-based positions `Fin (3 * n)`, symbols in `Finset.Icc 1 n`, card-3 occurrence sets, and the consecutive-gap equation `q = p + j + 1`.

The frontier cheapest path is `via=[]` with `openNeeded=1`, `ready=0`, `reduced=False`, `settled=False`. The single open leaf is the root.

## Remaining Lean goal

The only open leaf is node `levine-conjecture-langford-triplet-sequences`, declaration `OMA.S_levine_conjecture_langford_triplet_sequences.main` [#3210177], status `open`.

```lean
∀ n : ℕ, 9 ≤ n → (n % 9 = 0 ∨ n % 9 = 1 ∨ n % 9 = 8) → ∃ s : Fin (3 * n) → ℕ, IsLangfordTriplet n s
```

No reuse candidate is marked ready (`reuseOpenId=null`, `sameStatementTotal=0`).

## Proof lead

The concrete next step is to extract an explicit threshold `N` from Corollary 1.5 of arXiv:2612.27446 and then construct `L(3, n)` for every admissible `n` with `9 ≤ n < N`. The asymptotic theorem would close the tail; the remaining finite range is a certificate problem: exhibit one sequence, or one Skolem-type starter, for each missing residue class in that range.

A second route is a direct inductive construction in the three admissible residue classes, using hooked or near-Langford starters as in the classical `L(2, n)` constructions. Any such construction must match the Lean gap convention `q = p + j + 1`.

Both routes are unverified in Lean. This draft did not compute `L(3, n)` for any `n`, and it did not download the arXiv source to extract the implicit threshold.

## Verification

Checked 2026-12-23. Wiki index commit `f7239b762482fd2a64e09494420a69cd03eea23d`, index build `2026-12-24T02:52:21.687Z`. Evidence used: brief, problem, frontier, dossier HTTP 404, failures HTTP 200 with 0 reports, and `GET /api/decl/3210177`. Indexed files: `statements/levine-conjecture-langford-triplet-sequences.lean` only. Full upstream `main` sources were not downloaded; the pinned wiki declaration and module documentation were used. No Lean compilation and no `oma.sh check` were performed. This file is a local draft only.
