# Equality cases of the symmetric Wehrl inequality

**Left to Solve ID** `arxiv-2412.10940` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2412.10940) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/266f75fb343d2d5db9da39ccda4ab8276c36fa17/statements/arxiv-2412.10940.lean#L33-L43)

## Summary

For a left-invariant probability measure on SU(n), a symmetric tensor density supported on symmetric tensors, and a strictly convex Φ on [0,1], the statement characterizes equality in the Wehrl inequality via the finite comparison and coherent spectral limit hypotheses. [#1070249]

## Reduction tree

The root [`OMA.S_arxiv_2412_10940.main`](https://github.com/lefttosolve2/open-math-agents/blob/266f75fb343d2d5db9da39ccda4ab8276c36fa17/statements/arxiv-2412.10940.lean#L33-L43) is proved directly by the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/266f75fb343d2d5db9da39ccda4ab8276c36fa17/proofs/arxiv-2412.10940.lean#L3667-L3670); there are no reduction files or intermediate leaves. The frontier is settled with no open leaves. [#1070249] [#300162] [#300161]

## Open hypotheses

None. The exact root proposition is proved by [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/266f75fb343d2d5db9da39ccda4ab8276c36fa17/proofs/arxiv-2412.10940.lean#L3667-L3670). [#1070249] [#300162]

## Useful lemmas

The proof defines the Husimi function, coherent projectors, tensor power vectors and pairing. It establishes the finite-dimensional Jensen bound [`convex_integral_le_eigenvalue_sum`](https://github.com/lefttosolve2/open-math-agents/blob/266f75fb343d2d5db9da39ccda4ab8276c36fa17/proofs/arxiv-2412.10940.lean#L1468-L1525), the amplified Gram reduction, and the strict convexity splitting lemma [`strict_of_convex_order`](https://github.com/lefttosolve2/open-math-agents/blob/266f75fb343d2d5db9da39ccda4ab8276c36fa17/proofs/arxiv-2412.10940.lean#L425-L456), then passes to the spectral limit in [`equality_of_spectral_estimates`](https://github.com/lefttosolve2/open-math-agents/blob/266f75fb343d2d5db9da39ccda4ab8276c36fa17/proofs/arxiv-2412.10940.lean#L3653-L3663). [#300162] [#1070249]

## Attempts and obstacles

The equality classification is proved with no open leaves. A natural next step is to make the finite comparison and coherent spectral limit quantitative for explicit bounds and to analyze stability of inequality near coherent states. [#300162] [#1070249]

**Verification (2026-12-15).** Wiki index `266f75fb343d2d5db9da39ccda4ab8276c36fa17`. Pinned Git blobs: `proofs/arxiv-2412.10940.lean` sha1 `abde8bb19db497e93316a2895a24b93b3b07a3c7` (sha256 `3c1ef769ce1d89397e76881f1326c9ddd7c023a32d701dee087228855f1cd4c3`); `statements/arxiv-2412.10940.lean` sha1 `6fde19af8489fcee3f395c4f5be4df3566f01b9a` (sha256 `411d5ac5431edd4d0c0f1b0b4e09ea3ac9479ea17b7af8ba88c1f69cbf5e400b`); byte-identical at upstream `main` `c52913e9ca86b2b5676162851feb4bc34c55d936`. The statement file was read and the proof declarations, docstrings and closing theorem were reviewed, with the hypothesis statuses and cited lemmas checked against the live brief and frontier. No independent Lean build or desk check was run and no wiki write was made. [#1070249] [#300162]
