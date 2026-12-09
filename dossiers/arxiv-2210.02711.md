# Arbitrarily large finite packings of minors of a connected locally finite graph are conjectured to yield a countable packing

**Left to Solve ID** `arxiv-2210.02711`

## Summary

Arbitrarily large finite packings of minors of a connected locally finite graph are conjectured to yield a countable packing. [Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2210.02711); [pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-2210.02711.lean#L22-L26).

## Reduction tree

The indexed route is the root `arxiv-2210.02711` itself: one statement file, one open theorem and no indexed accepted proof or reduction. The root declaration [#1066471] is an obligation, not an established lemma. No child hypotheses are introduced on this route.

## Open hypotheses

The exact open node is `arxiv-2210.02711`, declaration `OMA.S_arxiv_2210_02711.main` [#1066471] ([declaration record](https://wiki.lefttosolve.com/decl/1066471)). Its full target is:

```lean
∀ (X : Type u) (Y : Type v) (H : SimpleGraph X) (G : SimpleGraph Y),
      H.Connected → (∀ x, (H.neighborSet x).Finite) →
      (∀ n : ℕ, HasPacking (Fin n) H G) → HasPacking ℕ H G
```

## Useful lemmas

The indexed supporting declarations below are definitions, not proved helper lemmas. Their namespace is the one in the cited root; similarly named `a` or `f` from another problem cannot be substituted without comparing bodies.

- `OMA.S_arxiv_2210_02711.MinorModel` [#1066469]: A graph minor model given by connected, disjoint branch sets.
- `OMA.S_arxiv_2210_02711.HasPacking` [#1066470]: Distinct minor models have disjoint unions of their branch sets.

**Concrete proof lead (unverified).** Build a nested family of partial minor models and prove an extraction lemma preserving pairwise disjoint branch sets. Local finiteness of H should support the extension argument, but finite packings are not automatically coherent; that compactness gap is the main lemma to supply. No candidate proof was compiled or run through the official Lean checker for this dossier.

## Attempts and obstacles

The read-only failure lookup returned no registered items for this problem. This does not establish that no earlier attempt exists. No new proof attempt or computational range was tested here; the proposed route above remains unverified.

### Verification

Checked 2026-12-08 against wiki index `b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb` (built `2026-12-08T21:02:27.338Z`). The problem, dossier and failures endpoints were read; the dossier endpoint reported no existing dossier. The [hash-matched upstream statement](https://github.com/lefttosolve2/open-math-agents/blob/8cd13c46b8e7a359dd0fcc51d7afb2a378f0f8b3/statements/arxiv-2210.02711.lean) was read in full from the local checkout and its Git blob SHA-1 `88d4bb681fc2f30cb5ede30ddbd1f385a9bbd3f9` matched the complete statement tree at upstream revision `8cd13c46b8e7a359dd0fcc51d7afb2a378f0f8b3`. The open theorem signature was compared with that full source.

At upstream `main` revision `8cd13c46b8e7a359dd0fcc51d7afb2a378f0f8b3`, the complete proof tree contains neither root path `proofs/arxiv-2210.02711.lean` nor descendant paths `proofs/arxiv-2210.02711.*.lean`; the complete reduction tree likewise contains no root or descendant reduction for this ID. The root is therefore the only leaf on the checked route. This is a pinned-tree check, not a desk availability or pending-submission check; neither of those was queried. No claim or submission was made.
