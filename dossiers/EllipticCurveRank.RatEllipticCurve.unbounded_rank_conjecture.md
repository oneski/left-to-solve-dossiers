# Some conjectures about ranks of elliptic curves over ℚ — unbounded rank conjecture

**Left to Solve ID** `EllipticCurveRank.RatEllipticCurve.unbounded_rank_conjecture`

Construct rational elliptic curves of arbitrarily large rank. The root asks: `theorem unbounded_rank_conjecture (n : ℕ) : ∃ E : RatEllipticCurve, n ≤ E.rank`. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/EllipticCurveRank.lean#L232) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/EllipticCurveRank.RatEllipticCurve.unbounded_rank_conjecture)

## Reduction and accepted work

The indexed route below reduces the root to the displayed remaining input(s). Its reduction theorem is conditional; accepted sibling proofs discharge only their own hypotheses. The indexed solved inputs contribute the following:

- [OMA.R_EllipticCurveRank_RatEllipticCurve_unbounded_rank_conjecture_R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/EllipticCurveRank.RatEllipticCurve.unbounded_rank_conjecture.R1.lean#L17-L19): Prop := ∀ (E : WeierstrassCurve.Affine ℚ) [E.IsElliptic], ∃ E' : RatEllipticCurve, Module.finrank ℤ E.Point ≤ E'.rank Exact input: `Prop := ∀ (E : WeierstrassCurve.Affine ℚ) [E.IsElliptic], ∃ E' : RatEllipticCurve, Module.finrank ℤ E.Point ≤ E'.rank`.

Route: [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/EllipticCurveRank.RatEllipticCurve.unbounded_rank_conjecture.R1.lean)

Accepted proof files on this route include [R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/EllipticCurveRank.RatEllipticCurve.unbounded_rank_conjecture.R1.H2.lean).

## Remaining Lean goal

- `EllipticCurveRank.RatEllipticCurve.unbounded_rank_conjecture.R1.H1` · [Lean declaration 811676](https://wiki.lefttosolve.com/api/decl/811676).

```lean
∀ n : ℕ, ∃ (E : WeierstrassCurve.Affine ℚ) (_ : E.IsElliptic), n ≤ Module.finrank ℤ E.Point
```

## Proof lead

Prove independence of an explicit family of rational points on a parameterized nonsingular Weierstrass curve, then transfer that independence to the exact integer Module.finrank of E.Point. Producing many points without proving independence does not establish the requested lower rank bound. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/EllipticCurveRank.RatEllipticCurve.unbounded_rank_conjecture.lean`, `proofs/EllipticCurveRank.RatEllipticCurve.unbounded_rank_conjecture.R1.H1.lean`. The checks cover the indexed declarations and exact proof paths. Full Lean sources were not downloaded; the linked pinned declaration records supply the statement evidence. No new computation or `oma.sh check` was run. Pending submissions and desk availability were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/EllipticCurveRank.RatEllipticCurve.unbounded_rank_conjecture)
