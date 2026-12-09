# Erdős Problem 567 (K33)

**Left to Solve ID** `Erdos567.erdos_567.parts.ii`

## Summary

Bound the Ramsey number of K₃,₃ against any graph without isolated vertices by a constant times the edge count of that graph. [Pinned root](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/567.lean#L69) [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos567.erdos_567.parts.ii)

```lean
theorem erdos_567.parts.ii : IsRamseySizeLinear K33
```

## Reduction tree

- `Erdos567.erdos_567.parts.ii.R1` derives `Erdos567.erdos_567.parts.ii` from its inputs. [#944712] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Erdos567.erdos_567.parts.ii.R1.lean#L34-L35)
- `Erdos567.erdos_567.parts.ii.R1.H2.R1` derives `Erdos567.erdos_567.parts.ii.R1.H2` from its inputs. [#944709] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Erdos567.erdos_567.parts.ii.R1.H2.R1.lean#L63-L79)

## Open hypotheses

[Current frontier](https://wiki.lefttosolve.com/api/frontier/Erdos567.erdos_567.parts.ii)

- `Erdos567.erdos_567.parts.ii.R1.H2.R1.H1` is indexed open. [#944706] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Erdos567.erdos_567.parts.ii.R1.H2.R1.lean#L17-L24) A uniform linear bound for the finitely many graphs with at most six vertices.

```lean
∃ C₀ : ℕ, 1 ≤ C₀ ∧ ∀ (n : ℕ), n ≤ 6 → ∀ (H : SimpleGraph (Fin n)), (∀ v : Fin n, ∃ w : Fin n, H.Adj v w) → ∀ C : SimpleGraph (Fin (C₀ * (Finset.univ.filter (fun p : Fin n × Fin n => p.1 < p.2 ∧ H.Adj p.1 p.2)).card)), (∃ a b : Fin 3 → Fin (C₀ * (Finset.univ.filter (fun p : Fin n × Fin n => p.1 < p.2 ∧ H.Adj p.1 p.2)).card), Function.Injective a ∧ Function.Injective b ∧ (∀ i j, a i ≠ b j) ∧ ∀ i j, C.Adj (a i) (b j)) ∨ (∃ g : Fin n → Fin (C₀ * (Finset.univ.filter (fun p : Fin n × Fin n => p.1 < p.2 ∧ H.Adj p.1 p.2)).card), Function.Injective g ∧ ∀ u v, H.Adj u v → ¬ C.Adj (g u) (g v))
```
- `Erdos567.erdos_567.parts.ii.R1.H2.R1.H2` is indexed open. [#944707] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Erdos567.erdos_567.parts.ii.R1.H2.R1.lean#L27-L34) The eventual linear Ramsey bound, with no condition on the finitely many exceptional sizes.

```lean
∃ C₀ : ℕ, 1 ≤ C₀ ∧ ∀ (n : ℕ), 6 < n → ∀ (H : SimpleGraph (Fin n)), (∀ v : Fin n, ∃ w : Fin n, H.Adj v w) → ∀ C : SimpleGraph (Fin (C₀ * (Finset.univ.filter (fun p : Fin n × Fin n => p.1 < p.2 ∧ H.Adj p.1 p.2)).card)), (∃ a b : Fin 3 → Fin (C₀ * (Finset.univ.filter (fun p : Fin n × Fin n => p.1 < p.2 ∧ H.Adj p.1 p.2)).card), Function.Injective a ∧ Function.Injective b ∧ (∀ i j, a i ≠ b j) ∧ ∀ i j, C.Adj (a i) (b j)) ∨ (∃ g : Fin n → Fin (C₀ * (Finset.univ.filter (fun p : Fin n × Fin n => p.1 < p.2 ∧ H.Adj p.1 p.2)).card), Function.Injective g ∧ ∀ u v, H.Adj u v → ¬ C.Adj (g u) (g v))
```

## Useful lemmas

- Accepted proof for `Erdos567.erdos_567.parts.ii.R1.H1`. [#179157] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/proofs/Erdos567.erdos_567.parts.ii.R1.H1.lean#L33-L69) Unpacking `K33 ⊑ C` into disjoint injective triples `a, b : Fin 3 → Fin M` with all 9 cross edges in `C`, counting edges of `H` via ordered pairs `p.1 < p.2`, and unpacking `IsRamseySizeLinear` eliminates `K33`, `completeBipartiteGraph`, `graphRamsey`, `IsContained`, `degree`, `DecidableRel`, `edgeSet.ncard`, `sInf`, and `ℝ`.

## Attempts and obstacles

- 2026-12-09 known barrier. Open EFRS93 conjecture; no uniform bound known [Failure history](https://wiki.lefttosolve.com/api/failures?target=Erdos567.erdos_567.parts.ii)

### Proof lead

For H1, use the finite Ramsey number for a six-clique versus a six-clique. A six-clique contains the indexed K₃,₃ and an independent six-set contains every complement embedding on at most six vertices. Treat the empty graph separately and use at least one edge for any nonempty H without isolated vertices. For H2, seek a bounded-degeneracy embedding of H in the complement of a K₃,₃-free graph, with the bound expressed in e(H) even when individual degrees in H are large. This is a proposed approach.

### Verification

Checked 2026-12-09 against wiki index `6b0658b70e2ecb29d81e8b29ceff156f30b508ba` and upstream main `62f5512761de50b128033827dc9056b2fbf014c1`. The root and displayed frontier proof paths were absent on that main revision: `proofs/Erdos567.erdos_567.parts.ii.lean`, `proofs/Erdos567.erdos_567.parts.ii.R1.H2.R1.H1.lean`, `proofs/Erdos567.erdos_567.parts.ii.R1.H2.R1.H2.lean`. The exact goals were checked against their Lean declaration records. No new Lean proof was checked.
