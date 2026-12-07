# Some conjectures about ranks of elliptic curves over ℚ — twentyone le rank height count asymptotic

**Left to Solve ID** `EllipticCurveRank.RatEllipticCurve.twentyone_le_rank_height_count_asymptotic`

[PPVW2016] 8.2(c): the number of elliptic curves over ℚ with rank ≥ 21 and naïve height at most `H` is asymptotically at most `H ^ o(1)`. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/EllipticCurveRank.lean#L265) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/EllipticCurveRank.RatEllipticCurve.twentyone_le_rank_height_count_asymptotic)

## Reduction and accepted work

The selected conditional route is listed below; its open hypotheses must be supplied before its conclusion can be used. The indexed solved inputs contribute: `OMA.R_EllipticCurveRank_RatEllipticCurve_twentyone_le_rank_height_count_asymptotic_R1.H1`: Bridge: eventual integer bounds `c(H)^{j+1} ≤ H` for every `j` give `c(H) ≤ H^{o(1)}`. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/EllipticCurveRank.RatEllipticCurve.twentyone_le_rank_height_count_asymptotic.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/EllipticCurveRank.RatEllipticCurve.twentyone_le_rank_height_count_asymptotic.R1.H1.lean).

## Remaining Lean goal

- `EllipticCurveRank.RatEllipticCurve.twentyone_le_rank_height_count_asymptotic.R1.H2` · [Lean declaration 811674](https://wiki.lefttosolve.com/api/decl/811674).

```lean
∀ j : ℕ, ∃ H₀ : ℕ, ∀ H ≥ H₀, {E ∈ heightLE H | 21 ≤ E.rank}.ncard ^ (j + 1) ≤ H
```

For `EllipticCurveRank.RatEllipticCurve.twentyone_le_rank_height_count_asymptotic.R1.H2`: Integer core: `c(H)^{j+1} ≤ H` eventually, for every `j`.

## Proof lead

Relate heightLE to an explicit parametrisation and prove a uniform upper bound on rank>=21 curves small enough for every power j+1. A density-zero estimate alone is too weak for this subpolynomial counting assertion. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/EllipticCurveRank.RatEllipticCurve.twentyone_le_rank_height_count_asymptotic.lean`, `proofs/EllipticCurveRank.RatEllipticCurve.twentyone_le_rank_height_count_asymptotic.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths using the downloaded upstream tree. Full Lean sources were not compiled locally; no `oma.sh check`, witness computation, desk availability check, or pending-submission check was performed. No reuse proof is asserted to match this leaf. [Frontier](https://wiki.lefttosolve.com/api/frontier/EllipticCurveRank.RatEllipticCurve.twentyone_le_rank_height_count_asymptotic)
