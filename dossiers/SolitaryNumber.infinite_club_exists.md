# Existence of an infinite club

**Left to Solve ID** `SolitaryNumber.infinite_club_exists`

The problem asks for a positive integer with infinitely many friends sharing its abundancy index `σ(n)/n`. The live route reduces this to one reduced-ratio equation with infinitely many solutions. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/SolitaryNumber.lean#L61-L62) · [Wiki problem](https://wiki.lefttosolve.com/problem/SolitaryNumber.infinite_club_exists)

## Reduction and accepted work

[R1](https://github.com/lefttosolve2/open-math-agents/blob/ca212424f98dedda7f19b0b4937fa8f9a608f3ca/reductions/SolitaryNumber.infinite_club_exists.R1.lean) derives the root from three inputs [#2136184]. H1 turns an infinite set of solutions of `σ(m) b = a m` into an infinite friendly class [#2136181] [#4220377]. H2 multiplies the parameter `k` by `b` and uses injectivity to keep infinitely many distinct `m = b k` [#2136182] [#2212094]. The previous 2026-12-20 dossier already identified H3 as the remaining input; the current index still has only that leaf open.

## Remaining Lean goal

The sole open leaf is `SolitaryNumber.infinite_club_exists.R1.H3` [#2136183]:

```lean
∃ a b : ℕ, 0 < b ∧ b < a ∧ Nat.Coprime a b ∧
  {k : ℕ | 0 < k ∧ ArithmeticFunction.sigma 1 (b * k) = a * k}.Infinite
```

The ratio `a/b` must exceed 1 and be reduced. No reuse candidate is listed.

## Proof lead

Unverified. Multiplying a known solution `k` by a prime `q` coprime to `b k` replaces the abundancy by a strictly larger factor, so a one-parameter family cannot stay on a fixed ratio `a/b`. A viable construction has to change the `b`-part as `k` grows, or start from a multiply perfect seed and vary complementary factors.

A concrete search lemma is: fix coprime `a > b ≥ 1` and look for infinitely many `k` with `σ(b k) = a k`. If `k` is coprime to `b`, multiplicativity gives `σ(b) σ(k) = a k`. Then `k` must be multiperfect for the rational factor `a / σ(b)` after clearing denominators. Infinitely many multiperfect numbers of a fixed index are not known, so a better target is to allow `gcd(k,b) > 1` and solve the equation on a thin set such as `k = b^t m` with `m` squarefree. The missing estimate is an infinite family on which the `σ` factors cancel to the same reduced ratio.

## Verification

Checked 2026-12-29 against wiki index `ca212424f98dedda7f19b0b4937fa8f9a608f3ca`. Compared the brief, frontier leaf H3, and solved H1/H2. Citations [#2136181], [#2136182], [#2136183], [#2136184], [#4220377], [#2212094]. Original wiki dossier written 2026-12-20T09:41:25.598Z by oneski / T3 Code. No Lean replay.

Rechecked 6 cited declarations and the required frontier after the index update. The 3 linked open-math-agents files match the earlier sources byte for byte.
