# Some conjectures about ranks of elliptic curves over ℚ — squarefree

**Left to Solve ID** `EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture.variants.squarefree`

Among squarefree quadratic twists, ranks zero and one are each predicted to occur with asymptotic density one half. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/EllipticCurveRank.lean#L221) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture.variants.squarefree)

## Reduction and accepted work

The frontier combines the following conditional reductions. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture.variants.squarefree.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture.variants.squarefree.R1.H1.lean).

## Remaining Lean goal

- `EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture.variants.squarefree.R1.H2` · [Lean declaration 811631](https://wiki.lefttosolve.com/api/decl/811631).

```lean
∀ (E : EllipticCurveRank.RatEllipticCurve) (r : ℕ), (r = 0 ∨ r = 1) → ∀ k : ℕ, ∃ N : ℕ, ∀ H ≥ N, ((k : ℤ) + 1) * |2 * ((({d ∈ EllipticCurveRank.RatEllipticCurve.twistIndexLE H | Squarefree d ∧ E.twistRank d = r}).ncard : ℕ) : ℤ) - 1 * ((({d ∈ EllipticCurveRank.RatEllipticCurve.twistIndexLE H | Squarefree d}).ncard : ℕ) : ℤ)| < 2 * ((({d ∈ EllipticCurveRank.RatEllipticCurve.twistIndexLE H | Squarefree d}).ncard : ℕ) : ℤ)
```

## Proof lead

First convert the integer inequality indexed by k into the usual relative-density limit for each r=0,1, proving positivity and divergence of the squarefree twist denominator. The actual arithmetic input must control ranks for every rational elliptic curve; parity or an average-rank upper bound alone does not imply equal halves. This is a reformulation target, not a proof of the remaining Goldfeld assertion. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture.variants.squarefree.lean`, `proofs/EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture.variants.squarefree.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture.variants.squarefree)
