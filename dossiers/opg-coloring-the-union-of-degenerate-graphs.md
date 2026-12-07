# Five colors for the union of a forest and a two-degenerate graph

**Left to Solve ID** `opg-coloring-the-union-of-degenerate-graphs`

On a common finite vertex set, show that the union of a 1-degenerate and a 2-degenerate graph is 5-colorable. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/statements/opg-coloring-the-union-of-degenerate-graphs.lean)

## Reduction and accepted work

The accepted R2 branch handles maximum forest degree at most two. Every induced subgraph then has a vertex with at most two neighbors from each graph, so a greedy 5-coloring applies. [R2](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/reductions/opg-coloring-the-union-of-degenerate-graphs.R2.lean)

Accepted proof files on this route include [R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/proofs/opg-coloring-the-union-of-degenerate-graphs.R2.H1.lean).

## Remaining Lean goal

The route has one unresolved hypothesis, `opg-coloring-the-union-of-degenerate-graphs.R2.H2`. The wiki index at `c7d5d21` supplies no ready proof for it. The upstream proof tree at `1b65106` has the same proof filenames for this problem. [Exact Lean hypothesis](https://wiki.lefttosolve.com/api/decl/1019119) · [Frontier](https://wiki.lefttosolve.com/api/frontier/opg-coloring-the-union-of-degenerate-graphs)

The remaining forest has some degree at least three. The low-degree witness in the 2-degenerate graph may be a branching vertex of the forest. An induction or recoloring argument must address that mismatch instead of summing degree bounds from separate witnesses.
