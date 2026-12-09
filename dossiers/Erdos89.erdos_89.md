# Erdős Problem 89

**Left to Solve ID** `Erdos89.erdos_89`

## Summary

Every n-point planar set should have at least a constant times n/√log n distinct distances. The current leaf concerns a nonconcentrated lattice extremizer with many popular motion multiplicity levels and rotation factors. [Pinned root](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/89.lean#L50) [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos89.erdos_89)

```lean
theorem erdos_89 :
    (fun (n : ℕ) => n/(n : ℝ).log.sqrt) =O[atTop]
      (fun n => (minimalDistinctDistances ℝ² n : ℝ))
```

## Reduction tree

- `Erdos89.erdos_89.R1` derives `Erdos89.erdos_89` from its inputs. [#955746] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Erdos89.erdos_89.R1.lean#L72-L77)
- `Erdos89.erdos_89.R1.H2.R2` derives `Erdos89.erdos_89.R1.H2` from its inputs. [#955673] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Erdos89.erdos_89.R1.H2.R2.lean#L92-L160)
- `Erdos89.erdos_89.R1.H2.R2.H2.R1` derives `Erdos89.erdos_89.R1.H2.R2.H2` from its inputs. [#955667] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Erdos89.erdos_89.R1.H2.R2.H2.R1.lean#L150-L177)

## Open hypotheses

[Current frontier](https://wiki.lefttosolve.com/api/frontier/Erdos89.erdos_89)

- `Erdos89.erdos_89.R1.H2.R2.H2.R1.H2` is indexed open. [#955666] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Erdos89.erdos_89.R1.H2.R2.H2.R1.lean#L127-L148) The outstanding inverse problem is restricted to minimizing sets with
many heavy middle richness scales and many distinct rotation multipliers.
Their distance counts need not be controlled by the full second moment.

## Useful lemmas

- Accepted proof for `Erdos89.erdos_89.R1.H1`. [#208770] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/proofs/Erdos89.erdos_89.R1.H1.lean#L668-L678) Para cada número de pontos, há uma configuração que atinge o mínimo e cujas coordenadas são inteiros algébricos reais. Parta de uma configuração que atinja o mínimo e introduza duas variáveis por ponto. Exija que as distâncias ao quadrado entre pontos distintos sejam positivas e que cada igualdade entre distâncias ao quadrado da configuração original continue válida. Esse sistema finito de condições polinomiais com coeficientes inteiros tem uma solução real. Pelo princípio de transferência para corpos reais fechados, ele admite uma solução em números algébricos reais. Ela preserva o número de pontos e tem no máximo o número original de distâncias. Uma dilatação por um inteiro positivo comum torna todas as coordenadas inteiras algébricas e preserva a contagem de distâncias. A desigualdade inversa decorre da inclusão no plano real.
- Accepted proof for `Erdos89.erdos_89.R1.H2.R2.H1`. [#208821] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/proofs/Erdos89.erdos_89.R1.H2.R2.H1.lean#L5-L6) Bound a subset on which the two pinned distances satisfy one polynomial relation.
- Accepted proof for `Erdos89.erdos_89.R1.H2.R2.H2.R1.H1`. [#955665] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/62f5512761de50b128033827dc9056b2fbf014c1/proofs/Erdos89.erdos_89.R1.H2.R2.H2.R1.H1.lean#L5870) Sparse middle richness scales or few rotation multipliers imply the required energy bound. This is the known easy regime: the outer scales and translations cost O(k n^3), light middle shells cost O(k n^3), and there are at most k heavy shells, each of cost O(n^3). For a fixed multiplier at most n^3 ordered distance quadruples are possible.

## Attempts and obstacles

- 2026-12-09 known barrier. open per prior team notes; no feasible proof path in triage [Failure history](https://wiki.lefttosolve.com/api/failures?target=Erdos89.erdos_89)

### Proof lead

Represent each equal-length ordered pair of edges by its complex rotation a and translation b. Group the induced motions by dyadic multiplicity and use the polynomial nonconcentration condition at each chosen pair of anchors to bound the number of coincident incidences. The missing estimate must exploit both k<J.card and the large image of a to derive the indexed S.card≤k·C·(distinctDistances S+1), with one C independent of k and S. This is a proposed approach.

### Verification

Checked 2026-12-09 against wiki index `6b0658b70e2ecb29d81e8b29ceff156f30b508ba` and upstream main `62f5512761de50b128033827dc9056b2fbf014c1`. The root and displayed frontier proof paths were absent on that main revision: `proofs/Erdos89.erdos_89.lean`, `proofs/Erdos89.erdos_89.R1.H2.R2.H2.R1.H2.lean`. The exact goals were checked against their Lean declaration records. No new Lean proof was checked.
