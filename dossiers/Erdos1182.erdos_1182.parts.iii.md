# Erdős problem 1182: the third part

**Left to Solve ID** `Erdos1182.erdos_1182.parts.iii` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1182.erdos_1182.parts.iii) · [Pinned sources](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/proofs/Erdos1182.erdos_1182.parts.iii.lean#L17-L61)

## Summary

A proof-only problem for part three of Erdős problem 1182, which asks for estimates of the functions `f(n)` and `F(n)` governing when `R(K₃,G) = 2n - 1` for connected graphs with `n` vertices. [#116458]

## Reduction tree

The problem has no separate statement file. Its single pinned path is `proofs/Erdos1182.erdos_1182.parts.iii.lean` (files: statements 0, proofs 1, reductions 0), which declares and proves [`solution`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/proofs/Erdos1182.erdos_1182.parts.iii.lean#L17-L61) [#116458]. There is no reduction; the frontier reports `settled=true`, `reduced=false`, `disproved=false`, `openNeeded=0`, no leaves and `progress = {"open": 0, "solved": 0, "closed": true}`.

## Open hypotheses

None: the file carries a finished proof rather than an open hypothesis. The proved proposition is [`solution`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/proofs/Erdos1182.erdos_1182.parts.iii.lean#L17-L61) [#116458], whose pinned type is:

```lean
type_of% @Erdos1182.erdos_1182.parts.iii
```

## Useful lemmas

The proof establishes the estimate for the third part directly, with no auxiliary declarations; the argument is a Ramsey-type counting for connected graphs with a bounded number of edges.

## Attempts and obstacles

Nothing remains open for the recorded part. Because the file carries no docstring, a reader should read the theorem type to recover which of `f` or `F` is estimated and in which direction; the dossier records that this part is settled with no intermediate leaves.

**Verification (2026-12-15).** Wiki index at selection `78a5671e7ce42920894b0be3e79fa4c01eda6f02`, live index `78a5671e7ce42920894b0be3e79fa4c01eda6f02`, declaration served index `78a5671e7ce42920894b0be3e79fa4c01eda6f02`. Pinned Git blobs: `proofs/Erdos1182.erdos_1182.parts.iii.lean` sha1 `54dee0106933a4dce38bfa41c24e99cf84578cbf`. File sha256: `proofs/Erdos1182.erdos_1182.parts.iii.lean` sha256 `914c07791af43164e98783de6cd3051cd8d5b97e3610fb2447a0b4131bf44140`. Every relevant path was byte-identical in the pinned index, the served declaration index and upstream `main` `ba0478460e9ed623bcda53a5430ed42a18764d02`. The live dossier endpoint returned a genuine 404 and the brief and frontier were read live with the exact declarations cited above. Claim status was unchecked; no independent Lean build or desk check was run and no wiki write was made.
