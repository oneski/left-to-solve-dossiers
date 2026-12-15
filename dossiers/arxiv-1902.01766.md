# The projected two-level Arnoldi matrix is upper Hessenberg

**Left to Solve ID** `arxiv-1902.01766` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1902.01766) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/88b34d8a2fbade5183c1a1119a6c27006a3119f2/statements/arxiv-1902.01766.lean#L19-L31)

## Summary

Mashetti Ravibabu, *Stability analysis of improved Two-level orthogonal Arnoldi procedure*, Lemma 3 and equation (2.8). The two blocks of the Arnoldi basis are factored through the same matrix with orthonormal columns. The Arnoldi relation identifies the projected companion matrix with the leading square block of the rectangular Hessenberg matrix. The projected two-level Arnoldi matrix is upper Hessenberg Mashetti Ravibabu, *Stability analysis of improved Two-level orthogonal Arnoldi procedure*, Lemma 3 and equation (2.8). The two blocks of the Arnoldi basis are factored through the same matrix with orthonormal columns. The Arnoldi relation identifies the projected companion matrix with the leading square block of the rectangular Hessenberg matrix. The accepted proof [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/88b34d8a2fbade5183c1a1119a6c27006a3119f2/proofs/arxiv-1902.01766.lean#L75) establishes the root proposition. [#1063135]

## Reduction tree

The root [`OMA.S_arxiv_1902_01766.main`](https://github.com/lefttosolve2/open-math-agents/blob/88b34d8a2fbade5183c1a1119a6c27006a3119f2/statements/arxiv-1902.01766.lean#L19-L31) is proved directly by the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/88b34d8a2fbade5183c1a1119a6c27006a3119f2/proofs/arxiv-1902.01766.lean#L75-L78); there are no reduction files or intermediate leaves. [#1063135] [#285190]

## Open hypotheses

None. The exact root proposition is proved. [#1063135] [#285190]

```lean
∀ (n k s : ℕ)
  (A B : Matrix (Fin n) (Fin n) ℂ) (Q : Matrix (Fin n) (Fin s) ℂ)
  (U₁ U₂ : Matrix (Fin s) (Fin k) ℂ)
  (W : Matrix (Fin n ⊕ Fin n) (Fin (k + 1)) ℂ)
  (H : Matrix (Fin (k + 1)) (Fin k) ℂ)
  (hQ : Qᴴ * Q = 1) (hW : Wᴴ * W = 1)
  (hnest : fromRows (Q * U₁) (Q * U₂) = W.submatrix id Fin.castSucc)
  (hArnoldi : fromBlocks A B 1 0 * fromRows (Q * U₁) (Q * U₂) = W * H)
  (hH : ∀ i j, j.val + 1 < i.val → H i j = 0),
  ∀ i j : Fin k, j.val + 1 < i.val →
    (U₁ᴴ * Qᴴ * (A * (Q * U₁) + B * (Q * U₂)) + U₂ᴴ * U₁) i j = 0
```

## Useful lemmas

improved Two-level orthogonal Arnoldi procedure. Registered by @unbowedgod in statement PR #143008. Lean proof by @follperson with OpenAI Codex (gpt-6.2-astra). The registered Arnoldi criterion follows from the full projected identity. The accepted file's main steps use `rw`. Its top-level auxiliary results are [`projected_matrix_eq`](https://github.com/lefttosolve2/open-math-agents/blob/88b34d8a2fbade5183c1a1119a6c27006a3119f2/proofs/arxiv-1902.01766.lean#L19). The proof is checked against the exact root signature, so no reduction leaf is left open. [#285190]

## Attempts and obstacles

A natural next step is to test which hypotheses in the root signature are actually used by the argument, and whether the conclusion survives after weakening them. A second step is to extract the explicit construction or bound implicit in the proof and compare it with the neighbouring cases in the source entry. [#285190]

**Verification (2026-12-15).** Wiki index `88b34d8a2fbade5183c1a1119a6c27006a3119f2`. Pinned Git blobs: `statements/arxiv-1902.01766.lean` sha1 `ce17267dfd50be4856d3b941edb518becd3b66bd` (sha256 `c2f51a717dc83cf2253d297540a34ad19adb345e28e2e818b703e999567ead56`) and `proofs/arxiv-1902.01766.lean` sha1 `b558b22b4ee99dedf9b9a6c85d9e6434a36e0f14` (sha256 `1fcc19c300a234d0df928c7c951aa7525465a62842d185071fc526bf7c91939d`); both byte-identical at upstream `main` `30773b93d728e710f61444eab157900a0a71f290`. Statement and accepted proof read in full; brief, frontier and declaration records checked live. No independent Lean build or desk check was run. [#1063135] [#285190]
