# Modules with finitely generated cohomology

**Left to Solve ID** `arxiv-2305.08580`

## Summary

cohomology, and singularities of C*BG*, Conjecture 1.2, https://doi.org/10.1016/j.jpaa.2024.107667. In positive degrees, ordinary cohomology agrees with Tate cohomology. By Definition 2.2 and Remark 2.7, vanishing in all positive degrees also characterizes the no-cohomology objects of the stable module category. In the stable category of modules over a finite group algebra, morphisms are taken modulo maps through projectives and distinguished triangles are induced by short exact sequences. Thick subcategories therefore correspond to classes containing the projectives and closed under stable retracts and the two-out-of-three property for short exact sequences.

Root statement:

```lean
∀ (p : ℕ), p.Prime → ∀ (k G : Type u) [Field k] [CharP k p] [Group G] [Finite G] (M : Rep k G), HasFiniteCohomologyGenerators M ↔ InGeneratedStableThickClass M
```

The root declaration is status `open` and is not treated as proved. [#1069413]
[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/statements/arxiv-2305.08580.lean#L92-L95) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2305.08580)
Frontier: openNeeded=1, ready=0, reduced=False, settled=False, progress={'open': 1, 'solved': 0, 'closed': False}.

## Reduction tree

The frontier response lists no intermediate `via` nodes. The open leaves below are the recorded route.

## Open hypotheses

Open leaves on the cheapest frontier path (1). `ready` is the wiki reuse flag, not a checked proof.

- `arxiv-2305.08580` · `OMA.S_arxiv_2305_08580.main` · [#1069413] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/statements/arxiv-2305.08580.lean#L92-L95)
  File `statements/arxiv-2305.08580.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ (p : ℕ), p.Prime → ∀ (k G : Type u) [Field k] [CharP k p] [Group G] [Finite G] (M : Rep k G), HasFiniteCohomologyGenerators M ↔ InGeneratedStableThickClass M
```

## Useful lemmas

The fetched declaration pages contain no proved lemma outside the statement file.

## Attempts and obstacles

The failure index for target `arxiv-2305.08580` returned no reports.
`arxiv-2305.08580` has ready=false. No reuse proof was compared.

Next step, conditional on the indexed frontier and not Lean-checked here: prove the open leaves exactly as stated. The reduction theorems on the route then discharge their targets from those hypotheses. The root statement stays open until every leaf on a closing route is proved.

Verification: 2026-12-09. Wiki index commit `6b0658b70e2ecb29d81e8b29ceff156f30b508ba`; upstream commit from `/api/info` is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Root proof path `proofs/arxiv-2305.08580.lean` is not in the indexed file list. Leaf proof paths checked: proofs/arxiv-2305.08580.lean; present: none. The dossier endpoint returned no public dossier. Pending submissions and desk availability were not checked.
