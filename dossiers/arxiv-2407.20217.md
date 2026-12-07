# Reliability maximizers with five excess edges

**Left to Solve ID** `arxiv-2407.20217`

Show each connected reliability-maximizing multigraph with n+5 edges is a balanced weak subdivision of the Petersen graph. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/480c335ac5c68105c151e2b5664104e475baa8d5/statements/arxiv-2407.20217.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2407.20217)

## Reduction and accepted work

The wiki record contains a single statement file and one public open theorem. There is no indexed reduction route or accepted proof in this record: the root itself is the remaining leaf. This is a statement-only route, not a completed reduction.

## Remaining Lean goal

- `arxiv-2407.20217` — [exact declaration record](https://wiki.lefttosolve.com/api/decl/1032105) · [full Lean source and definitions](https://github.com/lefttosolve2/open-math-agents/blob/480c335ac5c68105c151e2b5664104e475baa8d5/statements/arxiv-2407.20217.lean).

Show each connected reliability-maximizing multigraph with n+5 edges is a balanced weak subdivision of the Petersen graph. The declaration uses `OMA.S_arxiv_2407_20217.MultiGraph`, `OMA.S_arxiv_2407_20217.Endpoints`, `OMA.S_arxiv_2407_20217.ConnectedWith`, `OMA.S_arxiv_2407_20217.reliability`, `OMA.S_arxiv_2407_20217.PetersenVertex`, `OMA.S_arxiv_2407_20217.PetersenEdge`, `OMA.S_arxiv_2407_20217.petersenEdge`, `OMA.S_arxiv_2407_20217.ConnectedByZeroEdges`, `OMA.S_arxiv_2407_20217.RawVertex`, `OMA.S_arxiv_2407_20217.NewEdge`, `OMA.S_arxiv_2407_20217.chainVertex`, `OMA.S_arxiv_2407_20217.BalancedWeakSubdivision`.

```lean
∀ n : ℕ, 1 ≤ n → ∀ p : ℝ, 0 < p → p < 1 →
      ∀ G : MultiGraph n (n + 5), ConnectedWith G Finset.univ →
        (∀ H : MultiGraph n (n + 5), ConnectedWith H Finset.univ →
          reliability H p ≤ reliability G p) →
        BalancedWeakSubdivision G
```

## Proof lead

Develop deletion-contraction for the finite powerset reliability polynomial and prove local edge-transfer inequalities for 0<p<1. Those inequalities must force the Petersen core and balanced chain lengths, including zero-length contractions and the exact quotient identifications in BalancedWeakSubdivision. This is an unverified mathematical lead. No computation or Lean proof was run for this dossier; no reuse proof is asserted or checked with `oma.sh check`.

## Verification

Checked 2026-12-07 against wiki index `11f4e7370d10c88084285a0edf6fa6345e013807`. The problem and dossier endpoints reported an open statement-only root and no existing dossier. The exact open theorem was selected with `direct_row(row, problem)`. Upstream `main` revision `480c335ac5c68105c151e2b5664104e475baa8d5` was checked through the complete pinned proof tree: `proofs/arxiv-2407.20217.lean` is absent (root and leaf are the same path). The full local statement was matched by Git blob SHA `88680195b99eee3aaf94acef1d5a960952698a37` to that revision's statement tree; the declaration record supplies the wiki-index evidence. Pending submissions and desk availability were not checked. No claims or submissions were made.
