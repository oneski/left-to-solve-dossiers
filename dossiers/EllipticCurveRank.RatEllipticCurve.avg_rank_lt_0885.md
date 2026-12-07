# Some conjectures about ranks of elliptic curves over ℚ — avg rank lt 0885

**Left to Solve ID** `EllipticCurveRank.RatEllipticCurve.avg_rank_lt_0885`

Bound the average rational elliptic-curve rank below 0.885 via five-descent and a large parity-controlled subfamily. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/EllipticCurveRank.lean#L117) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/EllipticCurveRank.RatEllipticCurve.avg_rank_lt_0885)

## Reduction and accepted work

The root is obtained conditionally from the following reduction route; proving a reduction is distinct from discharging its inputs. The indexed accepted input [H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/EllipticCurveRank.RatEllipticCurve.avg_rank_lt_0885.R1.H1.R2.lean#L161-L162) supplies `∀ E : RatEllipticCurve, Module.Finite ℤ E.toWeierstrass.Point`. The indexed accepted input [H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/EllipticCurveRank.RatEllipticCurve.avg_rank_lt_0885.R1.H2.R2.lean#L198-L199) supplies `∀ E : RatEllipticCurve, Module.Finite ℤ E.toWeierstrass.Point`. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/EllipticCurveRank.RatEllipticCurve.avg_rank_lt_0885.R1.lean) → [R1.H1.R2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/EllipticCurveRank.RatEllipticCurve.avg_rank_lt_0885.R1.H1.R2.lean) → [R1.H2.R2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/EllipticCurveRank.RatEllipticCurve.avg_rank_lt_0885.R1.H2.R2.lean)

Accepted proof files on this route include [R1.H1.R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/EllipticCurveRank.RatEllipticCurve.avg_rank_lt_0885.R1.H1.R2.H1.lean), [R1.H2.R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/EllipticCurveRank.RatEllipticCurve.avg_rank_lt_0885.R1.H2.R2.H1.lean).

## Remaining Lean goal

- `EllipticCurveRank.RatEllipticCurve.avg_rank_lt_0885.R1.H1.R2.H2` · [Lean declaration 811592](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/EllipticCurveRank.RatEllipticCurve.avg_rank_lt_0885.R1.H1.R2.lean#L168-L175).

```lean
(∀ E : RatEllipticCurve, Finite (E.toWeierstrass.Point ⧸ LinearMap.range ((5 : ℤ) • LinearMap.id : E.toWeierstrass.Point →ₗ[ℤ] E.toWeierstrass.Point))) ∧ ∀ ε : ℝ, 0 < ε → ∀ᶠ H : ℕ in atTop, (∑ᶠ E : heightLE H, (Nat.card (E.1.toWeierstrass.Point ⧸ LinearMap.range ((5 : ℤ) • LinearMap.id : E.1.toWeierstrass.Point →ₗ[ℤ] E.1.toWeierstrass.Point)) : ℝ)) / (heightLE H).ncard ≤ 6 + ε
```
- `EllipticCurveRank.RatEllipticCurve.avg_rank_lt_0885.R1.H2.R2.H2` · [Lean declaration 811605](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/EllipticCurveRank.RatEllipticCurve.avg_rank_lt_0885.R1.H2.R2.lean#L205-L215). For every positive error δ and sufficiently large height bound, extract from the full finite height set a subfamily of relative size at least 0.5501−δ with an integer statistic s. Zero s must force the point quotient by five to be finite of size at most one; at least a 0.5−δ fraction of the subfamily has even s, and its mean of 5^s is at most 6+δ.

## Proof lead

For H1 separate finite generation of rational points from an average bound on the quotient by five. H2 additionally demands a subset of density at least 0.5501 and a parity balance for s with a five-power moment bound. Any Selmer theorem must be bridged to the actual point quotient and this height ordering; the constants cannot be inferred from average rank alone. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/EllipticCurveRank.RatEllipticCurve.avg_rank_lt_0885.lean`, `proofs/EllipticCurveRank.RatEllipticCurve.avg_rank_lt_0885.R1.H1.R2.H2.lean`, `proofs/EllipticCurveRank.RatEllipticCurve.avg_rank_lt_0885.R1.H2.R2.H2.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/EllipticCurveRank.RatEllipticCurve.avg_rank_lt_0885) Full Lean sources were not downloaded for this dossier; the linked pinned declaration records and problem index supplied the statements and accepted-input status. Pending submissions and desk availability were not checked. No Lean proof or `oma.sh check` was run.
