# Even partition values in arithmetic progressions

**Left to Solve ID** `PartitionParity.ahlgren.even`

For every residue progression modulo a positive integer, prove a square-root lower bound for occurrences of even partition values. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/PartitionParity.lean#L98)

## Reduction and accepted work

The selected route reduces the parity count to sparsity modulo 2 for an integer-coefficient cusp form. It has an accepted input for divergence of reciprocals of completely split primes, plus the counting argument using that divergence. [R1](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/reductions/PartitionParity.ahlgren.even.R1.lean) · [R1.H1.R1](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/reductions/PartitionParity.ahlgren.even.R1.H1.R1.lean)

Accepted proof files on this route include [R1.H1.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/proofs/PartitionParity.ahlgren.even.R1.H1.R1.H2.lean), [R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/proofs/PartitionParity.ahlgren.even.R1.H2.lean).

## Remaining Lean goal

The route has one unresolved hypothesis, `PartitionParity.ahlgren.even.R1.H1.R1.H1`. The wiki index at `c7d5d21` supplies no ready proof for it. The upstream proof tree at `1b65106` has the same proof filenames for this problem. [Exact Lean hypothesis](https://wiki.lefttosolve.com/api/decl/944236) · [Frontier](https://wiki.lefttosolve.com/api/frontier/PartitionParity.ahlgren.even)

The open input is mod-2 Hecke nilpotency along primes that split a common monic squarefree polynomial. Match the q-expansion indexing and the precise iterated coefficient operator, including repeated primes in the list. Ahlgren’s published lower bound identifies the target, while the leaf isolates the Galois representation input. [Ahlgren’s progression theorem](https://experts.illinois.edu/en/publications/distribution-of-parity-of-the-partition-function-in-arithmetic-pr/)
