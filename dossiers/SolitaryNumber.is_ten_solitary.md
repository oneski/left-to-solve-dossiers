# Solitariness of ten and the residual odd-square case

**Left to Solve ID** `SolitaryNumber.is_ten_solitary`

Show that no positive integer other than 10 has the same abundancy index σ(n)/n = 9/5. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/SolitaryNumber.lean#L52)

## Reduction and accepted work

The selected reductions isolate odd squares and split at seven distinct prime factors. The leaf also carries a factor-chain constraint on each prime divisor other than 5. [R1](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/reductions/SolitaryNumber.is_ten_solitary.R1.lean) · [R1.H3.R1](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/reductions/SolitaryNumber.is_ten_solitary.R1.H3.R1.lean) · [R1.H3.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/reductions/SolitaryNumber.is_ten_solitary.R1.H3.R1.H2.R1.lean) · [R1.H3.R1.H2.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/reductions/SolitaryNumber.is_ten_solitary.R1.H3.R1.H2.R1.H2.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/proofs/SolitaryNumber.is_ten_solitary.R1.H1.lean), [R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/proofs/SolitaryNumber.is_ten_solitary.R1.H2.lean), [R1.H3.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/proofs/SolitaryNumber.is_ten_solitary.R1.H3.R1.H1.lean), [R1.H3.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/proofs/SolitaryNumber.is_ten_solitary.R1.H3.R1.H2.R1.H1.lean), [R1.H3.R1.H2.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/proofs/SolitaryNumber.is_ten_solitary.R1.H3.R1.H2.R1.H2.R1.H1.lean).

## Remaining Lean goal

The route has one unresolved hypothesis, `SolitaryNumber.is_ten_solitary.R1.H3.R1.H2.R1.H2.R1.H2`. The wiki index at `c7d5d21` supplies no ready proof for it. The upstream proof tree at `1b65106` has the same proof filenames for this problem. [Exact Lean hypothesis](https://wiki.lefttosolve.com/api/decl/948236) · [Frontier](https://wiki.lefttosolve.com/api/frontier/SolitaryNumber.is_ten_solitary)

For m in the residual class, show 10σ(m) ≠ 18m. The condition for a prime p is that it divides σ of the cofactor after removing its full p-power. A factor-chain argument must keep this coprime cofactor explicit and cover all supports of size at least seven.
