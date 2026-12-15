# Morse-type integrals in nef classes on compact Hermitian manifolds

**Left to Solve ID** `arxiv-1906.09614` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1906.09614) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/statements/arxiv-1906.09614.lean#L88-L93)

## Summary

We present the compact complex manifold by a finite covering holomorphic atlas; every compact complex manifold has such a cover. In each chart, a real (1,1)-form is written `i ∑ Aₐᵦ dzᵦ ∧ dżₐ`. The overlap rule is `A ↦ Jᴴ A J`. Formally the root is a conditional implication, and it is **open**: no accepted proof or reduction closes it. The pinned statement is `∀ (X : Type*) [TopologicalSpace X] [T2Space X] [CompactSpace X] (n k : ℕ) (c : Charts X n k), isHolomorphicAtlas c → ∀ h A : Coeff n k, realForm c h → (∀ i z, z ∈ (c i).target → (h i z).PosDef) → realForm c A → closedForm c A → nef c h A → totalMass c A = sInf {r | ∃ u : X → ℝ, smoothPotential c u ∧ r = positiveMass c (representative c A u)}`. The frontier records the root itself as the only needed leaf. [#2368845]

## Reduction tree

The root [`OMA.S_arxiv_1906_09614.main`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/statements/arxiv-1906.09614.lean#L88-L93) in [statements/arxiv-1906.09614.lean](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/statements/arxiv-1906.09614.lean#L88-L93) has status **open** and is the exact formal target of this problem [#2368845].

## Open hypotheses

- [`OMA.S_arxiv_1906_09614.main`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/statements/arxiv-1906.09614.lean#L88-L93) [#2368845] in `statements/arxiv-1906.09614.lean` is **open** and is a needed leaf of the current frontier. Its statement is `∀ (X : Type*) [TopologicalSpace X] [T2Space X] [CompactSpace X] (n k : ℕ) (c : Charts X n k), isHolomorphicAtlas c → ∀ h A : Coeff n k, realForm c h → (∀ i z, z ∈ (c i).target → (h i z).PosDef) → realForm c A → closedForm c A → nef c h A → totalMass c A = sInf {r | ∃ u : X → ℝ, smoothPotential c u ∧ r = positiveMass c (representative c A u)}`. It is not a fact.

The root is open and depends on the needed leaves above; each needs a proof before the reduction can produce the root.

```lean
∀ (X : Type*) [TopologicalSpace X] [T2Space X] [CompactSpace X]
    (n k : ℕ) (c : Charts X n k), isHolomorphicAtlas c →
    ∀ h A : Coeff n k, realForm c h → (∀ i z, z ∈ (c i).target → (h i z).PosDef) →
    realForm c A → closedForm c A → nef c h A →
    totalMass c A = sInf {r | ∃ u : X → ℝ, smoothPotential c u ∧
      r = positiveMass c (representative c A u)}
```

## Useful lemmas

The statement file `statements/arxiv-1906.09614.lean` declares the root with an unfinished proof and no auxiliary reduction. We present the compact complex manifold by a finite covering holomorphic atlas; every compact complex manifold has such a cover. In each chart, a real (1,1)-form is written `i ∑ Aₐᵦ dzᵦ ∧ dżₐ`. The overlap rule is `A ↦ Jᴴ A J`. There is no accepted proof file, so no tactic-level evidence exists yet; the declaration is the formal target a solver must establish. [#2368845]

## Attempts and obstacles

The concrete next step is to prove the open root [`OMA.S_arxiv_1906_09614.main`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/statements/arxiv-1906.09614.lean#L88-L93). Ideal targets are the definitions introduced in the same file and any cited source result; a first lemma should connect the statement to the parsed objects and discharge the quantified hypotheses. No proof artifact for this root is present in the index. [#2368845]

**Verification (2026-12-15).** Wiki pinned index `78a5671e7ce42920894b0be3e79fa4c01eda6f02`, live index `c00e96ff94e7de150c51142b3bbc020c79116115`. Pinned Git blobs: `statements/arxiv-1906.09614.lean` sha1 `252166567b73e73ef6f4c30a7a47ab7747984afd` (sha256 `1c4ec317262e99d935e0449edb983c715bce2e0f6fbbd4df38140433f26b7a9f`); all byte-identical at upstream `main` `b58d73e55d7adf2218656b76f4d2f8370f756f24`. Statement, accepted proof and reduction files read in full; brief, frontier and declaration records checked live. No independent Lean build or desk check was run and no wiki write was made. Claim status unchecked. [#2368845]
