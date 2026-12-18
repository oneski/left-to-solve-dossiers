# Cvetković's invariant for the 6-cycle

**Left to Solve ID** `WrittenOnTheWallII.Test.C6_cvetkovic` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/WrittenOnTheWallII.Test.C6_cvetkovic) · [Lean result](https://github.com/lefttosolve2/open-math-agents/blob/c9bdfea2dd346fd16825511401096502d2df2b7a/proofs/WrittenOnTheWallII.Test.C6_cvetkovic.lean#L10-L20)

## Summary

A proof-only problem: the Cvetković quantity of `C6` is computed from the characteristic polynomial of the adjacency matrix. The claim is imported from `FormalConjectures.WrittenOnTheWallII.Test`. [#282260]

## Reduction tree

The problem has no separate statement file. Its single pinned path is `proofs/WrittenOnTheWallII.Test.C6_cvetkovic.lean` (files: statements 0, proofs 1, reductions 0), which declares and proves [`solution`](https://github.com/lefttosolve2/open-math-agents/blob/c9bdfea2dd346fd16825511401096502d2df2b7a/proofs/WrittenOnTheWallII.Test.C6_cvetkovic.lean#L10-L20) [#282260]. There is no reduction; the frontier reports `settled=true`, `reduced=false`, `disproved=false`, `openNeeded=0`, no leaves and `progress = {"open": 0, "solved": 0, "closed": true}`.

## Open hypotheses

None: the file carries a finished proof rather than an open hypothesis. The proved proposition is [`solution`](https://github.com/lefttosolve2/open-math-agents/blob/c9bdfea2dd346fd16825511401096502d2df2b7a/proofs/WrittenOnTheWallII.Test.C6_cvetkovic.lean#L10-L20) [#282260], whose pinned type is:

```lean
type_of% @WrittenOnTheWallII.Test.C6_cvetkovic
```

## Useful lemmas

The proof first shows that the characteristic polynomial of `C6.adjMatrix ℝ` equals the product of `X - λ` over the multiset `{2, -2, 1, 1, -1, -1}`, by expanding the characteristic matrix with `Matrix.det_succ_row_zero` and `cycleGraph_adj` and closing with `ring`. It then rewrites with `roots_multiset_prod_X_sub_C` and counts multiplicities.

[#282260]

## Attempts and obstacles

Nothing remains open. The identity `-i = 1 ↔ i = 5` for `i : Fin 6` is what makes the determinant computation close, so a reader should check that single combinatorial fact; the rest is polynomial arithmetic over `ℝ`.

[#282260]

**Verification (2026-12-17).** The wiki brief and frontier show a settled root with no open leaves. The index at `c9bdfea2dd346fd16825511401096502d2df2b7a` lists one proof file and no separate statement file. The accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/c9bdfea2dd346fd16825511401096502d2df2b7a/proofs/WrittenOnTheWallII.Test.C6_cvetkovic.lean#L10-L20) has type `type_of% @WrittenOnTheWallII.Test.C6_cvetkovic`. Checked `proofs/WrittenOnTheWallII.Test.C6_cvetkovic.lean` (Git blob `2d4b1c8a40ed8427c16d005b52a93b8d1290395b`, SHA-256 `321953418b4e34ef0790241275110525ebfcd8c5bf9b6abf0c989ad491ed2c7c`) against the index and upstream `main` `e382b252824fa808f1e66eadf56ae24aab2b1ca0`. No independent Lean build or desk check. [#282260]
