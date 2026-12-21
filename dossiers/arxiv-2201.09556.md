## Summary
For an infinite word over a finite alphabet, suppose one constant C bounds the number of palindromes needed to concatenate every prefix. Then the word is ultimately periodic [#1066567]. The [source paper](https://arxiv.org/abs/2201.09556) motivates the question. The [direct Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/cb2942d5740e87773c52e473760056bed58a3350/proofs/arxiv-2201.09556.lean) [#2808858] ends by bounding a selected family of positions by a polynomial in a height parameter, contradicting its exponential cardinality.

## Reduction tree
R1 [#989140] handles alphabet size at most one or C ≤ 1 by constancy, then splits C ≥ 2 between binary [#989138] and larger alphabets [#989139]. For the binary case [#989135], if every starting point bounded its palindromic extensions, each cut would have finitely many successors. After at most C cuts only finitely many lengths would be reachable. Thus some suffix has arbitrarily long palindromic prefixes. Iterating shift closure [#989131] preserves boundedness there, so [#989132] gives ultimate periodicity.

## Open hypotheses
None. The binary, larger-alphabet and long-palindromic-prefix proofs respectively invoke copies of the parent theorem [#2797357] [#2757214] [#2780777]. Their extra assumptions are unnecessary once the parent is available.

## Useful lemmas
Deleting the first letter costs at most one additional piece [#989131]. Drop a singleton, or split the remainder of a longer palindrome into its palindromic interior and its last letter. Repeated shifts alone give a bound depending on the offset. For the literature route from [Rukavicka's factor result](https://doi.org/10.1016/j.ejc.2025.104237), the useful uniform bridge is [Saarela's comparison](https://doi.org/10.1007/978-3-319-66396-8_19), bounding factor palindromic length by twice the prefix bound.

## Attempts and obstacles
The converse fails for periodic abcabc… . Neither adjacent nor distance-two letters agree, excluding every palindrome center of length two or three. Prefix length n therefore needs n pieces. The earlier dossier reports dynamic programming and reflection checks on 1,513 primitive binary and ternary periods. Those tests concern symmetry of the period on its residue circle and were not repeated here. No failures were listed and no independent Lean build was run.
