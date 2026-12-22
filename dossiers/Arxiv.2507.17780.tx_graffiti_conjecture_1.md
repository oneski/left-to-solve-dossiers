## Summary

For a finite connected simple graph of maximum degree D ≥ 2, the annihilation number a, Havel–Hakimi residue R and independence number α satisfy (a+R)/D ≤ α. The [Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/9bf8f472f9c6deff5071375bafd4b51a29df747c/proofs/Arxiv.2507.17780.tx_graffiti_conjecture_1.lean) uses real division [#2900350]. The degree condition matters when reading [Davila, Brimkov and Pepper, Conjecture 1](https://arxiv.org/html/2507.17780v1). K₂ has a = R = α = D = 1 and fails. C₄ has all four quantities equal to 2, so even regular bipartite graphs can attain equality.

## Reduction tree

R1 [#832870] combines R ≤ α [#832864] with a ≤ (D−1)α. For the latter, write n,m for the vertex and edge counts. The a smallest degrees sum to at most m, so the others sum to at least m and a ≤ n−m/D. Compare with the Caro–Wei sum W = Σᵥ 1/(1+deg v) ≤ α [#832865].

The nested residue argument [#832863] deletes a maximum-degree vertex of positive degree without decreasing residue [#832860]. At the edgeless base case the residue is bounded by the degree-list length [#832861] and all remaining vertices are independent.

## Open hypotheses

All four inputs are solved. The guarded inequality [#2900350] has no required open leaves. The following equality analysis is supplementary.

## Useful lemmas

Put g = Dα−a−R and x = m/n. For D ≥ 4, Jensen applied to W gives a/α ≤ (1−x/D)(1+2x) ≤ (2D+1)²/(8D). Hence g ≥ (D/2−3/2−1/(8D))α > 0.

For D = 3, 1/(d+1) ≥ 1/2−d/12 for every degree d, so 2W ≥ n−m/3 ≥ a. In a connected noncomplete graph choose an induced path x–y–z. If a random vertex order begins x,y,z, the independent set of local minima can be enlarged by z. This positive-probability improvement gives α > W, leaving only K₄ for equality at D = 3. For noncomplete graphs with q = m−n ≥ 0, Brooks' bound α ≥ n/3 and W = n/3+n₃/12−q/3 give g ≥ max(q/3,n₃/6−q/3), where n₃ counts degree-three vertices.

## Attempts and obstacles

At D = 2 the connected possibilities are paths and cycles. Here a = α, so equality requires R = α. A Havel–Hakimi step on at least three twos replaces three twos by two ones. Finishing the remaining degree list gives R(Pₙ) = 1+⌈(n−2)/3⌉ and R(Cₙ) = ⌈n/3⌉. Comparing with ⌈n/2⌉ and ⌊n/2⌋ respectively gives P₃, P₄, P₆, C₃, C₄, C₅ and C₇. Together with K₄ this matches the prior dossier's reported enumeration of connected labelled graphs on 2–7 vertices using edge masks, independent-set masks and direct residue computation. That enumeration was not rerun here.
