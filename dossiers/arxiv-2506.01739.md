# arxiv-2506.01739

**Left to Solve ID** `arxiv-2506.01739`

The problem asks whether the extremal number of triples avoiding the specified eight-in-ten configuration, divided by n squared, tends to 3/16. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/statements/arxiv-2506.01739.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2506.01739)

## Reduction and accepted work

The selected conditional route is shown below; its reduction theorems require the remaining inputs, rather than asserting them unconditionally. [R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/arxiv-2506.01739.R1.lean)

The selected route lists its open inputs below.

## Remaining Lean goal

- `arxiv-2506.01739.R1.H1` · [Lean declaration 956901](https://wiki.lefttosolve.com/api/decl/956901). Lower bound (Pikhurko–Sun construction).

```lean
∀ a : ℝ, a < 3 / 16 → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → ∃ edges : Finset (Finset (Fin n)), (∀ e ∈ edges, e.card = 3) ∧ AvoidsEightInTen edges ∧ a * (n : ℝ) ^ 2 ≤ (edges.card : ℝ)
```
- `arxiv-2506.01739.R1.H2` · [Lean declaration 956902](https://wiki.lefttosolve.com/api/decl/956902). Upper bound (the open half).

```lean
∀ c : ℝ, 3 / 16 < c → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → ∀ edges : Finset (Finset (Fin n)), (∀ e ∈ edges, e.card = 3) → AvoidsEightInTen edges → (edges.card : ℝ) ≤ c * (n : ℝ) ^ 2
```

## Proof lead

Construct 3-uniform hypergraphs with density approaching 3/16 from below, and independently derive the matching upper bound from AvoidsEightInTen. The arbitrary real slack must be converted into an eventual integer threshold. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `b5e5328b95fd573da1ae6e0464c7d6c0395b071f`. The wiki reported no existing dossier. Upstream revision `1e99b5a3aec37484f26b0f846707cc3bc7f14151` has no file at `proofs/arxiv-2506.01739.lean`, `proofs/arxiv-2506.01739.R1.H1.lean`, `proofs/arxiv-2506.01739.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. Full Lean source bodies were not downloaded for this dossier; the linked pinned declarations and indexed signatures supply the goal evidence. No Lean compilation, new numerical experiment, pending-submission audit, or desk-availability check was performed. [Frontier](https://wiki.lefttosolve.com/api/frontier/arxiv-2506.01739)
