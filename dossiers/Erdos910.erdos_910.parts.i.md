# Erdős Problem 910 — i

**Left to Solve ID** `Erdos910.erdos_910.parts.i`

The target asks for a connected nontrivial subspace that is not homeomorphic to the given connected Euclidean subspace, under the listed continuum and compactness restrictions. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/910.lean#L51) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos910.erdos_910.parts.i)

## Reduction and accepted work

`Erdos910.erdos_910.parts.i.R1` has conditional conclusion `H1 → H2 → type_of% @Erdos910.erdos_910.parts.i`. `Erdos910.erdos_910.parts.i.R1.H2.R1` has conditional conclusion `H1 → H2 → OMA.R_Erdos910_erdos_910_parts_i_R1.H2`. The accepted sibling `Erdos910.erdos_910.parts.i.R1.H1` proves `OMA.R_Erdos910_erdos_910_parts_i_R1.H1`. Its role: Connected sets that contain a nondegenerate line segment. [R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos910.erdos_910.parts.i.R1.H2.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos910.erdos_910.parts.i.R1.H1.lean).

## Remaining Lean goal

Both leaves assume a connected nontrivial Euclidean subspace with no nontrivial compact connected subset and at most continuum many nontrivial connected subsets. They split according to hereditary density and seek a connected nontrivial subset Z not homeomorphic to X.

- `Erdos910.erdos_910.parts.i.R1.H2.R1.H1` · [Lean declaration 922929](https://wiki.lefttosolve.com/api/decl/922929).

```lean
∀ (n : ℕ) (X : Set (EuclideanSpace ℝ (Fin n))), IsConnected X → X.Nontrivial → (¬ ∃ K : Set (EuclideanSpace ℝ (Fin n)), K ⊆ X ∧ IsCompact K ∧ IsConnected K ∧ K.Nontrivial) → Cardinal.mk {Y : Set (EuclideanSpace ℝ (Fin n)) | Y ⊆ X ∧ IsConnected Y ∧ Y.Nontrivial} ≤ 𝔠 → (∀ Y : Set (EuclideanSpace ℝ (Fin n)), Y ⊆ X → IsConnected Y → Y.Nontrivial → X ⊆ closure Y) → ∃ Z ⊆ X, IsConnected Z ∧ Z.Nontrivial ∧ ¬ Nonempty (Z ≃ₜ X)
```
- `Erdos910.erdos_910.parts.i.R1.H2.R1.H2` · [Lean declaration 922930](https://wiki.lefttosolve.com/api/decl/922930).

## Proof lead

For the first leaf, exploit the hereditary density condition X⊆closure Y to distinguish a proper connected subspace by a topological invariant. For the second, use the failure of that condition to locate T and reduce to a smaller closure; homeomorphism obstruction remains essential. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Erdos910.erdos_910.parts.i.lean`, `proofs/Erdos910.erdos_910.parts.i.R1.H2.R1.H1.lean`, `proofs/Erdos910.erdos_910.parts.i.R1.H2.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos910.erdos_910.parts.i) Full Lean sources were not downloaded or compiled in this pass; the pinned declaration records and indexed solution signatures are the evidence used. No reuse proof was proposed or checked with `oma.sh check`. Pending submissions and desk availability were not checked.
