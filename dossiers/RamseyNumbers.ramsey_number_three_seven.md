## Summary
The [accepted solution](https://github.com/lefttosolve2/open-math-agents/blob/7b6fb0b28edfefc2ee2b6315f2a2a1498effc9eb/proofs/RamseyNumbers.ramsey_number_three_seven.lean) [#2963906] proves R(3,7) = 23. Every graph on 23 vertices has a triangle or an independent seven-set. A 22-vertex example avoids both.

## Reduction tree
R1 [#979814] combines the explicit lower witness with the 18-vertex Ramsey property for (3,6) [#979812]. In a 23-vertex counterexample, neighbors are independent and 18 nonneighbors would supply a triangle or an independent six-set extendible by the vertex. Hence degrees are five or six. The degree sum excludes all fives, bringing [#979813] into play.

The nested argument [#979807] forces six-regularity [#979805] and counts 18 rooted four-cycle incidences per vertex [#979806]. The total 23·18 is not divisible by four, although each cycle has four roots.

## Open hypotheses
All six inputs are solved. The [atlas reduction](https://github.com/lefttosolve2/open-math-agents/blob/7b6fb0b28edfefc2ee2b6315f2a2a1498effc9eb/reductions/RamseyNumbers.ramsey_number_three_seven.R1.H2.R1.H2.R1.lean) [#979789] actually rules out the regular configuration, using classification of the sparse 16-vertex nonneighbor graph [#979786] and weight certificates for each encoding [#979787]. The incidence conclusion then follows by contradiction.

## Useful lemmas
A triangle-free extension of a critical graph needs an independent neighborhood U for the new vertex. Its independent seven-sets correspond exactly to old independent six-sets disjoint from U. Enlarging U can only decrease the count, so maximal independent neighborhoods suffice for minimization.

## Attempts and obstacles
The prior dossier reports 191 rows of [McKay's classification](https://doi.org/10.1002/jgt.3190160111), each triangle-free with independence number six. Among 513,438 independent neighborhoods the minimum was ten obstructions, attained three times across two rows. The reported r37_22.g6 SHA256 was 228d886ee01b3003d90c768af57804954f7adccbca901a3eeb3c69ccc020e8c5. I did not rerun the catalogue audit.

I separately enumerated symmetric nonzero difference sets S modulo 21, 22 and 23, rejecting sums of two elements in S that remain in S. Rooting independent sets at zero by translation gave 55, 164 and 122 triangle-free choices with minimum independence numbers 6, 7 and 7 respectively. Thus a cyclic witness cannot supply order 22. These Python checks were separate from Lean. No failures were listed and no independent Lean build was run.
