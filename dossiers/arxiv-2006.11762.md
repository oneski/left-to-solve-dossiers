# The negative root of the Hermite spectral quadratic satisfies the source's identity

**Left to Solve ID** `arxiv-2006.11762` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2006.11762) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/5e20da29b1371604f55bb92c0075a6d45949d0bf/statements/arxiv-2006.11762.lean#L56-L69)

## Summary

The statement formalises the explicit formulas for the negative root of the quadratic appearing in a Hermite spectral projection paper, together with the identities used in the source's lemmas. It proves that the root is the explicit ratio, that it is a root of the auxiliary polynomial when the inner product is nonzero, that it lies strictly between minus one and one, that the two complement identities hold, and that the quadratic evaluated at the root satisfies the stated identity, both in cleared form and literally when the denominator is nonzero. [#1064722]

## Reduction tree

The root [`OMA.S_arxiv_2006_11762.main`](https://github.com/lefttosolve2/open-math-agents/blob/5e20da29b1371604f55bb92c0075a6d45949d0bf/statements/arxiv-2006.11762.lean#L56-L69) is proved directly by the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/5e20da29b1371604f55bb92c0075a6d45949d0bf/proofs/arxiv-2006.11762.lean#L5-L55); there are no reduction files or intermediate leaves. [#1064722] [#2471290]

## Open hypotheses

None. The exact root proposition is proved. [#1064722] [#2471290]

```lean
∀ (d : ℕ) (x y : EuclideanSpace ℝ (Fin d)), x ≠ y → x ≠ -y →
  (inner ℝ x y ≠ 0 →
    tauMinus x y = (‖x‖ ^ 2 + ‖y‖ ^ 2 - ‖x + y‖ * ‖x - y‖) / (2 * inner ℝ x y) ∧
    calR x y (tauMinus x y) = 0) ∧
  (-1 < tauMinus x y ∧ tauMinus x y < 1) ∧
  1 - tauMinus x y = 2 * ‖x - y‖ / (‖x + y‖ + ‖x - y‖) ∧
  1 + tauMinus x y = 2 * ‖x + y‖ / (‖x + y‖ + ‖x - y‖) ∧
  calQ x y (tauMinus x y) * (‖x - y‖ * ‖x + y‖ + ‖x‖ ^ 2 + ‖y‖ ^ 2 - 2 * inner ℝ x y ^ 2) =
    -(2 * ‖x - y‖ * ‖x + y‖) * calD x y ∧
  (‖x - y‖ * ‖x + y‖ + ‖x‖ ^ 2 + ‖y‖ ^ 2 - 2 * inner ℝ x y ^ 2 ≠ 0 →
    calQ x y (tauMinus x y) = -(2 * ‖x - y‖ * ‖x + y‖) /
      (‖x - y‖ * ‖x + y‖ + ‖x‖ ^ 2 + ‖y‖ ^ 2 - 2 * inner ℝ x y ^ 2) * calD x y)
```

## Useful lemmas

The proof introduces the lengths of the sum and difference of the two vectors and expresses the squared norms and the inner product in terms of these two lengths, using the expansion of the squared norms. It then simplifies the explicit ratio to the difference of the two lengths over their sum, and verifies the bounds and the complement identities by elementary algebra and positivity of the lengths, which follows from the hypotheses that the vectors are distinct and not opposite. The polynomial identity is checked by expanding the quadratic and the auxiliary quantity and clearing denominators. [#2471290]

## Attempts and obstacles

The proof is a coordinate-free algebraic computation and does not discuss the geometric meaning of the root or the spectral projection. A concrete next step is to interpret the root as the cosine of an angle in the two-dimensional span of the vectors and to derive the identities from trigonometry. A second lead is to analyse the degenerate locus where the denominator vanishes, which the statement handles by using the cleared form, and to determine the limiting value of the root there. [#2471290]

**Verification (2026-12-14).** Wiki index `5e20da29b1371604f55bb92c0075a6d45949d0bf`. Pinned Git blobs: `statements/arxiv-2006.11762.lean` sha1 `60622ce7eadcfa6bd84c97fa77620604de7cbdad` (sha256 `78db5225f273307039f9b3c0c87390fa3838e0664700ca592e70f6d436b3126b`) and `proofs/arxiv-2006.11762.lean` sha1 `84aa752e3452bc8d5d2ea4af7d7ae633d8aa5d94` (sha256 `f856f6d42f9e5723144d5c508fe8fa64385d4e4ea347df416822a017423bfd09`); both byte-identical at upstream `main` `ec4f91a7d4537efa1e24147363ee81d6fa05a34e`. Statement and accepted proof read in full; brief, frontier and declaration records checked live. No independent Lean build or desk check was run and no wiki write was made. [#1064722] [#2471290]
