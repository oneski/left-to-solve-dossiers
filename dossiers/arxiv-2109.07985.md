# Fujita-Murakami deformed Cartan matrix of type C₂: determinant and inverse

**Left to Solve ID** `arxiv-2109.07985`

The explicit deformed Cartan matrix C(q,t) of type C₂ = B₂ with (d₁,d₂)=(1,2) equals the stated 2×2 matrix; its determinant equals q³t⁻² + q⁻³t² = q⁻³t²(1 + q⁶t⁻⁴); its inverse equals the stated scalar times the stated adjugate matrix, all over Q(q,t). [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/db8e14c76273a10ba83031a530acc7013d906632/statements/arxiv-2109.07985.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2109.07985)

## Reduction and accepted work

The checked wiki record contains the root statement and no reduction or accepted proof file. The open goal is the root declaration itself.

## Remaining Lean goal

- `arxiv-2109.07985` · [Lean declaration 1039479](https://wiki.lefttosolve.com/api/decl/1039479) (`OMA.S_arxiv_2109_07985.main`).

```lean
cartanC2 = !![q * t⁻¹ + q⁻¹ * t, -(q + q⁻¹); -1, q ^ 2 * t⁻¹ + q ^ (-2 : ℤ) * t] ∧ cartanC2.det = q ^ 3 * t ^ (-2 : ℤ) + q ^ (-3 : ℤ) * t ^ 2 ∧ cartanC2.det = q ^ (-3 : ℤ) * t ^ 2 * (1 + q ^ 6 * t ^ (-4 : ℤ)) ∧ cartanC2⁻¹ = (q ^ 3 * t ^ (-2 : ℤ) / (1 + q ^ 6 * t ^ (-4 : ℤ))) • !![q ^ 2 * t⁻¹ + q ^ (-2 : ℤ) * t, q + q⁻¹; 1, q * t⁻¹ + q⁻¹ * t]
```

## Proof lead

This is a worked example (Example 1.3 of arXiv:2109.07985), not a conjecture — a concrete equality in the field K = FractionRing(MvPolynomial (Fin 2) ℚ). The Lean approach: unfold `deformedCartan`, `qInt`, `cartanC2` to the explicit 2×2 matrix via `Matrix.ext`; compute [2]_q = q + q⁻¹ and [−1]_q = −1, [−2]_q = −(q+q⁻¹). For the determinant, apply `Matrix.det_fin_two` then `field_simp` with `ring` to normalize. For the inverse, use `Matrix.inv_def` (`det⁻¹ • adjugate`) and `Matrix.adjugate_fin_two`. The last step is algebraic: (1 + q⁶t⁻⁴) · (q⁻³t²) = q⁻³t² + q³t⁻², matching the determinant factoring. Pitfalls: `K` as `FractionRing` may need explicit `IsFractionRing` machinery; integer exponents of q, t need `zpow` not `pow`. `field_simp` must have `q ≠ 0`, `t ≠ 0`, `q - q⁻¹ ≠ 0`, `1 + q⁶t⁻⁴ ≠ 0` — provide these from `MvPolynomial.X_ne_zero`. Formalizable with effort. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `db8e14c76273a10ba83031a530acc7013d906632`. The wiki reported no existing dossier. Upstream revision `d3b1933a9c2d34036bcfd130ce02211b57c31ed1` has no file at `proofs/arxiv-2109.07985.lean`. The checks cover the indexed declarations and exact proof paths. The proposed lead was not Lean-checked. Pending submissions and desk availability were not checked. [Wiki record](https://wiki.lefttosolve.com/api/problem/arxiv-2109.07985)
