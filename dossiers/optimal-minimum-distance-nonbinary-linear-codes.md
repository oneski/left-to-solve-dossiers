# Optimal minimum distance of a ternary [23, 8] linear code

**Left to Solve ID** `optimal-minimum-distance-nonbinary-linear-codes`

The problem asks whether a ternary linear code of length 23 and dimension 8 can have minimum distance 11. The indexed Lean statement is the existence of an 8-dimensional subspace of `(ZMod 3)^23` whose nonzero vectors all have Hamming weight at least 11.

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/2e08b2049145178378d55760d403c94217220c70/statements/optimal-minimum-distance-nonbinary-linear-codes.lean#L46-L49) · [Wiki problem](https://wiki.lefttosolve.com/problem/optimal-minimum-distance-nonbinary-linear-codes)

## Reduction and accepted work

The wiki index lists only `statements/optimal-minimum-distance-nonbinary-linear-codes.lean`. There is no reduction file and no accepted proof. Progress is open 1, solved 0, closed false.

The module documentation cites CodeTables for `q = 3`, `n = 23`, `k = 8`. The known bounds `10 ≤ d_3(23, 8) ≤ 11` are recorded as background: a `[23, 8, 10]_3` code comes from shortening a stored Bierbrauer–Edel code, and the upper bound 11 comes from a one-step Griesmer bound. Those bounds are not part of the Lean statement. The field is `ZMod 3`, the ambient space is `Fin 23 → ZMod 3`, and Hamming weight is `hammingNorm`.

The frontier cheapest path is `via=[]` with `openNeeded=1`, `ready=0`, `reduced=False`, `settled=False`. The single open leaf is the root.

The wiki declaration URLs for this problem are pinned to commit `2e08b2049145178378d55760d403c94217220c70`.

## Remaining Lean goal

The only open leaf is node `optimal-minimum-distance-nonbinary-linear-codes`, declaration `OMA.S_optimal_minimum_distance_nonbinary_linear_codes.main` [#3232033], status `open`.

```lean
∃ C : Submodule (ZMod 3) (Fin 23 → ZMod 3), Module.finrank (ZMod 3) C = 8 ∧ ∀ x ∈ C, x ≠ 0 → 11 ≤ hammingNorm x
```

No reuse candidate is marked ready.

## Proof lead

A concrete next step is to search for an explicit `8 × 23` generator matrix over `ZMod 3` and check the `3^8 − 1 = 6560` nonzero linear combinations. A successful matrix would be a Lean certificate: define the row space as a submodule, prove `finrank = 8` from linear independence of the rows, and verify the weight bound by a finite computation. This draft did not run that search, and no such matrix is indexed.

The complementary route is a nonexistence proof. That would require a bound stronger than the recorded one-step Griesmer estimate, or an exhaustive exclusion of 8-dimensional subspaces. Either route remains unverified in Lean. The background bounds `10 ≤ d_3(23, 8) ≤ 11` would also need formalization if a later dossier wants to conclude the exact value of `d_3(23, 8)`.

## Verification

Checked 2026-12-23. Wiki `/api/info` index commit `f7239b762482fd2a64e09494420a69cd03eea23d`, index build `2026-12-24T02:52:21.687Z`. Declaration URLs returned by the wiki for this problem are pinned to `2e08b2049145178378d55760d403c94217220c70`. Evidence used: brief, problem, frontier, dossier HTTP 404, failures HTTP 200 with 0 reports, and the pinned statement declaration [#3232033]. Indexed files: `statements/optimal-minimum-distance-nonbinary-linear-codes.lean` only. Full upstream `main` sources were not downloaded; the pinned wiki declaration and module documentation were used. No Lean compilation and no `oma.sh check` were performed. This file is a local draft only.
