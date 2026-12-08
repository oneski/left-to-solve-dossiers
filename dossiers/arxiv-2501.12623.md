# Chevalley–Warning-type zeta bound: P,Q with degree sum ≤ 3^r·C(n+r-1,r-1)·(2d+1)^n

**Left to Solve ID** `arxiv-2501.12623`

For a finite field F, any system of r ≥ 1 polynomials of total degree ≤ d in n variables has a zeta series realized as P′Q − PQ′ = PQ·series, with coprime P,Q of constant term 1 and natDegree sum bounded by 3^r·C(n+r-1,r-1)·(2d+1)^n. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/db8e14c76273a10ba83031a530acc7013d906632/statements/arxiv-2501.12623.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2501.12623)

## Reduction and accepted work

The checked wiki record contains the root statement and no reduction or accepted proof file. The open goal is the root declaration itself.

## Remaining Lean goal

- `arxiv-2501.12623` · [Lean declaration 1043631](https://wiki.lefttosolve.com/api/decl/1043631) (`OMA.S_arxiv_2501_12623.main`).

```lean
∀ (F : Type u) [Field F] [Fintype F] (n r d : ℕ), 0 < n → 0 < r → 0 < d → ∀ equations : Fin r → MvPolynomial (Fin n) F, (∀ j, (equations j).totalDegree ≤ d) → ∃ P Q : Polynomial ℚ, P.coeff 0 = 1 ∧ Q.coeff 0 = 1 ∧ IsCoprime P Q ∧ P.natDegree + Q.natDegree ≤ 3 ^ r * (n + r - 1).choose (r - 1) * (2 * d + 1) ^ n ∧ (P.derivative : PowerSeries ℚ) * (Q : PowerSeries ℚ) - (P : PowerSeries ℚ) * (Q.derivative : PowerSeries ℚ) = (P : PowerSeries ℚ) * (Q : PowerSeries ℚ) * pointCountSeries equations
```

## Proof lead

Formalize the point-count series `pointCountSeries` as the logarithmic derivative Z′/Z with Z a rational function P/Q, and apply Dwork rationality combined with the degree bound from Bombieri/Deligne-Katz. Key Lean steps: construct the numerator from `Fintype.card F^m` fixed points using Möbius-type inversion, invoke `PowerSeries.inv` on Q and show (log Z)′ = (series). The rank bound 3^r·C(n+r-1,r-1)·(2d+1)^n is exactly Bombieri's; pick it up from the arXiv paper's §3. Trap: `extensionPointCount` counts in the algebraic closure with Frob-fixed; this matches |X(F_{q^m})| only when the equations cut out a reduced variety. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `db8e14c76273a10ba83031a530acc7013d906632`. The wiki reported no existing dossier. Upstream revision `d3b1933a9c2d34036bcfd130ce02211b57c31ed1` has no file at `proofs/arxiv-2501.12623.lean`. The checks cover the indexed declarations and exact proof paths. The proposed lead was not Lean-checked. Pending submissions and desk availability were not checked. [Wiki record](https://wiki.lefttosolve.com/api/problem/arxiv-2501.12623)
