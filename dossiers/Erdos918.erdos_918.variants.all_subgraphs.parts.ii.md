# Erdős Problem 918 — ii

**Left to Solve ID** `Erdos918.erdos_918.variants.all_subgraphs.parts.ii`

Is there a graph with $\aleph_{\omega+1}$ vertices and chromatic number $\aleph_1$ such that every subgraph on $\aleph_\omega$ vertices has chromatic number $\leq\aleph_0$? The exact root is recorded as open in the live frontier; The root proposition remains open by the recorded reduction tree and proof statuses described below. [#2476162]

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos918.erdos_918.variants.all_subgraphs.parts.ii) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/reductions/Erdos918.erdos_918.variants.all_subgraphs.parts.ii.R1.lean#L336-L337) [#2476162]

## Reduction and accepted work

The pinned tree contains no standalone statement file; it has 1 reduction file(s) and 1 proof-tree file(s), and its target is `@Erdos918.erdos_918.variants.all_subgraphs.parts.ii`. The pinned reduction result [`OMA.R_Erdos918_erdos_918_variants_all_subgraphs_parts_ii_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/reductions/Erdos918.erdos_918.variants.all_subgraphs.parts.ii.R1.lean#L336-L337) has live status `proved` and cites the target `@Erdos918.erdos_918.variants.all_subgraphs.parts.ii`; No standalone `statements/Erdos918.erdos_918.variants.all_subgraphs.parts.ii.lean` exists in the pinned tree. The root proposition is represented by its registered target name `@Erdos918.erdos_918.variants.all_subgraphs.parts.ii`; the pinned reduction result [`OMA.R_Erdos918_erdos_918_variants_all_subgraphs_parts_ii_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/reductions/Erdos918.erdos_918.variants.all_subgraphs.parts.ii.R1.lean#L336-L337) has status `proved` and its source theorem type explicitly cites that target. Reduction file `reductions/Erdos918.erdos_918.variants.all_subgraphs.parts.ii.R1.lean` (339 lines, 16 parsed declarations) is registered as [`OMA.R_Erdos918_erdos_918_variants_all_subgraphs_parts_ii_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/reductions/Erdos918.erdos_918.variants.all_subgraphs.parts.ii.R1.lean#L336-L337) (id [#2476162], status `proved`). Its derivation premises are [`OMA.R_Erdos918_erdos_918_variants_all_subgraphs_parts_ii_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/reductions/Erdos918.erdos_918.variants.all_subgraphs.parts.ii.R1.lean#L41-L44) (id [#2476148], status `open`). It also carries 11 proved lemma record(s). Its `main` declaration has source type `H1 → H2 → type_of% @Erdos918.erdos_918.variants.all_subgraphs.parts.ii`. Module documentation records: “# Erdős 918(ii). Eventual disagreement on long rows Author: Ethan (@Ethant35) Let κ = ℵ_(ω+1), with columns ordered by its initial ordinal. The remaining question asks for one κ by κ array of naturals. Whatever natural labels are assigned to the rows,”. Proof-tree files: `proofs/Erdos918.erdos_918.variants.all_subgraphs.parts.ii.R1.H1.lean` (4 lines, auxiliary hypothesis proof file).  [#2476162]

The live frontier reports `settled=false`, `reduced=true`, `disproved=false`, `openNeeded=1`, `1` frontier leaf/leaves, and `progress=open:1, solved:1, closed:false`. A reduction node derives its target from hypotheses and never proves the target by itself. [#2476162]

## Remaining Lean goal

The live frontier is open and reduced: `settled=false`, `reduced=true`, `openNeeded=1`, `ready=0`, `progress=open:1, solved:1, closed:false`. The target has no standalone statement-file declaration; the proved reduction results derive it from the hypotheses, and the reductions only derive the root from hypotheses. The remaining frontier leaves are:

- Leaf node `Erdos918.erdos_918.variants.all_subgraphs.parts.ii.R1.H2` is declaration [`OMA.R_Erdos918_erdos_918_variants_all_subgraphs_parts_ii_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/reductions/Erdos918.erdos_918.variants.all_subgraphs.parts.ii.R1.lean#L41-L44) (id [#2476148]) in `reductions/Erdos918.erdos_918.variants.all_subgraphs.parts.ii.R1.lean`, status `open`, `ready=false`. Source doc: “A fixed array defeats every assignment of natural labels. There is no separate local coloring condition or cardinal-valued chromatic constraint.”.

  ```lean
  let I := (ℵ_ (ω + 1) : Cardinal.{0}).ord.ToType ∃ F : I → I → ℕ, ∀ c : I → ℕ, ∃ x y : I, c x = c y ∧ ∃ t : I, ∀ k ≥ t, F x k ≠ F y k
  ```

These open declarations are not usable facts; none is proved by the partial reduction tree.


```lean
theorem erdos_918.variants.all_subgraphs.parts.ii :
    ∃ (V : Type u) (G : SimpleGraph V), #V = ℵ_ (ω + 1) ∧ G.chromaticCardinal = ℵ₁ ∧
    ∀ (H : G.Subgraph) (_ : #H.verts = ℵ_ ω), H.coe.chromaticCardinal ≤ ℵ₀
```

The formal root signature features universal quantification, existential quantification, conjunction, non-strict inequality, and equality. The pinned reduction result [`OMA.R_Erdos918_erdos_918_variants_all_subgraphs_parts_ii_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/reductions/Erdos918.erdos_918.variants.all_subgraphs.parts.ii.R1.lean#L336-L337) has recorded signature `H1 → H2 → type_of% @Erdos918.erdos_918.variants.all_subgraphs.parts.ii`, which matches its pinned source theorem type exactly after whitespace normalization and cites `@Erdos918.erdos_918.variants.all_subgraphs.parts.ii`; the brief title and Lean metadata are complete, so the root is taken from that actual pinned declaration record and the live brief rather than inferred. [#2476162]

## Proof lead

The target remains open at leaf node `Erdos918.erdos_918.variants.all_subgraphs.parts.ii.R1.H2`, declaration [`OMA.R_Erdos918_erdos_918_variants_all_subgraphs_parts_ii_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/reductions/Erdos918.erdos_918.variants.all_subgraphs.parts.ii.R1.lean#L41-L44) (id [#2476148]). Conditional, unverified lead: introduce the displayed antecedents in order and isolate the final conclusion as an auxiliary lemma `Erdos918_erdos_918_variants_all_subgraphs_parts_ii_R1_H2_conclusion`; check that each intermediate implication direction and strictness matches the source type. This is an unverified structural lead derived from the pinned source; no source in the pool supplies a proof of this leaf. [#2476162]

The formal scope is exactly the Lean declarations in the pinned tree (the pinned reduction/proof files listed above); no semantic strengthening or weakening outside those types was checked. [#2476162]

## Verification

Checked 2026-12-16 (UTC) against wiki pinned index `2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff` and upstream `main` `2a32fe21e0e80b43a0d044bdc4dcfd6d841bd4f7`. No standalone statement path exists; pinned reduction target path `reductions/Erdos918.erdos_918.variants.all_subgraphs.parts.ii.R1.lean` lines 336–337 for [`OMA.R_Erdos918_erdos_918_variants_all_subgraphs_parts_ii_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/reductions/Erdos918.erdos_918.variants.all_subgraphs.parts.ii.R1.lean#L336-L337), no accepted solution path, reduction files `reductions/Erdos918.erdos_918.variants.all_subgraphs.parts.ii.R1.lean`, and open leaf declaration paths include [`OMA.R_Erdos918_erdos_918_variants_all_subgraphs_parts_ii_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/reductions/Erdos918.erdos_918.variants.all_subgraphs.parts.ii.R1.lean#L41-L44). Pinned Git blobs: `proofs/Erdos918.erdos_918.variants.all_subgraphs.parts.ii.R1.H1.lean` sha1 `a75bc97f59a8164d187a0bbc40a55df50382d4b2` (sha256 `0d4578b8ac95a7c452a9a6945d691f759a154aed63c99df1cbbfa5e657454a60`); `reductions/Erdos918.erdos_918.variants.all_subgraphs.parts.ii.R1.lean` sha1 `b8f6c2899783dba169e9fdadee6bc9ee880f9966` (sha256 `2892661abfe88c9924a4dd8fdba3d3d819024417c689aeec1cc92b8b6321d1af`); these bytes were verified identical at the pinned index, the served declaration revision, and upstream `main` `2a32fe21e0e80b43a0d044bdc4dcfd6d841bd4f7`. The statement, reduction and proof files were parsed and reviewed, root and result types and polarity/statuses were matched to the source, citations were matched to live declaration records, and the frontier/leaf data were reconciled against fresh live reads. Limitations: no independent Lean build or desk check was run, claim status was not checked, and no wiki write was made. [#2476162]
