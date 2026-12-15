# Erdős problem 357: the second part, big-O version

**Left to Solve ID** `Erdos357.erdos_357.parts.ii.bigO_version` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos357.erdos_357.parts.ii.bigO_version) · [Pinned sources](https://github.com/lefttosolve2/open-math-agents/blob/e5edf07a5932fdf3ea21795c4e626a1bfbe514d6/proofs/Erdos357.erdos_357.parts.ii.bigO_version.lean#L7-L66)

## Summary

A proof-only problem for the big-O form of the second part of Erdős problem 357, with an explicit answer function `OMA.answer` and a single main theorem. [#158593]

## Reduction tree

The problem has no separate statement file. Its single pinned path is `proofs/Erdos357.erdos_357.parts.ii.bigO_version.lean` (files: statements 0, proofs 1, reductions 0), which declares and proves [`solution`](https://github.com/lefttosolve2/open-math-agents/blob/e5edf07a5932fdf3ea21795c4e626a1bfbe514d6/proofs/Erdos357.erdos_357.parts.ii.bigO_version.lean#L7-L66) [#158593]. There is no reduction; the frontier reports `settled=true`, `reduced=false`, `disproved=false`, `openNeeded=0`, no leaves and `progress = {"open": 0, "solved": 0, "closed": true}`.

## Open hypotheses

None: the file carries a finished proof rather than an open hypothesis. The proved proposition is [`solution`](https://github.com/lefttosolve2/open-math-agents/blob/e5edf07a5932fdf3ea21795c4e626a1bfbe514d6/proofs/Erdos357.erdos_357.parts.ii.bigO_version.lean#L7-L66) [#158593], whose pinned type is:

```lean
Erdos357.erdos_357.parts.ii.bigO_version.answer = OMA.answer →
      type_of% @Erdos357.erdos_357.parts.ii.bigO_version
```

## Useful lemmas

The proof establishes the big-O bound by the explicit construction in `OMA.answer` together with the asymptotic estimate contained in the main theorem. There are no auxiliary case lemmas.

## Attempts and obstacles

Nothing remains open for the recorded bound. The file has no docstring, so a reader should read the theorem type to recover which quantity is estimated and the direction of the big-O; the dossier records that the estimate is proved with no intermediate leaves.

**Verification (2026-12-15).** Wiki index at selection `e5edf07a5932fdf3ea21795c4e626a1bfbe514d6`, live index `e5edf07a5932fdf3ea21795c4e626a1bfbe514d6`, declaration served index `e5edf07a5932fdf3ea21795c4e626a1bfbe514d6`. Pinned Git blobs: `proofs/Erdos357.erdos_357.parts.ii.bigO_version.lean` sha1 `95974400b49bd52f222dc3e177c5c01fcf14bb11`. File sha256: `proofs/Erdos357.erdos_357.parts.ii.bigO_version.lean` sha256 `a4cbfc4e9a1c42616071894cbf8701e941c80d99f0b1dfaffac5201230131267`. Every relevant path was byte-identical in the pinned index, the served declaration index and upstream `main` `ba0478460e9ed623bcda53a5430ed42a18764d02`. The live dossier endpoint returned a genuine 404 and the brief and frontier were read live with the exact declarations cited above. Claim status was unchecked; no independent Lean build or desk check was run and no wiki write was made.
