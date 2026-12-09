# arxiv-2502.05875

**Left to Solve ID** `arxiv-2502.05875`

## Summary

The indexed record has no separate prose; the formal root is the Lean statement below.

Root statement:

```lean
∀ (I : Type) (M : CoxeterMatrix I), ∃ L : CompleteLattice (Biclosed M), (∀ a b : Biclosed M, L.le a b ↔ a.val ⊆ b.val) ∧ @IsSemidistributive _ L.toLattice ∧ @HasSeparatingFiniteQuotients _ L
```

The root declaration is status `open` and is not treated as proved. [#1071901]
[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/statements/arxiv-2502.05875.lean#L43-L48) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2502.05875)
Frontier: openNeeded=1, ready=0, reduced=False, settled=False, progress={'open': 1, 'solved': 0, 'closed': False}.

## Reduction tree

The frontier response lists no intermediate `via` nodes. The open leaves below are the recorded route.

## Open hypotheses

Open leaves on the cheapest frontier path (1). `ready` is the wiki reuse flag, not a checked proof.

- `arxiv-2502.05875` · `OMA.S_arxiv_2502_05875.main` · [#1071901] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/statements/arxiv-2502.05875.lean#L43-L48)
  File `statements/arxiv-2502.05875.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ (I : Type) (M : CoxeterMatrix I), ∃ L : CompleteLattice (Biclosed M), (∀ a b : Biclosed M, L.le a b ↔ a.val ⊆ b.val) ∧ @IsSemidistributive _ L.toLattice ∧ @HasSeparatingFiniteQuotients _ L
```

## Useful lemmas

The fetched declaration pages contain no proved lemma outside the statement file.

## Attempts and obstacles

The failure index for target `arxiv-2502.05875` returned no reports.
`arxiv-2502.05875` has ready=false. No reuse proof was compared.

Next step, conditional on the indexed frontier and not Lean-checked here: prove the open leaves exactly as stated. The reduction theorems on the route then discharge their targets from those hypotheses. The root statement stays open until every leaf on a closing route is proved.

Verification: 2026-12-09. Wiki index commit `2833412018b05ee918168e6fb62de938663c18a3`; upstream commit from `/api/info` is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Root proof path `proofs/arxiv-2502.05875.lean` is not in the indexed file list. Leaf proof paths checked: proofs/arxiv-2502.05875.lean; present: none. The dossier endpoint returned no public dossier. Pending submissions and desk availability were not checked.
