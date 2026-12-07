# An edge bound for vertex-maximal uniform hypergraphs

**Left to Solve ID** `arxiv-1808.00455`

For fixed k and r at least two and sufficiently large n, every vertex-k-maximal r-uniform hypergraph should satisfy the displayed binomial edge bound. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-1808.00455.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1808.00455)

## Reduction and accepted work

The wiki record contains only `statements/arxiv-1808.00455.lean`: no indexed reduction or accepted proof contributes an intermediate result. The root itself remains open.

## Remaining Lean goal

- `arxiv-1808.00455` · [exact Lean declaration](https://wiki.lefttosolve.com/api/decl/1025122).

```lean
∀ (k r : ℕ) (hk : 2 ≤ k) (hr : 2 ≤ r), ∃ N : ℕ, ∀ n : ℕ, N ≤ n → ∀ E : Finset (Finset (Fin n)), (∀ e ∈ E, e.card = r) → VertexMaximal r k E → (E.card : ℝ) ≤ (n.choose r : ℝ) - ((n - k).choose r : ℝ) + ((n : ℝ) / (k : ℝ) - 2) * (k.choose r : ℝ)
```

Definition context: [`OMA.S_arxiv_1808_00455.Conn`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-1808.00455.lean#L51-L52): The hypergraph with vertex set `V` and edge set `E` is connected.; [`OMA.S_arxiv_1808_00455.IsCut`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-1808.00455.lean#L54-L58); [`OMA.S_arxiv_1808_00455.KappaGe`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-1808.00455.lean#L61-L62): The vertex-connectivity of `(V, E)` is at least `m`.; [`OMA.S_arxiv_1808_00455.KbarGt`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-1808.00455.lean#L65-L67): Some sub-hypergraph of the hypergraph with edge set `E` has vertex-connectivity `> k`.; [`OMA.S_arxiv_1808_00455.VertexMaximal`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-1808.00455.lean#L69-L72).

## Proof lead

Analyze a minimum vertex cut and induct on the components it separates, using maximality to force all allowable cross-cut edges. The needed structural lemma should control dense blocks of size near k and account for the correction (n/k−2)·choose(k,r). Track natural subtraction in choose(n−k,r), and choose N large enough for every decomposition inequality used. This is an unverified research lead; no numerical range or Lean proof was checked, and no reuse proof is asserted.

## Verification

Checked 2026-12-07 against wiki index `11f4e7370d10c88084285a0edf6fa6345e013807`. The wiki dossier endpoint reported no existing dossier and the problem endpoint reported an open root. In the complete pinned upstream `main` proof tree at `480c335ac5c68105c151e2b5664104e475baa8d5`, the exact root and leaf path `proofs/arxiv-1808.00455.lean` is absent (root and leaf coincide). Statement and definition details above use indexed declaration records; full source bodies were not independently checked. Pending submissions and desk availability were not checked.
