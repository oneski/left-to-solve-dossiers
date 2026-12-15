# A logarithm bound and a product-expansion estimate

**Left to Solve ID** `arxiv-2101.12274` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2101.12274) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7125233f69b1efe5a8216d40eee4dec199a40913/statements/arxiv-2101.12274.lean#L35-L42)

## Summary

The paper's two lemmas bound the imaginary part of a difference of logarithms by an exponential of the real bound on the difference of exponentials, and bound the product of one plus small complex numbers by the exponential of the sum with a quadratic error term. The statement formalizes both. [#1065396]

## Reduction tree

The root [`OMA.S_arxiv_2101_12274.main`](https://github.com/lefttosolve2/open-math-agents/blob/7125233f69b1efe5a8216d40eee4dec199a40913/statements/arxiv-2101.12274.lean#L35-L42) is proved directly by the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/7125233f69b1efe5a8216d40eee4dec199a40913/proofs/arxiv-2101.12274.lean#L165-L166); there are no reduction files or intermediate leaves. [#1065396] [#289338]

## Open hypotheses

None. The exact root proposition is proved. [#1065396] [#289338]

```lean
(∀ C ε : ℝ, 0 < C → 0 < ε → ε < Real.pi → ∀ z ∈ region C ε, ∀ w ∈ region C ε,
    |(z - w).im| ≤
      Real.pi * Real.exp C / Real.sin (ε / 2) * ‖Complex.exp w - Complex.exp z‖) ∧
  (∀ (n : ℕ) (l : Fin n → ℂ),
    ‖∏ i, (1 + l i) - Complex.exp (∑ i, l i)‖ ≤
      1 / 2 * (∑ i, ‖l i‖ ^ 2) * Real.exp (∑ i, ‖l i‖))
```

## Useful lemmas

For the first lemma, the proof writes the difference of the exponentials as the exponential of one factor times the difference of one and the exponential of the difference, and uses the chord and arc inequalities for the complex exponential on a horizontal strip to compare the imaginary part with the modulus of the exponential difference. For the second, it uses the real inequality that the exponential of a nonnegative number minus one minus the number is at most the square over two times the exponential, applies it pointwise to the complex summands after controlling their real parts, and telescopes the product by replacing each factor with its exponential bound. [#289338]

## Attempts and obstacles

The proofs are elementary estimates with explicit constants. A concrete next step is to optimize the constants in the strip estimate, which would improve the small-data well-posedness interval for the derivative nonlinear Schrodinger equation in the paper. [#289338]

**Verification (2026-12-14).** Wiki index `7125233f69b1efe5a8216d40eee4dec199a40913`. Pinned Git blobs: `statements/arxiv-2101.12274.lean` sha1 `c6888edadd30f5f5195f5be7615f6c75822189bf` (sha256 `b9f94babc1ae68f207387b1ec1495a73cb04b679907324a2d265fbf5dcf79552`) and `proofs/arxiv-2101.12274.lean` sha1 `149cc7a25c15df46ffcf5770f1b9eafaa08dcde1` (sha256 `4827474c826740a7109c507109a7745bfa3c44a7d4a53565c8be8d8815b51989`); both byte-identical at upstream `main` `d1096cd55a43611897c49f623cdc6e63cf95f286`. Statement and accepted proof read in full; brief, frontier and declaration records checked live. No independent Lean build or desk check was run and no wiki write was made. [#1065396] [#289338]
