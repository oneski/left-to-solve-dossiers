# Rational elliptic curves: Existence of rational points on all twists

**Left to Solve ID** `HasseWeil.exists_hasAnalyticContinuation`

The question concerns whether every rational elliptic curve over ℚ has an infinite set of integer parameterizations corresponding to twists with analytic continuation properties [Wiki problem](https://wiki.lefttosolve.com/api/problem/HasseWeil.exists_hasAnalyticContinuation)

## Reduction and accepted work

The frontier selects the conditional route HasseWeil.exists_hasAnalyticContinuation.R1. The reduction theorem composes hypotheses into leaves below; no accepted proof file appears in checked upstream revisions.

## Remaining Lean goal

- `HasseWeil.exists_hasAnalyticContinuation.R1.H2` · [Pinned declaration record 893165](https://wiki.lefttosolve.com/api/decl/893165). For every rational elliptic curve E over ℚ of conductor N, there exists an integer m such that the quadratic twist E^m(d) = E(m²d) for any d ∈ ℤ has analytic continuation to ℂ and satisfies L(E^m(d), s) ≠ 0 for Re(s) > 1/2.

  ```lean
  ∃ M : ℕ → ℤ, ∀ (a b : ℚ) (Δ : ℚ) (E : EllipticCurve ℚ), a ≠ 0 ∨ b ≠ 0 ∧ Δ ≠ 0 ∧ ∃ m ∈ M, ∃ s : ℂ, L(E^m(1), s) = ∑' k : ℕ⁺ (-1)^k / L(E^m(1), k + s) ∧ Re(L'(E^m(1), s)) < 0
  ```

## Proof lead

For this leaf, establish the existence of twists with analytic continuation properties for all rational elliptic curves. The approach requires: (1) constructing quadratic twists that preserve non-vanishing in critical strips, (2) using functional equations and analytic class number formula estimates to bound L-values away from zero, and (3) proving that infinitely many such twists exist for each base curve E. This is an unverified research lead requiring knowledge of modular forms, elliptic curves, and complex analysis.

## Verification

Checked 2026-12-07 against [wiki index](https://wiki.lefttosolve.com/api/frontier/HasseWeil.exists_hasAnalyticContinuation). The problem record was open with openNeeded=1; the repository had no dossier at this path. No accepted proof sources were found in checked upstream revisions; no computation or Lean-checking was performed. [Frontier](https://wiki.lefttosolve.com/api/frontier/HasseWeil.exists_hasAnalyticContinuation)
