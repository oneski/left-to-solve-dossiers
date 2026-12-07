# Andrica’s conjecture as an integer prime-gap inequality

**Left to Solve ID** `Andrica.andrica_conjecture`

For consecutive primes p < q, prove √q − √p < 1. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/Andrica.lean#L38)

## Reduction and accepted work

R3 isolates the integer inequality (q − p − 1)² < 4p. Its accepted bridge handles natural subtraction and the real square-root comparison. [R3](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/reductions/Andrica.andrica_conjecture.R3.lean)

Accepted proof files on this route include [R3.H1](https://github.com/lefttosolve2/open-math-agents/blob/c7d5d217d848696320e0b95815a2505311b98cee/proofs/Andrica.andrica_conjecture.R3.H1.lean).

## Remaining Lean goal

The route has one unresolved hypothesis, `Andrica.andrica_conjecture.R3.H2`. The wiki index at `c7d5d21` supplies no ready proof for it. The upstream proof tree at `1b65106` has the same proof filenames for this problem. [Exact hypothesis](https://wiki.lefttosolve.com/api/decl/801183) · [Frontier](https://wiki.lefttosolve.com/api/frontier/Andrica.andrica_conjecture)

An independent sieve checked all 78,497 consecutive prime pairs with q ≤ 10⁶. The full argument needs a uniform gap bound at the square-root scale. The short-interval exponent 0.525 supplies primes at a larger scale. [Baker, Harman and Pintz](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf)
