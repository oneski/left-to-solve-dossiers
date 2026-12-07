# Inverse knapsack hull pairs

**Left to Solve ID** `arxiv-2609.28128`

Two conditions on valid inverse-knapsack hull pairs should be equivalent. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2609.28128.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2609.28128)

## Reduction and accepted work

This is a statement-only root: the indexed record has no reduction or accepted proof file.

No accepted proof file is listed on this selected route; the open inputs remain obligations.

## Remaining Lean goal

- **`arxiv-2609.28128`** — [declaration 1036389](https://wiki.lefttosolve.com/api/decl/1036389). Pinned context: [statements/arxiv-2609.28128.lean](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2609.28128.lean).

```lean
∀ W R : Hull, W.Valid → R.Valid → (EC W R ↔ FWC W R)
```

## Proof lead

Expand EC and FWC and prove each implication by transporting the defining feasible weights across the hull inequalities. Identify which separating-hyperplane or finite linear-duality lemma is needed; validity hypotheses must supply its boundedness and nonemptiness assumptions. This is an unverified research lead. No numerical range was tested or Lean checked for this dossier, and no reuse proof is proposed.

## Verification

Checked 2026-12-07 against wiki index `11f4e7370d10c88084285a0edf6fa6345e013807`. The problem and dossier endpoints were downloaded; the wiki reported no dossier and an open problem. The upstream `main` proof-tree snapshot at `17b53fc6e6af43569512a7bbb03f2e8452a7e810` has no file at `proofs/arxiv-2609.28128.lean`, `proofs/arxiv-2609.28128.lean`. Accepted paths above were checked against that snapshot. Evidence for declarations is the pinned wiki problem record and its declaration records; full Lean sources were not downloaded or compiled. Pending submissions and desk availability were not checked.
