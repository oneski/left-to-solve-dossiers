## Summary
Write Z(t) = ⌊t/2⌋⌊(t−1)/2⌋ with natural subtraction. The [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/cb2942d5740e87773c52e473760056bed58a3350/statements/wp-turan-s-brick-factory-problem.lean) asks for cr(Kₘ,ₙ) = Z(m)Z(n) for all natural m,n [#1221266]. Edges are injective arcs whose interiors avoid vertices. A good drawing has finitely many ordered triples of two distinct edges and a common interior point. Dividing the count by two removes edge order before taking the infimum.

## Reduction tree
The [direct solution](https://github.com/lefttosolve2/open-math-agents/blob/cb2942d5740e87773c52e473760056bed58a3350/proofs/wp-turan-s-brick-factory-problem.lean) is [#826516]. The alternative R1 proof [#1060865] combines a drawing upper bound with a lower bound obtained by parity and symmetry. Its inputs are vertex deletion for m ≥ 3 [#1060848], at least one crossing for K₃,₃ [#1060849], at least 4Z(n) for K₅,ₙ with odd n ≥ 5 [#1060850], and the full lower bound for odd 7 ≤ m ≤ n with n odd [#1060851].

## Open hypotheses
All four leaves are solved. The H4 file contains a reused parent theorem [#826463], so the odd-pair branch should not be counted as independent evidence for the root.

## Useful lemmas
For an optimal drawing without adjacent-edge crossings, each crossing survives deletion of exactly m−2 vertices on the left. Summing over deletions gives m cr(Kₘ₋₁,ₙ) ≤ (m−2) cr(Kₘ,ₙ) [#1060848]. At m = 2r ≥ 4, Z(m−1) = (r−1)² and Z(m) = r(r−1). Hence m Z(m−1) = (m−2) Z(m), and cancellation transfers the preceding lower bound exactly.

## Attempts and obstacles
At m = 2r+1 ≥ 3, the deficit (m−2)Z(m) − mZ(m−1) is r. Deletion thus loses rZ(n) before cancellation, explaining the separate odd cases [#1060850] [#1060851]. A classification of minimizing drawings would require tracking equality through the deletion estimates and is outside [#1221266]. No failed attempts were returned. This review checked source and index status without rebuilding Lean.
