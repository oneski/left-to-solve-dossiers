# Lascoux-positive expansions of initial products

**Left to Solve ID** `arxiv-2410.08038` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2410.08038) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/47ad6b7bc7099be8bf29b1b8051e36333d800f66/statements/arxiv-2410.08038.lean#L32-L37)

## Summary

The statement fixes a composition `n`, a family `L : Composition n → Poly n` that is Lascoux, an index `i` with `1 ≤ i ≤ n`, and a composition `α`. It asserts that the product of the initial polynomial `initialProduct i` with `L α` expands in the Lascoux basis with integer coefficients supported on a finite set of compositions, with the exponent of `-1` determined by the weights and `i`. [#1069992]

## Reduction tree

The root [`OMA.S_arxiv_2410_08038.main`](https://github.com/lefttosolve2/open-math-agents/blob/47ad6b7bc7099be8bf29b1b8051e36333d800f66/statements/arxiv-2410.08038.lean#L32-L37) is proved directly by the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/47ad6b7bc7099be8bf29b1b8051e36333d800f66/proofs/arxiv-2410.08038.lean#L737-L741); there are no reduction files or intermediate leaves. [#1069992] [#299741]

## Open hypotheses

None. The exact root proposition is proved. [#1069992] [#299741]

```lean
∀ (n : ℕ) (L : Composition n → Poly n), IsLascoux L →
  ∀ (α : Composition n) (i : ℕ), 1 ≤ i → i ≤ n →
    ∃ (support : Finset (Composition n)) (c : Composition n → ℕ),
      initialProduct i * L α =
        ∑ β ∈ support, MvPolynomial.C ((-1 : ℤ) ^ (weight β + weight α + i) * c β) * L β
```

## Useful lemmas

The proof introduces the data, applies `Arxiv241008038.Pos.witnesses` to produce the support and coefficient function, rewrites the product with `map_mul` and [`initial_in_field`](https://github.com/lefttosolve2/open-math-agents/blob/47ad6b7bc7099be8bf29b1b8051e36333d800f66/proofs/arxiv-2410.08038.lean#L726), and closes with `Arxiv241008038.positive` applied to the starting representation `Rep.start`. The supporting development contains eighty-seven lemmas, including the renaming lemmas [`ren_emb`](https://github.com/lefttosolve2/open-math-agents/blob/47ad6b7bc7099be8bf29b1b8051e36333d800f66/proofs/arxiv-2410.08038.lean#L22), [`ren_x`](https://github.com/lefttosolve2/open-math-agents/blob/47ad6b7bc7099be8bf29b1b8051e36333d800f66/proofs/arxiv-2410.08038.lean#L25), [`ren_comp`](https://github.com/lefttosolve2/open-math-agents/blob/47ad6b7bc7099be8bf29b1b8051e36333d800f66/proofs/arxiv-2410.08038.lean#L27) and [`ren_coef`](https://github.com/lefttosolve2/open-math-agents/blob/47ad6b7bc7099be8bf29b1b8051e36333d800f66/proofs/arxiv-2410.08038.lean#L41), the divided-difference operators [`D_add`](https://github.com/lefttosolve2/open-math-agents/blob/47ad6b7bc7099be8bf29b1b8051e36333d800f66/proofs/arxiv-2410.08038.lean#L56), [`D_sub`](https://github.com/lefttosolve2/open-math-agents/blob/47ad6b7bc7099be8bf29b1b8051e36333d800f66/proofs/arxiv-2410.08038.lean#L59), [`D_symm`](https://github.com/lefttosolve2/open-math-agents/blob/47ad6b7bc7099be8bf29b1b8051e36333d800f66/proofs/arxiv-2410.08038.lean#L62), [`D_fixed`](https://github.com/lefttosolve2/open-math-agents/blob/47ad6b7bc7099be8bf29b1b8051e36333d800f66/proofs/arxiv-2410.08038.lean#L64), [`D_idem`](https://github.com/lefttosolve2/open-math-agents/blob/47ad6b7bc7099be8bf29b1b8051e36333d800f66/proofs/arxiv-2410.08038.lean#L67) and [`D_factor`](https://github.com/lefttosolve2/open-math-agents/blob/47ad6b7bc7099be8bf29b1b8051e36333d800f66/proofs/arxiv-2410.08038.lean#L69), and the coefficient comparisons [`coef_rev`](https://github.com/lefttosolve2/open-math-agents/blob/47ad6b7bc7099be8bf29b1b8051e36333d800f66/proofs/arxiv-2410.08038.lean#L43) and [`coef_three`](https://github.com/lefttosolve2/open-math-agents/blob/47ad6b7bc7099be8bf29b1b8051e36333d800f66/proofs/arxiv-2410.08038.lean#L49). [#1069992] [#299741]

## Attempts and obstacles

The file proves positivity of the expansion for the initial-product action but does not compute the coefficients explicitly or discuss the Athanasiadis conjecture beyond this action. A concrete next step is to extract the support description from `Pos.witnesses` into an effective recurrence for the coefficients, then verify the recurrence on the finite compositions appearing in the paper's smallest examples. [#299741]

**Verification (2026-12-16).** Wiki index `47ad6b7bc7099be8bf29b1b8051e36333d800f66`. Pinned Git blobs: `statements/arxiv-2410.08038.lean` sha1 `baef79109bcc974edbdc63cddab16c7de4c3895e` (sha256 `c6a06e8d011deadd6f9b88dbc22087590f519bad56ed932b7d6382777f37307f`) and `proofs/arxiv-2410.08038.lean` sha1 `e6d76f542f40e396423d00ab1ca4f634b5ae903e` (sha256 `2f276915e06bb562567ccdcf7fe3fec086c9650e0478855abca767f5e2235c0b`); both byte-identical at upstream `main` `790688ae5a8c4383e803ef3e5792b8c3ea523224`. Statement read in full and the accepted proof checked across its declarations, comments and main body; brief, frontier and declaration records checked live. No independent Lean build or desk check was run. [#1069992] [#299741]
