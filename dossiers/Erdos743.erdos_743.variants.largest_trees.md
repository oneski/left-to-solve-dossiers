## Summary

The largest-trees statement is settled by packing with degree reserves and then controlling the remaining embedding steps. [#3087541] [#3087542]

## Reduction tree

The root calls cQ.main with n1 and n2. H1 supplies initial embeddings and lower bounds on unused neighbors, including ordered neighbors of reserved vertices. H2 controls residual degrees when embedding a further tree. [#952581] [#952572] [#952573]

## Open hypotheses

The frontier is settled with no open leaves. [#952572] [#952573]

## Useful lemmas

Accepted proof files for [Erdos743.erdos_743.variants.largest_trees](https://github.com/lefttosolve2/open-math-agents/blob/8824649b30c0d17088b5efd16199a0f5dfe11be3/proofs/Erdos743.erdos_743.variants.largest_trees.lean), [Erdos743.erdos_743.variants.largest_trees.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/8824649b30c0d17088b5efd16199a0f5dfe11be3/proofs/Erdos743.erdos_743.variants.largest_trees.R1.H1.lean), [Erdos743.erdos_743.variants.largest_trees.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/8824649b30c0d17088b5efd16199a0f5dfe11be3/proofs/Erdos743.erdos_743.variants.largest_trees.R1.H2.lean). [#952572] [#952573]

## Attempts and obstacles

The public failure list was empty at review. The thresholds have different quantifier orders. H1 selects L, whereas H2 must work for each admissible L before choosing its own constant. [#3087541] [#3087542]
