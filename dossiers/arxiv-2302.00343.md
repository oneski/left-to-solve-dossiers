# Flag accuracy of MAT-free hyperplane arrangements

**Left to Solve ID** `arxiv-2302.00343`

## Summary

https://arxiv.org/abs/2302.00343 Problem 1.12, using Definition 2.12 and the exponent formula in Remark 2.13. We work in the essentialization as in §2.1, measuring each flat modulo the common intersection. The prescribed factorization of the characteristic polynomial at every flat in the flag is equivalent to freeness with the prescribed exponents there, by Terao's factorization and Abe's division theorem (https://arxiv.org/abs/1502.07520), applied up the flag.

Root statement:

```lean
∀ (K : Type) [Field K], ∀ n (A : Arrangement K n), (∀ H ∈ A, Module.finrank K H + 1 = n) → ∀ m (blocks : Fin m → Arrangement K n), IsMATPartition A blocks → let rank
```

The root declaration is status `open` and is not treated as proved. [#1068957]
[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/statements/arxiv-2302.00343.lean#L65-L76) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2302.00343)
Frontier: openNeeded=1, ready=0, reduced=False, settled=False, progress={'open': 1, 'solved': 0, 'closed': False}.

## Reduction tree

The frontier response lists no intermediate `via` nodes. The open leaves below are the recorded route.

## Open hypotheses

Open leaves on the cheapest frontier path (1). `ready` is the wiki reuse flag, not a checked proof.

- `arxiv-2302.00343` · `OMA.S_arxiv_2302_00343.main` · [#1068957] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/statements/arxiv-2302.00343.lean#L65-L76)
  File `statements/arxiv-2302.00343.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ (K : Type) [Field K], ∀ n (A : Arrangement K n), (∀ H ∈ A, Module.finrank K H + 1 = n) → ∀ m (blocks : Fin m → Arrangement K n), IsMATPartition A blocks → let rank
```

## Useful lemmas

The fetched declaration pages contain no proved lemma outside the statement file.

## Attempts and obstacles

The failure index for target `arxiv-2302.00343` returned no reports.
`arxiv-2302.00343` has ready=false. No reuse proof was compared.

Next step, conditional on the indexed frontier and not Lean-checked here: prove `arxiv-2302.00343` exactly as stated, including the quantifiers and bounds in the displayed signatures. The reduction theorems on the route then discharge their targets from those hypotheses. The root statement stays open until every leaf on a closing route is proved.

Verification: 2026-12-09. Wiki index commit `2833412018b05ee918168e6fb62de938663c18a3`; upstream commit from `/api/info` is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Cached upstream proof-tree sha `0aeb40eb020c95aa9f98486094e2c11fe18b1011` was used only as a prefilter; the live problem file list is the root-proof check. Root proof path `proofs/arxiv-2302.00343.lean` is not in the indexed file list. Leaf proof paths checked: proofs/arxiv-2302.00343.lean; present: none. The dossier endpoint returned no public dossier. Pending submissions and desk availability were not checked. No local Lean run and no `oma.sh check` were performed.
