# An explicit lower bound for odd partition values

**Left to Solve ID** `PartitionParity.bellaiche_nicolas.odd_explicit`

Count indices n ≤ x for which the partition number is odd. The target is at least 0.037√x/(log x)^(7/8) for every real x ≥ 2. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/PartitionParity.lean#L129)

## Reduction and accepted work

The accepted side supplies the bounded range and the conversion from prime pairs to odd coefficients. The leaf requires at least Y(⌊√Y⌋+1)/64 qualifying ordered prime pairs in [Y,2Y] for Y = 2ᵗ and t ≥ 25. [R2](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/reductions/PartitionParity.bellaiche_nicolas.odd_explicit.R2.lean)

Accepted proof files on this route include [R2.H2](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/proofs/PartitionParity.bellaiche_nicolas.odd_explicit.R2.H2.lean).

## Remaining Lean goal

The route has one unresolved hypothesis, `PartitionParity.bellaiche_nicolas.odd_explicit.R2.H1`. The wiki index at `c7d5d21` supplies no ready proof for it. The upstream proof tree at `1b65106` has the same proof filenames for this problem. [Exact Lean hypothesis](https://wiki.lefttosolve.com/api/decl/944463) · [Frontier](https://wiki.lefttosolve.com/api/frontier/PartitionParity.bellaiche_nicolas.odd_explicit)

The pairs have residues 5 and 11 modulo 24, a nonzero coefficient of the eleventh power of the pentagonal series on the second prime, and a sum outside 16 times a square. Wang’s asymptotic argument is a source for the pair construction. The Lean goal additionally needs the explicit coefficient and starting scale. [Wang, New lower bounds for even and odd values of the partition function](https://arxiv.org/abs/2611.10899)
