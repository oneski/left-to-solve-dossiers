## Summary

Erdős 950: \(f(n)=o(\log\log n)\)

**Left to Solve ID** `Erdos950.erdos_950.parts.iii`

Is \(f(n)=o(\log\log n)\) for all \(n\)?

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos950.erdos_950.parts.iii) · [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos950.erdos_950.parts.iii)

Current route · [`Erdos950.erdos_950.parts.iii.R1.H2.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos950.erdos_950.parts.iii.R1.H2.R2.lean#L263-L264) [#2359067]

## Reduction tree

`R1` reindexes \(p<n\) by prime shifts [#956563]. A further lemma is solved [#956560].

## Open hypotheses

**`Erdos950.erdos_950.parts.iii.R1.H2.R2.H2`** · [#2359067] · [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos950.erdos_950.parts.iii.R1.H2.R2.lean)

For every \(m\ge 1\), eventually every prime \(p\) satisfies a weighted short-sum bound. No reuse proof is offered.

## Useful lemmas

Proposed steps for [`Erdos950.erdos_950.parts.iii.R1.H2.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos950.erdos_950.parts.iii.R1.H2.R2.lean#L263-L264) [#2359067] (unverified)

The function \(f(n)=\sum_{p<n}1/(n-p)\) is large when many primes lie just below \(n\). The bound \(o(\log\log n)\) is stronger than the known average \(f(n)\sim\log\log n\) in mean.

A concrete next step is a Brun–Titchmarsh bound on the number of primes in \((n-k,n)\), then sum \(1/k\) over those primes. The open leaf is the remaining weighted comparison at prime arguments.

This is unverified.

## Attempts and obstacles

The remaining obligations on this route are [`Erdos950.erdos_950.parts.iii.R1.H2.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos950.erdos_950.parts.iii.R1.H2.R2.lean#L263-L264) [#2359067]. No failure reports were indexed for the root or these leaves at review. The proposed argument has not been Lean-checked.

Verified 2026-12-27 against wiki index `8f28ef159670fc0b6fca72fc12a84ca132752313` using the brief, frontier and pinned declaration records.
