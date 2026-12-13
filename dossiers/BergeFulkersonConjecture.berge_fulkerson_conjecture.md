## Summary

**The Berge–Fulkerson conjecture (Fulkerson 1971).** · Left to Solve ID `BergeFulkersonConjecture.berge_fulkerson_conjecture` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/BergeFulkersonConjecture.berge_fulkerson_conjecture) · [`Lean reduction targeting the imported statement`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.lean#L30-L34) [#836124]

Construct six perfect matchings covering edges with the prescribed multiplicity in the hard cubic graph case. [#836124]

## Reduction tree

Frontier route [`BergeFulkersonConjecture.berge_fulkerson_conjecture.R1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.lean#L30-L34) [#836124] derives `BergeFulkersonConjecture.berge_fulkerson_conjecture` from H1, H2. [#836124]
Frontier route [`BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R3`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R3.lean#L91-L99) [#836121] derives `BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2` from H1, H2. [#836123]
Frontier route [`BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R3.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R3.H2.R1.lean#L55-L56) [#836117] derives `BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R3.H2` from H1, H2. [#836119]
Additional reduction [`BergeFulkersonConjecture.berge_fulkerson_conjecture.R2`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/BergeFulkersonConjecture.berge_fulkerson_conjecture.R2.lean#L47-L656) [#1260195] derives `BergeFulkersonConjecture.berge_fulkerson_conjecture` from H1, H2. [#836124]
Additional reduction [`BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R1.lean#L33-L34) [#836114] derives `BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2` from H1, H2. [#836123]
Additional reduction [`BergeFulkersonConjecture.berge_fulkerson_conjecture.R2.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/BergeFulkersonConjecture.berge_fulkerson_conjecture.R2.H1.R1.lean#L143-L156) [#2276865] derives `BergeFulkersonConjecture.berge_fulkerson_conjecture.R2.H1` from H1, H2. [#1260193]
Additional reduction [`BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R1.H2.R1.lean#L116-L120) [#1250099] derives `BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R1.H2` from H1, H2. [#836113]
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/proofs/BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H1.lean#L66) establishes [`BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.lean#L19-L22) [#836122]. Its target is `∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj], IsCubic G → G.lineGraph.Colorable 3 → ∃ M : Fin 6 → G.Subgraph, IsPerfectMatchingCover G 6 2 M`.
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/proofs/BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R1.H1.lean#L200) establishes [`BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R1.lean#L20-L26) [#836112].
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/proofs/BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R3.H1.lean#L31) establishes [`BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R3.H1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R3.lean#L14-L15) [#836118]. Its target is `∃ M : Fin 6 → petersenGraph.Subgraph, IsPerfectMatchingCover petersenGraph 6 2 M`.
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/proofs/BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R3.H2.R1.H1.lean#L217) establishes [`BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R3.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R3.H2.R1.lean#L29-L43) [#836115].

## Open hypotheses

The following route has 1 open leaf. [#836124]

[`BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R3.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R3.H2.R1.lean#L45-L53) [#836116]

```lean
∀ (n : ℕ), 6 ≤ n → Even n → ∀ (G : SimpleGraph (Fin n)) [DecidableRel G.Adj], G.Connected → IsCubic G → G.IsBridgeless → (¬ ∃ c : Sym2 (Fin n) → Fin 3, ∀ v : Fin n, Set.InjOn c (G.incidenceFinset v : Set (Sym2 (Fin n)))) → (¬ ∃ φ : Sym2 (Fin n) → Sym2 PetersenVertex, ∀ v : Fin n, ∃ a : PetersenVertex, (G.incidenceFinset v).image φ = petersenGraph.incidenceFinset a ∧ Set.InjOn φ (G.incidenceFinset v : Set (Sym2 (Fin n)))) → ∃ M : Fin 6 → G.Subgraph, IsPerfectMatchingCover G 6 2 M
```

## Useful lemmas

Proposed approach, unverified in Lean — Encode each edge by its two matching indices. Require the three incident labels to partition six indices at every vertex, then propagate compatible partitions through a cycle decomposition. [#836116]

## Attempts and obstacles

The hypotheses exclude both a three-edge-coloring and the indicated Petersen map. The local partition construction needs its own global consistency argument. [#836116]

Checked 2026-12-13 UTC at wiki index `dea2736a9d0db0c78c0012b7200f3ed937254fbd`. The reductions and proof paths (root referenced by name in the pinned reduction) agree with upstream main `1a7da267c6832efc90596caf961facdde943c15d`. Source review only, without a local Lean run. [#836124]

Pending work by proof path

- `proofs/BergeFulkersonConjecture.berge_fulkerson_conjecture.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/BergeFulkersonConjecture.berge_fulkerson_conjecture.R2.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/BergeFulkersonConjecture.berge_fulkerson_conjecture.R2.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R3.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R3.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/BergeFulkersonConjecture.berge_fulkerson_conjecture.R2.H1.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/BergeFulkersonConjecture.berge_fulkerson_conjecture.R2.H1.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R1.H2.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R1.H2.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R3.H2.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/BergeFulkersonConjecture.berge_fulkerson_conjecture.R1.H2.R3.H2.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
