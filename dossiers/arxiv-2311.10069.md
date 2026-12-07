# The fractional chromatic number of the plane is at least 4 (Conjecture 1)

**Left to Solve ID** `arxiv-2311.10069`

The supremum of fractional chromatic numbers of finite plane unit-distance graphs should equal four, while each individual finite graph has fractional chromatic number strictly below four. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2311.10069.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2311.10069)

## Reduction and accepted work

The checked wiki record is statement-only. No reduction or accepted helper proof is indexed for this root.

The wiki record contains the statement and no accepted reductions, so the root is the remaining goal.

The root itself is the open input; there is no accepted reduction route to trace.

## Remaining Lean goal

- `arxiv-2311.10069` · [Lean declaration 1031233](https://wiki.lefttosolve.com/api/decl/1031233).

```lean
IsLUB (Set.range fracChrom) 4 ∧ ∀ S : Finset P, fracChrom S < 4
```

## Proof lead

Split IsLUB into the uniform bound four and finite graphs approaching four, then separately prove strict inequality for each finite set. Work with the finite linear program over independent subsets and its dual. The indexed lower-bound result for the infinite plane does not automatically give finite witnesses approaching four without a finitary approximation bridge. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `11f4e7370d10c88084285a0edf6fa6345e013807`. The wiki reported no existing dossier. Upstream revision `480c335ac5c68105c151e2b5664104e475baa8d5` has no file at `proofs/arxiv-2311.10069.lean`. Full Lean source was not downloaded; the pinned wiki declaration record and indexed definition signatures are the evidence used. No reuse proof is proposed, and no oma.sh check or Lean computation was run. Pending submissions and desk availability were not checked. The checks cover the indexed declarations and exact proof paths. [Wiki record](https://wiki.lefttosolve.com/api/problem/arxiv-2311.10069)
