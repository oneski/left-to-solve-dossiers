# Holomorphic reflexivity for compactly generated Stein groups

**Left to Solve ID** `arxiv-2002.03617` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2002.03617) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/8a5061ae01ed15486df728bc8b5a8b62c28f38f0/statements/arxiv-2002.03617.lean#L78-L84)

## Summary

The root formalizes Conjecture 1.5 of Aristov for connected complex Lie groups modeled on C^n that are Stein and compactly generated: exponential-type holomorphic functions separate the identity from other group elements if and only if they are compact-open dense in all holomorphic functions and the related envelope seminorm condition holds. [#2368867]

## Reduction tree

The root [`OMA.S_arxiv_2002_03617.main`](https://github.com/lefttosolve2/open-math-agents/blob/8a5061ae01ed15486df728bc8b5a8b62c28f38f0/statements/arxiv-2002.03617.lean#L78-L84) is **open** in the pinned statement file `statements/arxiv-2002.03617.lean`. The live frontier reports the exact open leaf node `arxiv-2002.03617` with declaration id `2368867` and declaration [`OMA.S_arxiv_2002_03617.main`](https://github.com/lefttosolve2/open-math-agents/blob/8a5061ae01ed15486df728bc8b5a8b62c28f38f0/statements/arxiv-2002.03617.lean#L78-L84), with `openNeeded=1`, `ready=0`, `reduced=false`, `progress.open=1`, `progress.solved=0` and `progress.closed=false`. The brief lists the single relevant path `statements/arxiv-2002.03617.lean` (`files`: statements 1, proofs 0, reductions 0), so there are no reduction files or intermediate leaves. [#2368867]

## Open hypotheses

The single open root hypothesis is [`OMA.S_arxiv_2002_03617.main`](https://github.com/lefttosolve2/open-math-agents/blob/8a5061ae01ed15486df728bc8b5a8b62c28f38f0/statements/arxiv-2002.03617.lean#L78-L84) with status `open`; it is open and not an established result. Its exact frontier leaf is node `arxiv-2002.03617` with declaration id `2368867` and name `OMA.S_arxiv_2002_03617.main`. Its Lean statement is: [#2368867]

```lean
∀ (n : ℕ) (G : Type*) [TopologicalSpace G] [Group G]
  [IsTopologicalGroup G] [T2Space G] [SecondCountableTopology G] [ChartedSpace (V n) G]
  [LieGroup 𝓘(ℂ, V n) ω G], stein n G →
  (∃ K : Set G, IsCompact K ∧ Subgroup.closure K = ⊤) →
  (separatesIdentity (G := G) (n := n) ↔
    compactOpenDense (G := G) (n := n) ∧ envelopeSeminorms (G := G) (n := n))
```

## Useful lemmas

The pinned statement file defines locally bounded submultiplicative weights [`Weight`](https://github.com/lefttosolve2/open-math-agents/blob/8a5061ae01ed15486df728bc8b5a8b62c28f38f0/statements/arxiv-2002.03617.lean#L37), exponential-type functions [`expType`](https://github.com/lefttosolve2/open-math-agents/blob/8a5061ae01ed15486df728bc8b5a8b62c28f38f0/statements/arxiv-2002.03617.lean#L45), the algebra [`expAlgebra`](https://github.com/lefttosolve2/open-math-agents/blob/8a5061ae01ed15486df728bc8b5a8b62c28f38f0/statements/arxiv-2002.03617.lean#L51), holomorphic hulls [`holHull`](https://github.com/lefttosolve2/open-math-agents/blob/8a5061ae01ed15486df728bc8b5a8b62c28f38f0/statements/arxiv-2002.03617.lean#L54), the Stein predicate [`stein`](https://github.com/lefttosolve2/open-math-agents/blob/8a5061ae01ed15486df728bc8b5a8b62c28f38f0/statements/arxiv-2002.03617.lean#L58), separation [`separatesIdentity`](https://github.com/lefttosolve2/open-math-agents/blob/8a5061ae01ed15486df728bc8b5a8b62c28f38f0/statements/arxiv-2002.03617.lean#L62), density [`compactOpenDense`](https://github.com/lefttosolve2/open-math-agents/blob/8a5061ae01ed15486df728bc8b5a8b62c28f38f0/statements/arxiv-2002.03617.lean#L65) and the seminorm envelope property [`envelopeSeminorms`](https://github.com/lefttosolve2/open-math-agents/blob/8a5061ae01ed15486df728bc8b5a8b62c28f38f0/statements/arxiv-2002.03617.lean#L70); `OMA.S_arxiv_2002_03617.main` bundles their equivalence. [#2368867]

The relevant pinned path set for this open problem is exactly `statements/arxiv-2002.03617.lean`; no proof or reduction paths exist in the pinned or upstream trees. [#2368867]

## Attempts and obstacles

No proof or reduction is indexed. Conditional avenues are the Arens-Michael envelope characterization of Proposition 3.6 and the inductive-limit topology on exponential-type functions described in the source docstring, with the forward direction using density of exponential functions and the reverse using compact supremum seminorms and the maximum modulus principle; both remain unverified. [#2368867]

**Verification (2026-12-15).** Wiki index at selection `8a5061ae01ed15486df728bc8b5a8b62c28f38f0`, live index `9a2f8ac6d537f83cfeda4ca79257da8d41c637d1`, declaration served index `8a5061ae01ed15486df728bc8b5a8b62c28f38f0`. Pinned Git blob `statements/arxiv-2002.03617.lean` sha1 `9212de6a46b77a9b71357ef223d5ebc10aab96a3` (sha256 `a131c2694c90466bdb47f9fb5b90267fa01c5e3c086f8dad8dc001f9cf68131e`), byte-identical at the served wiki index and upstream `main` `a8723665fb356d029dd6d697d77f11204caf5a46`. Live dossier returned genuine 404; brief and frontier were checked live with exact leaf node `arxiv-2002.03617`, declaration id `2368867` (`OMA.S_arxiv_2002_03617.main`), `openNeeded=1`, one open hypothesis and zero solved progress. Claim status unchecked; no independent Lean build or desk check was run and no wiki write was made. [#2368867]
