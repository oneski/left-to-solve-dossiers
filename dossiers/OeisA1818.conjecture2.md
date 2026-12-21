## Summary
For an odd prime p, form the (p−1)-square matrix M with diagonal one and off-diagonal entries (j+k)/(j−k), using indices 1 through p−1. The [accepted Lean result](https://github.com/lefttosolve2/open-math-agents/blob/1c34ea0f35291a9cfb887c83182a13835f67a511/proofs/OeisA1818.conjecture2.lean) [#246458] gives per(M) = ((p−2)!!)² modulo p². This is the I+Rₚ permanent in [Yang and Zhang, Theorem 3, equation (15)](https://arxiv.org/pdf/2605.19502#page=3).

## Reduction tree
The root assembly [#246443] follows R1 [#968982]. Let C have zero diagonal and entries 1/(i−j) elsewhere. The first step [#968980] gives per(M) = 2^(p−1)(p−1)! per(C). The second [#968981] gives per(C) = (−1)^((p−1)/2). Pairing the even factors as p−r and p+r for odd r below p contributes −r² each modulo p², canceling the sign.

## Open hypotheses
All six inputs are solved. The [cycle reduction](https://github.com/lefttosolve2/open-math-agents/blob/1c34ea0f35291a9cfb887c83182a13835f67a511/reductions/OeisA1818.conjecture2.R1.H2.R1.lean) [#968978] cancels each cycle type with a cycle of length at least three [#968976]. Fixed points vanish on the diagonal. Pairings all have the same sign, so det(C) = 1 [#968977] suffices.

## Useful lemmas
For p = 2m+1 set yᵢ = (i+1)^p with i starting at zero. The determinant reduction [#968974] compares (2m)! det(C) with the determinant of the zero-diagonal matrix B having off-diagonal yᵢ/(yᵢ−yⱼ) [#968972]. The change of basis for 2B has unit determinant and diagonal entries 2i+1−2m [#968973]. Invertibility matters over this residue ring.

## Attempts and obstacles
I checked the bridge and final congruence in Python for p = 3,5,7,11,13,17,19 by accumulating permanents over column subsets. The stronger p³ modulus fails at 3 (19 versus 1 modulo 27) and 5 (34 versus 9 modulo 125). These checks are independent of the earlier Ryser computation. No failures were listed and no independent Lean build was run.
