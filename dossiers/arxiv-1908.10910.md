# Spray identities for the Landsberg unicorn class

**Left to Solve ID** `arxiv-1908.10910` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1908.10910) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/5e5dfbc385da500cdaf02ac8afbc7c62adc938a6/statements/arxiv-1908.10910.lean#L23-L27)

## Summary

For parameters p nonzero and 1+q nonzero and slope s in (-1,1), the file defines the spray function Q = p sqrt(1-s^2) + q s and proves two closed forms. The spray angle Theta equals p divided by 2(1+q) sqrt(1-s^2), and the derivative quotient of Q equals -s + q sqrt(1-s^2)/p. [#1063745]

## Reduction tree

The root [`OMA.S_arxiv_1908_10910.main`](https://github.com/lefttosolve2/open-math-agents/blob/5e5dfbc385da500cdaf02ac8afbc7c62adc938a6/statements/arxiv-1908.10910.lean#L23-L27) is proved directly by the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/5e5dfbc385da500cdaf02ac8afbc7c62adc938a6/proofs/arxiv-1908.10910.lean#L5-L36); there are no reduction files or intermediate leaves. [#1063745] [#286265]

## Open hypotheses

None. The exact root proposition is proved. [#1063745] [#286265]

```lean
∀ (p q s : ℝ), p ≠ 0 → 1 + q ≠ 0 → -1 < s → s < 1 →
  sprayTheta p q s = p / (2 * (1 + q) * Real.sqrt (1 - s ^ 2)) ∧
    deriv (sprayQ p q) s / (sprayQ p q s - s * deriv (sprayQ p q) s) =
      -s + q * Real.sqrt (1 - s ^ 2) / p
```

## Useful lemmas

The proof computes the derivative of Q with the chain rule for the square root, using that 1-s^2 is positive on the interval. It then simplifies the two combinations Q - sQ' and 1 + sQ + (1-s^2)Q' using the identity r^2 = 1-s^2 for r = sqrt(1-s^2), and finishes the two displayed formulas by field simplification. [#286265]

## Attempts and obstacles

A concrete next step is to verify the remaining spray coefficients and the Landsberg curvature identities of Theorem 4.11, and to check the geometric meaning of the nonzero-denominator conditions. The file proves the two scalar identities but not the full unicorn theorem. [#286265]

**Verification (2026-12-14).** Wiki index `5e5dfbc385da500cdaf02ac8afbc7c62adc938a6`. Pinned Git blobs: `statements/arxiv-1908.10910.lean` sha1 `71d3f9205fc46601789b955e9119456960fc23b3` (sha256 `65de2be06ce31e4254ad8852f3563e863a2c1cf5ad0a03a2d2fc3684c8394a28`) and `proofs/arxiv-1908.10910.lean` sha1 `86a36f520726979d1838f7a61283fe52eae86193` (sha256 `182c420443fb422323a76fd74f6cf1a061a785e56dfa45bef8f4d62a32db0217`); both byte-identical at upstream `main` `34e9686d4fde5327d777bdb783a971903fb944d5`. Statement and accepted proof read in full; brief, frontier and declaration records checked live. No independent Lean build or desk check was run and no wiki write was made. [#1063745] [#286265]
