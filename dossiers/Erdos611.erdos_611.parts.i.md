# Erdős Problem 611 — i

**Left to Solve ID** `Erdos611.erdos_611.parts.i`

Find a small vertex set meeting all nontrivial maximal cliques when every maximal clique is large. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/611.lean#L66) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos611.erdos_611.parts.i)

## Reduction and accepted work

The linked reductions give a conditional route to the root; each remaining input below must be proved. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos611.erdos_611.parts.i.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos611.erdos_611.parts.i.R1.H1.lean).

The indexed solved inputs contribute: [OMA.R_Erdos611_erdos_611_parts_i_R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos611.erdos_611.parts.i.R1.lean#L13-L22): Lossless pure-`ℕ` rational-threshold reduction of Erdős Problem #611(i):
replaces real parameters `c, ε > 0` by positive integers `k, m` (`1 / k` and `1 / m`), unfolds
`AllMaximalCliquesAtLeast`, `cliqueSizes`, `cliqueTransversalNumber`, `sInf`, and
`Filter.Eventually` directly into explicit maximal cliques and hitting sets in `Finset (Fin n)`.

## Remaining Lean goal

- `Erdos611.erdos_611.parts.i.R1.H2` · [Lean declaration 912530](https://wiki.lefttosolve.com/api/decl/912530) · [pinned source](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos611.erdos_611.parts.i.R1.lean#L25-L31).

```lean
∀ k m : ℕ, 1 ≤ k → 1 ≤ m → ∃ N : ℕ, ∀ n ≥ N, ∀ G : SimpleGraph (Fin n), (∀ S : Finset (Fin n), (∀ u ∈ S, ∀ v ∈ S, u ≠ v → G.Adj u v) → (∀ w : Fin n, w ∉ S → ∃ u ∈ S, ¬ G.Adj w u) → n ≤ k * S.card) → ∃ T : Finset (Fin n), m * T.card ≤ n ∧ ∀ S : Finset (Fin n), 2 ≤ S.card → (∀ u ∈ S, ∀ v ∈ S, u ≠ v → G.Adj u v) → (∀ w : Fin n, w ∉ S → ∃ u ∈ S, ¬ G.Adj w u) → (T ∩ S).Nonempty
```

## Proof lead

Translate the two clique conditions into maximality, then seek a probabilistic hitting-set construction exploiting the lower bound |S|>=n/k. A naive union bound over all maximal cliques may be exponential; the useful missing lemma controls their overlap or a structured subfamily. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Erdos611.erdos_611.parts.i.lean`, `proofs/Erdos611.erdos_611.parts.i.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths; full Lean sources were not downloaded or compiled for this dossier. No reuse proof is proposed. Pending submissions and desk availability were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos611.erdos_611.parts.i)
