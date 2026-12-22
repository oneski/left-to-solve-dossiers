## Summary

For each ε > 0, every sufficiently large n satisfies R(Cₙ,Cₙ,Cₙ) ≤ (4+ε)n. The [accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/9bf8f472f9c6deff5071375bafd4b51a29df747c/proofs/Erdos556.erdos_556.variants.luczak_asymptotic.lean) [#178484] takes a common threshold for the odd estimate at ε and the even estimate at tolerance 1 [#178481] [#178483], then splits by parity.

## Reduction tree

R2 [#943542] combines solved eventual upper bounds of 4n for even [#943540] and odd [#943541] lengths. The even file contains the even asymptotic reduction and solution [#178444] [#178474]. The odd file uses the eventual exact odd result [#178476] [#178477]. R1 [#943539] instead asks for monochromatic cycles in complete graphs on 2n vertices for even n and 4n−3 for odd n. Its odd input [#943538] is solved, with the threshold conversion [#178437].

## Open hypotheses

The required frontier is empty. The following optional labels share the prefix `Erdos556.erdos_556.variants.luczak_asymptotic`.

- `.R1.H1` [#943537] asks for the stronger even colouring bound.
- Under [#2919534], `.R2.H1.R1.H1` [#2919532] asks for eventual equality 2n on even lengths and `.R2.H1.R1.H2` [#2919533] weakens that equality to ≤ 4n.
- Under [#2919537], `.R2.H2.R1.H1` [#2919535] asks for eventual equality 4n−3 on odd lengths and `.R2.H2.R1.H2` [#2919536] asks for the corresponding weakening.

## Useful lemmas

For either weakening keep the original threshold and rewrite by the assumed equality. Use 2n ≤ 4n or natural subtraction 4n−3 ≤ 4n. Compare the [even-cycle paper](https://doi.org/10.1016/j.jctb.2008.12.002) and [odd-cycle paper](https://doi.org/10.1016/j.endm.2005.05.053) when matching exact statements.

## Attempts and obstacles

For odd n take four parts of size n−1 labelled by two bits. Colour cross edges by the first differing bit and all internal edges with colour three. The first two colour graphs are bipartite, and each component of the third has fewer than n vertices. This gives the lower bound 4n−3. It does not exclude even cycles. Nor can an odd upper bound be transferred by shortening a cycle, since a cycle need not contain a shorter cycle as a subgraph.
