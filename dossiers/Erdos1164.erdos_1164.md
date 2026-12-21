## Summary
For a simple random walk on ℤ², let Rₙ be the radius of the disk around the origin covered by time n. For every ε > 0 the [accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/7b6fb0b28edfefc2ee2b6315f2a2a1498effc9eb/proofs/Erdos1164.erdos_1164.lean) [#115315] gives constants c > 0 and C such that eventually c√log n ≤ log Rₙ ≤ C√log n with probability at least 1−ε.

## Reduction tree
R1 [#914246] combines lower [#914241] and upper [#914242] estimates with half the error budget each. The upper reduction [#914240] uses even horizontal displacements of magnitude at least d, 4 ≤ d ≤ n, for which the discounted first-hit deficit is at least a positive constant times log d/log n [#914234]. A common deficit q for all required differences in a nonempty target set S excluding the origin bounds its cover probability by 4 exp(−q log |S|/2) [#914235].

## Open hypotheses
All six inputs are solved. The probability statement allows exceptional walks at each n. An all-east path has positive probability and misses the unit disk.

## Useful lemmas
The nested argument [#914233] compares discounted probabilities of full coverage and exactly one missing point [#914231]. If A(U) and B(U) denote those two events' probabilities at fixed time, Σ_{x∈U} A(U∖{x}) = |U|A(U)+B(U) [#914232]. A fully covered set contributes every deletion, a single miss contributes exactly one, and more misses contribute none.

## Attempts and obstacles
[Dembo–Peres–Rosen–Zeitouni, Theorem 1.4](https://arxiv.org/pdf/math/0107191#page=3) gives the disk cover-time limit P(log Tᵣ ≤ t(log r)²) → exp(−4/t). With matching disk conventions, Rₙ ≥ r iff Tᵣ ≤ n. For x > 0 take r = ⌈exp(x√log n)⌉. Bracket log n/(log r)² by fixed t on either side of 1/x² before taking limits. The resulting tail of log(max(1,Rₙ))/√log n is exp(−4x²), unchanged by shifting the radius by one. The limiting p-quantile is √(−log(1−p))/2, including median √(log 2)/2. This distributional deduction gives no almost-sure convergence. No failures were listed and no independent Lean build was run.
