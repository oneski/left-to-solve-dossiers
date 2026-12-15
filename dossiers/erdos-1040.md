# Erdős Problem 1040: transfinite diameter at least one forces zero area

**Left to Solve ID** `erdos-1040` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/erdos-1040) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/266f75fb343d2d5db9da39ccda4ab8276c36fa17/statements/erdos-1040.lean#L56-L57)

## Summary

For a closed infinite set F of complex numbers with transfinite diameter at least one, the statement proves that the infimum mu(F) of the area of polynomial lemniscates with roots in F is zero. [#1075295]

## Reduction tree

The root [`OMA.S_erdos_1040.main`](https://github.com/lefttosolve2/open-math-agents/blob/266f75fb343d2d5db9da39ccda4ab8276c36fa17/statements/erdos-1040.lean#L56-L57) is proved directly by the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/266f75fb343d2d5db9da39ccda4ab8276c36fa17/proofs/erdos-1040.lean#L11454-L11457); there are no reduction files or intermediate leaves. The frontier is settled with no open leaves. [#1075295] [#313488]

## Open hypotheses

None. The exact root proposition is proved by [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/266f75fb343d2d5db9da39ccda4ab8276c36fa17/proofs/erdos-1040.lean#L11454-L11457). [#1075295] [#313488]

## Useful lemmas

The proof builds the potential theory of `rootProduct`, `distanceProduct`, finite and transfinite diameters, and lemniscate areas. It proves dominated convergence for log potentials `exists_sequence_ae_tendsto_integral`, constructs small nonpositive perturbed probability measures `perturbMeasure`, and proves `smallNonpositivePotentials_of_candidatePotentialCore` to dominate the equilibrium log potential and conclude `mu_zero`. [#313488] [#1075295]

## Attempts and obstacles

The problem's main universal implication is proved with no open leaves. A natural next step is to analyze the second question posed in the source on compact sets and to make the convergence rate of `mu` explicit in terms of the diameter excess. [#313488] [#1075295]

**Verification (2026-12-15).** Wiki index `266f75fb343d2d5db9da39ccda4ab8276c36fa17`. Pinned Git blobs: `proofs/erdos-1040.lean` sha1 `942ecfc972ea70cb577fd477f39d1d8e1ccef12f` (sha256 `8cc419e650d15339fa499047407319b7ab8adb2e8218dfcdea55710e45e6beb6`); `statements/erdos-1040.lean` sha1 `31c13d1559e91c75e50b2ba5c6d355e28f8d483f` (sha256 `d3c4a7072a47d683a066bb47bdd11dcfcb559670ea41093725411b88d0401534`); byte-identical at upstream `main` `c52913e9ca86b2b5676162851feb4bc34c55d936`. The statement file was read and the proof declarations, docstrings and closing theorem were reviewed, with the hypothesis statuses and cited lemmas checked against the live brief and frontier. No independent Lean build or desk check was run and no wiki write was made. [#1075295] [#313488]
