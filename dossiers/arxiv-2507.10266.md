# Directed coloring below a degree threshold without obstructions

**Left to Solve ID** `arxiv-2507.10266`

Under forbidden biclique and obstruction hypotheses, establish two sufficient degree conditions for a (Δ-1)-dicoloring. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2507.10266.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2507.10266)

## Reduction and accepted work

The frontier combines the following conditional reductions.

The wiki record contains the statement and no accepted reductions, so the root is the remaining goal.

The selected route lists its open inputs below.

## Remaining Lean goal

- `arxiv-2507.10266` · [Lean declaration 1033705](https://wiki.lefttosolve.com/api/decl/1033705).

```lean
∀ (n Δ : ℕ) (D : Digraph n), (∀ v, ¬ D v v) → 9 ≤ Δ → (∀ e : Fin Δ ↪ Fin n, ¬ IsBiclique D e) → ¬ ContainsObstruction D Δ → ((∀ v, inDegree D v * outDegree D v ≤ Δ ^ 2) → DiColorable D (Δ - 1)) ∧ ((∀ v, outDegree D v ≤ Δ) → (∃ v, outDegree D v = Δ) → DiColorable D (Δ - 1))
```

## Proof lead

Develop a minimal-counterexample extension lemma for DiColorable, using the loopless condition and Δ≥9. The first branch bounds the product of in- and out-degrees, whereas the second bounds only out-degree and requires equality somewhere; neither branch follows immediately from the other. Match the precise IsBiclique and ContainsObstruction predicates before adapting a structural directed-coloring argument. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `11f4e7370d10c88084285a0edf6fa6345e013807`. The wiki reported no existing dossier. Upstream revision `480c335ac5c68105c151e2b5664104e475baa8d5` has no file at `proofs/arxiv-2507.10266.lean`. The full Lean source was not downloaded; the pinned wiki declaration record supplies the statement and namespace. The checks cover the indexed declarations and exact proof paths. No Lean proof, computation, reuse match, pending-submission search, or desk availability check was performed. [Wiki record](https://wiki.lefttosolve.com/api/problem/arxiv-2507.10266)
