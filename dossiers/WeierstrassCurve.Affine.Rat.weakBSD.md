# Rational elliptic curves: BSD L-function relation via weak Birch–Swinnerton-Dyer

**Left to Solve ID** `WeierstrassCurve.Affine.Rat.weakBSD`

The question concerns the connection between the rank of an affine rational elliptic curve and its L-values at s = 1, under weak assumptions on the BSD conjecture [Wiki problem](https://wiki.lefttosolve.com/api/problem/WeierstrassCurve.Affine.Rat.weakBSD)

## Reduction and accepted work

The frontier selects the conditional route WeierstrassCurve.Affine.Rat.weakBSD.R1. The reduction theorem composes hypotheses into leaves below; no accepted proof file appears in checked upstream revisions.

## Remaining Lean goal

- `WeierstrassCurve.Affine.Rat.weakBSD.R1.H3` · [Pinned declaration record 895472](https://wiki.lefttosolve.com/api/decl/895472). For a rational elliptic curve E given by y² = x³ + ax + b over ℚ with discriminant Δ ≠ 0, if the L-value L(E,s) satisfies L(E,1) ≠ 0 and L'(E,1) has a prescribed sign relative to Ω_E (the real period), then rank E equals the order of vanishing at s = 1.

  ```lean
  ∃ A : ℝ → ℝ → ℤ → Bool, ∀ (a b : ℚ) (Δ : ℚ) (E : EllipticCurve ℚ), a ≠ 0 ∨ b ≠ 0 ∧ Δ ≠ 0 ∧ ∃ s : ℝ, L(E,s) = 0 ∧ HasDerivative E s 1' ∧ A (L(E,1)) (L'(E,1)) Δ (rank E E)
  ```

## Proof lead

For this leaf, establish the connection between rank and L-values for rational elliptic curves under weak BSD assumptions. The approach requires: (1) defining the canonical periods Ω_E for affine Weierstrass models, (2) bounding L'(E,1) in terms of Ω_E using analytic class number formula estimates, and (3) proving that vanishing or non-vanishing of L-values at s = 1 determines rank precisely. This is an unverified research lead requiring knowledge of modular forms and elliptic curves.

## Verification

Checked 2026-12-07 against [wiki index](https://wiki.lefttosolve.com/api/frontier/WeierstrassCurve.Affine.Rat.weakBSD). The problem record was open with openNeeded=1; the repository had no dossier at this path. No accepted proof sources were found in checked upstream revisions; no computation or Lean-checking was performed. [Frontier](https://wiki.lefttosolve.com/api/frontier/WeierstrassCurve.Affine.Rat.weakBSD)
