# The Erdős-Szemerédi sublinear bound for disjoint residue classes

**Left to Solve ID** `Erdos202.erdos_202.variants.erdos_szemeredi` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos202.erdos_202.variants.erdos_szemeredi) · [Lean result](https://github.com/lefttosolve2/open-math-agents/blob/60eafc3ba88882dbcc8ac77d90ba315b5e1c9dce/proofs/Erdos202.erdos_202.variants.erdos_szemeredi.lean#L792-L805)

## Summary

The file proves the Erdős-Szemerédi theorem for Problem 202: the maximal size of a family of disjoint residue classes with distinct moduli is little-o of N. [#148825]

## Reduction tree

The accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/60eafc3ba88882dbcc8ac77d90ba315b5e1c9dce/proofs/Erdos202.erdos_202.variants.erdos_szemeredi.lean#L792-L805) proves `Erdos202.erdos_202.variants.erdos_szemeredi` directly. Its type is `type_of% @Erdos202.erdos_202.variants.erdos_szemeredi`. The brief lists no reductions. [#148825]

## Open hypotheses

None. The exact root proposition is proved by the accepted result. [#148825]

## Useful lemmas

No reduction files or intermediate leaves are recorded for this problem. The root proposition is proved directly by the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/60eafc3ba88882dbcc8ac77d90ba315b5e1c9dce/proofs/Erdos202.erdos_202.variants.erdos_szemeredi.lean#L793-L805) in `proofs/Erdos202.erdos_202.variants.erdos_szemeredi.lean`, whose type is `type_of% @Erdos202.erdos_202.variants.erdos_szemeredi`. The proof repeatedly selects a prime dividing many moduli, keeps a single residue modulo that prime and divides it out. On the subfamily with at most K prime factors counted with multiplicity the descent stops after at most K divisions, and Legendre's formula bounds the mean number of prime factors while controlling the discarded moduli. The CRT criterion and reciprocal-prime estimates supply the counting input. [#148825]

## Attempts and obstacles

A concrete next step is an explicit rate, since the statement is only little-o. The prime-descent argument is the natural place to extract one. [#148825]

**Verification (2026-12-17).** The wiki brief and frontier show a settled root with no open leaves. The index at `60eafc3ba88882dbcc8ac77d90ba315b5e1c9dce` lists one proof file and no separate statement file. The accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/60eafc3ba88882dbcc8ac77d90ba315b5e1c9dce/proofs/Erdos202.erdos_202.variants.erdos_szemeredi.lean#L792-L805) has type `type_of% @Erdos202.erdos_202.variants.erdos_szemeredi`. Checked `proofs/Erdos202.erdos_202.variants.erdos_szemeredi.lean` (Git blob `ac5c6d79d3467d0322502416095fc1bb9c5e38a5`, SHA-256 `8b685f079716b537cdc1538f87143f2e6244e89355749080fbfddd40cf920477`) against the index and upstream `main` `46a59efc0b7d0becf6c380fcc674dcd99ec4819b`. No independent Lean build or desk check. [#148825]
