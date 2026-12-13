## Summary

**Local uniformization** · Left to Solve ID `LocalUniformization.local_uniformization_of_trdeg_le_three` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/LocalUniformization.local_uniformization_of_trdeg_le_three) · [`Lean reduction targeting the imported statement`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/LocalUniformization.local_uniformization_of_trdeg_le_three.R2.lean#L3605-L3811) [#965201]

Find regular local models dominated by the specified countable valuations. [#965201]

## Reduction tree

Frontier route [`LocalUniformization.local_uniformization_of_trdeg_le_three.R2`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/LocalUniformization.local_uniformization_of_trdeg_le_three.R2.lean#L3605-L3811) [#965201] derives `LocalUniformization.local_uniformization_of_trdeg_le_three` from H1, H2. [#965201]
Additional reduction [`LocalUniformization.local_uniformization_of_trdeg_le_three.R1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/LocalUniformization.local_uniformization_of_trdeg_le_three.R1.lean#L3722-L3928) [#965152] derives `LocalUniformization.local_uniformization_of_trdeg_le_three` from H1, H2. [#965201]
Additional reduction [`LocalUniformization.local_uniformization_of_trdeg_le_three.R3`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/LocalUniformization.local_uniformization_of_trdeg_le_three.R3.lean#L3627-L3833) [#965259] derives `LocalUniformization.local_uniformization_of_trdeg_le_three` from H1, H2. [#965201]
Additional reduction [`LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H1.R1.lean#L482-L495) [#2157793] derives `LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H1` from H1, H2. [#965113]
Additional reduction [`LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H2.R2`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H2.R2.lean#L254-L266) [#965108] derives `LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H2` from H1, H2. [#965114]
Additional reduction [`LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H2.R3`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H2.R3.lean#L38-L47) [#2156856] derives `LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H2` from H1, H2, H3. [#965114]
Additional reduction [`LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H2.R4`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H2.R4.lean#L130-L156) [#965112] derives `LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H2` from H1, H2. [#965114]
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/proofs/LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H2.R3.H1.lean#L356) establishes [`LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H2.R3.H1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H2.R3.lean#L20-L24) [#2156853]. Its target is `∀ (k F : Type) [Field k] [Field F] [Algebra k F] [Algebra.EssFiniteType k F] (p : ℕ) [Fact p.Prime] [CharP k p] [PerfectField k] (𝒪 : ValuationSubring F) (_ : ∀ x : k, algebraMap k F x ∈ 𝒪), Algebra.trdeg k F ≤ 1 → 𝒪.HasLocalUniformization k`.
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/proofs/LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H2.R4.H1.lean#L573) establishes [`LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H2.R4.H1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H2.R4.lean#L15-L21) [#965109].

## Open hypotheses

The following route has 2 open leaves. [#965201]

[`LocalUniformization.local_uniformization_of_trdeg_le_three.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/LocalUniformization.local_uniformization_of_trdeg_le_three.R2.lean#L589-L594) [#965165]

```lean
∀ (k F : Type) [Field k] [Field F] [Algebra k F] [Algebra.EssFiniteType k F] [Countable k] [Countable F] (O : ValuationSubring F) [Algebra k O] [IsScalarTower k O F], O ≠ ⊤ → Algebra.IsAlgebraic k (ResidueField O) → Algebra.trdeg k F = 2 → O.HasLocalUniformization k
```

[`LocalUniformization.local_uniformization_of_trdeg_le_three.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/LocalUniformization.local_uniformization_of_trdeg_le_three.R2.lean#L597-L602) [#965166]

```lean
∀ (k F : Type) [Field k] [Field F] [Algebra k F] [Algebra.EssFiniteType k F] [Countable k] [Countable F] (O : ValuationSubring F) [Algebra k O] [IsScalarTower k O F], O ≠ ⊤ → Algebra.IsAlgebraic k (ResidueField O) → Algebra.trdeg k F = 3 → O.HasLocalUniformization k
```

## Useful lemmas

Proposed approach, unverified in Lean — In transcendence degree two start with a finitely generated model containing the requested elements. Follow the center of the valuation through point blowups and seek a decreasing singularity invariant. [#965165] [#965166]

## Attempts and obstacles

A regular model elsewhere does not suffice. Verify domination and retention of the chosen elements at the final local ring. [#965165] [#965166]

Checked 2026-12-13 UTC at wiki index `dea2736a9d0db0c78c0012b7200f3ed937254fbd`. The reductions and proof paths (root referenced by name in the pinned reduction) agree with upstream main `1a7da267c6832efc90596caf961facdde943c15d`. Source review only, without a local Lean run. [#965201]

Pending work by proof path

- `proofs/LocalUniformization.local_uniformization_of_trdeg_le_three.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/LocalUniformization.local_uniformization_of_trdeg_le_three.R2.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/LocalUniformization.local_uniformization_of_trdeg_le_three.R2.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/LocalUniformization.local_uniformization_of_trdeg_le_three.R3.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/LocalUniformization.local_uniformization_of_trdeg_le_three.R3.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H1.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H1.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H2.R2.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H2.R2.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H2.R3.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H2.R3.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H2.R3.H3.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H2.R4.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/LocalUniformization.local_uniformization_of_trdeg_le_three.R1.H2.R4.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
