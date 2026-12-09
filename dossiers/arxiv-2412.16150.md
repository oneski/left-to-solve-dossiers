# Mutanguha Conjecture 5.5: QI mapping tori have equal attracting-lamination chain lengths

**Left to Solve ID** `arxiv-2412.16150`

For ranks `r, s ≥ 2`, outer automorphisms `φ ∈ Out(Fᵣ)`, `ψ ∈ Out(Fₛ)` with quasi-isometric mapping tori (as metric graphs), the maximal chain lengths of attracting laminations under `φ` and `ψ` agree, with laminations defined via Bestvina–Feighn–Handel's weak topology on unoriented lines. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/8558497d2b38e06aa2bb677315152456cd50dd7a/statements/arxiv-2412.16150.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2412.16150)

## Reduction and accepted work

The checked wiki record contains the root statement and no reduction or accepted proof file. The open goal is the root declaration itself.

## Remaining Lean goal

- `arxiv-2412.16150` · [Lean declaration 1071700](https://wiki.lefttosolve.com/api/decl/1071700) (`OMA.S_arxiv_2412_16150.main`).

```lean
∀ (r s : ℕ), 2 ≤ r → 2 ≤ s → ∀ (φ : MulAut (Fiber r)) (ψ : MulAut (Fiber s)), MappingToriQuasiIsometric φ ψ → ∀ k : ℕ, HasLaminationChain φ k ↔ HasLaminationChain ψ k
```

## Proof lead

This is an open conjecture from Mutanguha's paper; no proof exists. Conditional partial progress: Feighn–Handel show the lamination poset is finite for every rotationless `φ`, so maximal chain length is well-defined; QI-invariance would follow from a boundary identification (Bestvina–Feighn, Dowdall–Kapovich–Taylor). Formal plan: `HasLaminationChain φ k` is existence of a strictly monotone `k`-chain of attracting laminations; `main` asserts the set `{k | HasLaminationChain φ k}` and the corresponding set for `ψ` have equal suprema. In Lean, the key missing API is Mathlib's `FreeGroup` and `MulAut` combined with the custom `cylinder` basis; the first lemma to prove is the Mathlib-free structural one: the chain property is preserved under postcomposition with the lineImage of a QI. Trap: the shown theorem in the statement text is cut off (`…`) but the full statement from `theorem main : ∀ (r s : ℕ), 2 ≤ r → 2 ≤ s → …` is the equality of chain-length sets. This is an unverified research lead.

## Verification

Checked 2026-12-08 against wiki index `8558497d2b38e06aa2bb677315152456cd50dd7a`. The wiki reported no existing dossier. Upstream revision `d99be8a3b5ab3290c57997f6f5548c7e7b83211e` has no file at `proofs/arxiv-2412.16150.lean`. The checks cover the indexed declarations and exact proof paths. The proposed lead was not Lean-checked. Pending submissions and desk availability were not checked. [Wiki record](https://wiki.lefttosolve.com/api/problem/arxiv-2412.16150)
