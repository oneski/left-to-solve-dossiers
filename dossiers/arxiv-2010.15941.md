# Finiteness of relatively integral postcritically finite parameters

**Left to Solve ID** `arxiv-2010.15941`

This problem asks for finiteness of relatively integral postcritically finite parameters. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2010.15941.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2010.15941)

## Reduction and accepted work

The wiki record contains only `statements/arxiv-2010.15941.lean`, with one public open root theorem and no accepted reduction or proof files. Thus the useful route is direct: prove the root `arxiv-2010.15941`. There are no discharged intermediate hypotheses on this indexed route.

## Remaining Lean goal

Open leaf: `arxiv-2010.15941` — [`OMA.S_arxiv_2010_15941.main`](https://wiki.lefttosolve.com/api/decl/1027678). The assumptions and conclusion are those of this root declaration:

```lean
∀ (K : Type) [Field K] [NumberField K], ∀ S : Finset (HeightOneSpectrum (RingOfIntegers K)), ∀ d : ℕ, 2 ≤ d → ∀ α : AlgebraicClosure K, ¬ isPCF d α → {c : AlgebraicClosure K | isPCF d c ∧ integralRelativeTo S α c}.Finite
```

## Proof lead

Seek a finiteness theorem for postcritically finite parameters in z^d+c that are S-integral relative to a non-PCF α. The bridge must align the arithmetic definition of integralRelativeTo with local proximity estimates and use α's non-PCF hypothesis; a general finiteness theorem for bounded-degree parameters would not cover this unbounded-degree set. This is an unverified research lead. No reuse proof is proposed, and no Lean check or new computation was performed.

## Verification

Checked 2026-12-07 against wiki index `11f4e7370d10c88084285a0edf6fa6345e013807`. The wiki dossier endpoint reported no existing dossier, and the problem record marked this root open. The complete upstream proof tree at revision `480c335ac5c68105c151e2b5664104e475baa8d5` has no `proofs/arxiv-2010.15941.lean` (root and leaf are the same path). Full source was not downloaded; the pinned wiki declaration and problem record supplied the statement evidence. Definitions must be checked in the linked source before proof work. Pending submissions and desk availability were not checked.
