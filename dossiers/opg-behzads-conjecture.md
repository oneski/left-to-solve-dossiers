## Summary

**Total Colouring Conjecture (Behzad)** · Left to Solve ID `opg-behzads-conjecture` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/opg-behzads-conjecture) · [`Lean statement`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/statements/opg-behzads-conjecture.lean#L46-L50) [#1218570]

Color vertices and edges simultaneously with at most D+2 colors. [#1218570]

## Reduction tree

Frontier route [`opg-behzads-conjecture.R2`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/opg-behzads-conjecture.R2.lean#L449-L467) [#1055874] derives `opg-behzads-conjecture` from H1, H2. [#1218570]
Frontier route [`opg-behzads-conjecture.R2.H1.R2`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/opg-behzads-conjecture.R2.H1.R2.lean#L439-L453) [#1055853] derives `opg-behzads-conjecture.R2.H1` from H1, H2, H3. [#1055860]
Frontier route [`opg-behzads-conjecture.R2.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/opg-behzads-conjecture.R2.H2.R1.lean#L32-L36) [#1055859] derives `opg-behzads-conjecture.R2.H2` from H1, H2. [#1055861]
Frontier route [`opg-behzads-conjecture.R2.H2.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/opg-behzads-conjecture.R2.H2.R1.H2.R1.lean#L51-L53) [#1055856] derives `opg-behzads-conjecture.R2.H2.R1.H2` from H1, H2. [#1055858]
Additional reduction [`opg-behzads-conjecture.R1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/opg-behzads-conjecture.R1.lean#L205-L215) [#1055795] derives `opg-behzads-conjecture` from H1, H2. [#1218570]
Additional reduction [`opg-behzads-conjecture.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/opg-behzads-conjecture.R1.H2.R1.lean#L166-L178) [#1055786] derives `opg-behzads-conjecture.R1.H2` from H1, H2. [#1055788]
Additional reduction [`opg-behzads-conjecture.R2.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/opg-behzads-conjecture.R2.H1.R1.lean#L676-L678) [#1055843] derives `opg-behzads-conjecture.R2.H1` from H1, H2, H3. [#1055860]
Additional reduction [`opg-behzads-conjecture.R2.H1.R1.H3.R1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/opg-behzads-conjecture.R2.H1.R1.H3.R1.lean#L1419-L1433) [#1055826] derives `opg-behzads-conjecture.R2.H1.R1.H3` from H1, H2. [#1055829]
Additional reduction [`opg-behzads-conjecture.R2.H2.R1.H2.R2`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/opg-behzads-conjecture.R2.H2.R1.H2.R2.lean#L240-L243) [#2393386] derives `opg-behzads-conjecture.R2.H2.R1.H2` from H1, H2, H3. [#1055858]
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/proofs/opg-behzads-conjecture.R1.H1.lean#L103) establishes [`opg-behzads-conjecture.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/opg-behzads-conjecture.R1.lean#L23-L27) [#1055787]. Its target is `∀ (V : Type) [Fintype V] [Nonempty V] (G : SimpleGraph V) [DecidableRel G.Adj] (d : ℕ), G.IsRegularOfDegree d → G.IsBipartite → ∃ ce : G.edgeSet → Fin d, ∀ (e f : G.edgeSet), e ≠ f → (∃ v : V, v ∈ (e : Sym2 V) ∧ v ∈ (f : Sym2 V)) → ce e ≠ ce f`.
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/proofs/opg-behzads-conjecture.R2.H1.R1.H1.lean#L960) establishes [`opg-behzads-conjecture.R2.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/opg-behzads-conjecture.R2.H1.R1.lean#L32-L35) [#1055827]. Its target is `∀ (n : ℕ) (G : SimpleGraph (Fin n)) [DecidableRel G.Adj], G.Connected → G.IsRegularOfDegree 3 → ∃ (cv : Fin n → Fin 5) (ce : G.edgeSet → Fin 5), IsTotalColoring G cv ce`.
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/proofs/opg-behzads-conjecture.R2.H1.R1.H2.lean#L2912) establishes [`opg-behzads-conjecture.R2.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/opg-behzads-conjecture.R2.H1.R1.lean#L38-L41) [#1055828]. Its target is `∀ (n : ℕ) (G : SimpleGraph (Fin n)) [DecidableRel G.Adj], G.Connected → 3 ≤ G.minDegree → G.maxDegree = 4 → ∃ (cv : Fin n → Fin 6) (ce : G.edgeSet → Fin 6), IsTotalColoring G cv ce`.
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/proofs/opg-behzads-conjecture.R2.H1.R2.H1.lean#L9371) establishes [`opg-behzads-conjecture.R2.H1.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/opg-behzads-conjecture.R2.H1.R2.lean#L29-L43) [#1055844].
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/proofs/opg-behzads-conjecture.R2.H1.R2.H2.lean#L5234) establishes [`opg-behzads-conjecture.R2.H1.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/opg-behzads-conjecture.R2.H1.R2.lean#L47-L60) [#1055845].
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/proofs/opg-behzads-conjecture.R2.H1.R2.H3.lean#L10965) establishes [`opg-behzads-conjecture.R2.H1.R2.H3`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/opg-behzads-conjecture.R2.H1.R2.lean#L64-L95) [#1055846].
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/proofs/opg-behzads-conjecture.R2.H2.R1.H1.lean#L13) establishes [`opg-behzads-conjecture.R2.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/opg-behzads-conjecture.R2.H2.R1.lean#L19-L23) [#1055857]. Its target is `∀ (V : Type) [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj], 6 ≤ G.maxDegree → Fintype.card V ≤ G.maxDegree + 1 → ∃ (cv : V → Fin (G.maxDegree + 2)) (ce : G.edgeSet → Fin (G.maxDegree + 2)), IsTotalColoring G cv ce`.
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/proofs/opg-behzads-conjecture.R2.H1.R1.H3.R1.H1.lean#L345) establishes [`opg-behzads-conjecture.R2.H1.R1.H3.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/opg-behzads-conjecture.R2.H1.R1.H3.R1.lean#L35-L46) [#1055796].
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/proofs/opg-behzads-conjecture.R2.H2.R1.H2.R1.H1.lean#L157) establishes [`opg-behzads-conjecture.R2.H2.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/opg-behzads-conjecture.R2.H2.R1.H2.R1.lean#L33-L41) [#1055854].
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/proofs/opg-behzads-conjecture.R2.H2.R1.H2.R2.H3.lean#L12) establishes [`opg-behzads-conjecture.R2.H2.R1.H2.R2.H3`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/opg-behzads-conjecture.R2.H2.R1.H2.R2.lean#L28-L34) [#2393378].

## Open hypotheses

The following route has 1 open leaf. [#1218570]

[`opg-behzads-conjecture.R2.H2.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/opg-behzads-conjecture.R2.H2.R1.H2.R1.lean#L45-L49) [#1055855]

```lean
∀ (n D : ℕ) (G : SimpleGraph (Fin n)) [DecidableRel G.Adj], G.Connected → 6 ≤ D → G.maxDegree ≤ D → D + 2 ≤ n → ∃ (cv : Fin n → Fin (D + 2)) (ce : G.edgeSet → Fin (D + 2)), OMA.S_opg_behzads_conjecture.IsTotalColoring G cv ce
```

## Useful lemmas

Proposed approach, unverified in Lean — Delete a minimum-degree vertex and inspect the admissible color lists on its incident edges after coloring the smaller graph. Try repairing Hall deficiencies by swapping alternating color chains before assigning the vertex. [#1055855]

## Attempts and obstacles

An edge color must avoid both endpoint colors. A swap legal for ordinary edge coloring may violate an incidence condition. [#1055855]

Checked 2026-12-13 UTC at wiki index `dea2736a9d0db0c78c0012b7200f3ed937254fbd`. The statement, reductions and proof paths agree with upstream main `1a7da267c6832efc90596caf961facdde943c15d`. Source review only, without a local Lean run. [#1218570]

Pending work by proof path

- `proofs/opg-behzads-conjecture.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/opg-behzads-conjecture.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/opg-behzads-conjecture.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/opg-behzads-conjecture.R2.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/opg-behzads-conjecture.R2.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/opg-behzads-conjecture.R1.H2.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/opg-behzads-conjecture.R1.H2.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/opg-behzads-conjecture.R2.H1.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/opg-behzads-conjecture.R2.H1.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/opg-behzads-conjecture.R2.H1.R1.H3.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/opg-behzads-conjecture.R2.H1.R2.H1.lean` — pending listing for PR #227681 on a path already present on main, excluded from the proof evidence at 2026-12-13T04:44:43.894Z
- `proofs/opg-behzads-conjecture.R2.H1.R2.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/opg-behzads-conjecture.R2.H1.R2.H3.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/opg-behzads-conjecture.R2.H2.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/opg-behzads-conjecture.R2.H2.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/opg-behzads-conjecture.R2.H1.R1.H3.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/opg-behzads-conjecture.R2.H1.R1.H3.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/opg-behzads-conjecture.R2.H2.R1.H2.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/opg-behzads-conjecture.R2.H2.R1.H2.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/opg-behzads-conjecture.R2.H2.R1.H2.R2.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/opg-behzads-conjecture.R2.H2.R1.H2.R2.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/opg-behzads-conjecture.R2.H2.R1.H2.R2.H3.lean` — no entry at 2026-12-13T04:44:43.894Z
