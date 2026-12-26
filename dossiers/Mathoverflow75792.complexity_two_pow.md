## Summary

Integer complexity of powers of two

**Left to Solve ID** `Mathoverflow75792.complexity_two_pow`

The integer complexity of `n` is the least number of ones needed to write `n` using addition, multiplication, and parentheses. The question asks whether `complexity (2^n) = 2n` for every positive `n`. The upper bound is the doubling expression `2^n = 2 · 2 · … · 2`.

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Mathoverflow75792.complexity_two_pow) · [Wiki brief](https://wiki.lefttosolve.com/api/brief/Mathoverflow75792.complexity_two_pow) · [MathOverflow 75792](https://mathoverflow.net/questions/75792)

Current route · [`Mathoverflow75792.complexity_two_pow.R1.H2.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/f874f76f2cdb5cbafe074ed0b2e14965ee0b8c45/reductions/Mathoverflow75792.complexity_two_pow.R1.H2.R2.lean#L52-L53) [#966344]

## Reduction tree

The cheapest remaining route is [`R1`](https://github.com/lefttosolve2/open-math-agents/blob/f874f76f2cdb5cbafe074ed0b2e14965ee0b8c45/reductions/Mathoverflow75792.complexity_two_pow.R1.lean#L15-L17) [#966354]. It uses the proved upper bound `R1.H1` [#966352]: `2^n` is reachable in `2n` steps. The remaining obligation is minimality, `R1.H2` [#966353].

[`R1.H2.R2`](https://github.com/lefttosolve2/open-math-agents/blob/f874f76f2cdb5cbafe074ed0b2e14965ee0b8c45/reductions/Mathoverflow75792.complexity_two_pow.R1.H2.R2.lean#L55-L86) [#966345] reduces that minimality statement to a comparison of the two odd neighbors of a power of two. The construction `R1.H2.R2.H1` [#966343] produces an odd predecessor at every dyadic exponent with only logarithmic overhead. What remains is a lower bound on the combined complexity of those two neighbors.

## Open hypotheses

One leaf remains.

- **`Mathoverflow75792.complexity_two_pow.R1.H2.R2.H2`** · [#966344] · [Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/f874f76f2cdb5cbafe074ed0b2e14965ee0b8c45/reductions/Mathoverflow75792.complexity_two_pow.R1.H2.R2.lean#L52-L53)

```lean
∀ B : ℕ, ∃ j>B, ∀ b c : ℕ, Reachable (2^(2^j)-1) b → Reachable (2^(2^j)+1) c → 4*(2^j) ≤ b+c+2^(j/2)
```

The leaf asks for an unbounded sequence of exponents `j` such that any expressions for `2^(2^j)−1` and `2^(2^j)+1` have combined length at least `4·2^j − 2^(j/2)`. That saving is smaller than the cost of the extra doubling steps, so the leaf implies that no expression shorter than `2·2^j` reaches `2^(2^j)`.

## Useful lemmas

Proposed steps for [`Mathoverflow75792.complexity_two_pow.R1.H2.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/f874f76f2cdb5cbafe074ed0b2e14965ee0b8c45/reductions/Mathoverflow75792.complexity_two_pow.R1.H2.R2.lean#L52-L53) [#966344] (unverified)

The leaf is an infinitary lower-bound statement, so a finite table cannot close it. The useful next step is to isolate the last operation in a shortest expression for each odd neighbor.

1. If a shortest expression for `2^(2^j)±1` ends in a product, Selfridge's bound `m^3 ≤ 3^k` already constrains the factors. Formalize that product case separately from the sum case, because the two neighbors are odd and therefore cannot both be even.
2. If the last operation is a sum `x+y`, the induction hypothesis controls only smaller powers of two. The missing lemma is a uniform lower bound for `complexity(2^(2^j)−1)` and `complexity(2^(2^j)+1)` when the complementary summand is small. The square-root slack `2^(j/2)` in the leaf is the intended error term for that comparison.
3. The solved construction [#966343] already supplies one family of expressions for the odd predecessor. Compare that family with any competing expression and show that a saving on one neighbor forces a matching extra cost on the other.

These steps are unverified. No computation was run for this draft.

## Attempts and obstacles

The remaining obligations on this route are [`Mathoverflow75792.complexity_two_pow.R1.H2.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/f874f76f2cdb5cbafe074ed0b2e14965ee0b8c45/reductions/Mathoverflow75792.complexity_two_pow.R1.H2.R2.lean#L52-L53) [#966344]. No failure reports were indexed for the root or these leaves at review. The proposed argument has not been Lean-checked.

Verified 2026-12-26 against wiki index `f874f76f2cdb5cbafe074ed0b2e14965ee0b8c45` using the brief, frontier and pinned declaration records.
