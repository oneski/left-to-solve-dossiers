## Summary

With pₙ the zero-based nth prime and uₙ = pₙ/(n+1), infinitely many n satisfy uₙ < uₙ₊₁ < uₙ₊₂. The [accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9bf8f472f9c6deff5071375bafd4b51a29df747c/proofs/Erdos968.erdos_968.variants.infinite_increasingTriples.lean) [#2106073] establishes the [increasing-triples variant](https://lefttosolve.com/p/Erdos968.erdos_968.variants.infinite_increasingTriples).

## Reduction tree

The root assembly [#2106071] uses R2 [#956925]. For arbitrarily large q, find a reduced residue a isolated on both sides by noncoprime residues out to radius r ≥ K log q [#956923]. A prime in that class of size at most q^L [#956924] connects the modulus scale to a logarithmic bound on the prime.

R1 [#956919] instead combines two consecutive gaps exceeding arbitrarily large multiples of their respective left-endpoint logarithms [#956917] with the eventual bound uₙ ≤ 2 log pₙ [#956918]. Its second subroute [#956916] uses the same isolation and prime-in-progression inputs [#956913] [#956914].

## Open hypotheses

No required leaf remains. In the other R1 subroute [#956912], the sifted set and close-pair estimate [#956910] is solved. The optional node `Erdos968.erdos_968.variants.infinite_increasingTriples.R1.H1.R1.H2` [#956911] still asks for simultaneous lower counts of primes in single columns and upper counts for pairs of columns of a common progression matrix. The matrix modulus is a primorial with at most one exceptional prime removed. A separate estimate for each column with different row ranges would not suffice.

## Useful lemmas

Cross-multiplication shows that uₙ < uₙ₊₁ exactly when pₙ₊₁−pₙ > uₙ. Apply this separately to both gaps [#956919]. The prior dossier identifies Left To Ask lemma `21774e7e5c1d1329c95e` as a checked finite-window implication for arbitrary lengths. Its analytic premise is separate.

## Attempts and obstacles

For a proposed extension to k consecutive gaps, fix k first. The prime number theorem bounds all ratios with pⱼ ≤ X by A log X for large X, absorbing the finite initial segment. The [Ford–Maynard–Tao result](https://arxiv.org/abs/1511.04468) supplies a window below X whose minimum gap exceeds A log X for sufficiently large X. Every fixed finite prefix has bounded gaps, so these starts escape that prefix. This argument explains the common threshold needed for longer runs. The two-sided isolation argument alone controls only two neighboring gaps [#956916].
