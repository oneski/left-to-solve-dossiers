# Isosceles-set bounds in the plane and in three-space (Erdős Problem 503 variants)

**Left to Solve ID** `Erdos503.erdos_503.variants`

The indexed variant record collects the planar statement that the largest isosceles set has cardinality 6, together with accepted proofs of that bound and of Croft's three-dimensional bound. [Wiki problem](https://wiki.lefttosolve.com/problem/Erdos503.erdos_503.variants)

`GET /api/frontier/Erdos503.erdos_503.variants` returned 404 with error `no statement of this problem in the index`. There is no `statements/Erdos503.erdos_503.variants.lean` on the problem file list. The mathematical text comes from the reduction and proof module docs.

## Reduction and accepted work

The problem file list contains:
- `reductions/Erdos503.erdos_503.variants.R2.R1.lean`
- `proofs/Erdos503.erdos_503.variants.R2.lean`
- `proofs/Erdos503.erdos_503.variants.R2.R1.H1.lean`
- `proofs/Erdos503.erdos_503.variants.R2.R1.H2.lean`
- `proofs/Erdos503.erdos_503.variants.R3.lean`

Progress on the problem payload is open 0, solved 2, closed false. The reduction `R2.R1` splits the planar `IsGreatest` claim into existence of a 6-point isosceles set and the upper bound that no larger isosceles set exists.

Accepted proofs:
- `OMA.solution` [#2556475] proves `H1` by taking a regular pentagon and its centre.
- `OMA.solution` [#2872196] proves `H2`: after normalizing a diameter, remaining points lie on the perpendicular bisector or two circular arcs, and those loci hold at most two further points.
- `OMA.solution` [#2920244] assembles `R2`.
- `OMA.solution` [#2149210] proves the three-dimensional variant `R3`. The proof doc cites Croft's bound and an equidistant decomposition, and says a regular configuration with centre and two poles attains the bound.

## Remaining Lean goal

No open declaration is listed on the problem record, and the frontier endpoint has no statement. The payload still reports `closed: false`. A later reader should treat the accepted proofs of `R2` and `R3` as the available closed work, and should not invent an open leaf that the index does not list.

The planar target recorded by the reduction doc is that 6 is the greatest cardinality of a planar isosceles set.

## Proof lead

No open leaf is indexed. The next check is to determine why `closed` is false while `open` is 0: possibly the parent variant node has no statement declaration, so the frontier cannot close it. If a statement for the parent ID is later added, the existing `R2` and `R3` proofs are the reuse candidates. This draft did not recompile those proofs.

## Verification

Checked 2026-12-23. Wiki index commit `f7239b762482fd2a64e09494420a69cd03eea23d`, built `2026-12-24T02:52:21.687Z`. Live GETs: brief 200, problem 200, frontier 404, dossier 404, failures 200 with no items. Reduction and proof declaration bodies were read from `/api/decl`. Declaration URLs cite `3d785b59e5a4c47d7367f0f2351f300bf340549e`. No GitHub API call, Lean compilation, or `oma.sh check` was performed. This file is a local draft only.
