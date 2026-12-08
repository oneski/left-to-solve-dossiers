# Maxwell Conjecture: Polynomial bound variants

**Left to Solve ID** `Arxiv.2607.27197.maxwell_conjecture.variants.polynomial_bound`

The Maxwell conjecture concerns whether a polynomial upper bound on the number of zeros of polynomials vanishing on hypersurfaces exists [arXiv abstract](https://arxiv.org/abs/2607.27197) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Arxiv.2607.27197.maxwell_conjecture.variants.polynomial_bound)

## Reduction and accepted work

The frontier selects the conditional route Arxiv.2607.27197.maxwell_conjecture.variants.polynomial_bound.R1. The reduction theorem composes hypotheses into leaves below; no accepted proof file appears in checked upstream revisions.

## Remaining Lean goal

- `Arxiv.2607.27197.maxwell_conjecture.variants.polynomial_bound.R1.H1` · [Pinned declaration record 901254](https://wiki.lefttosolve.com/api/decl/901254). Establish a polynomial upper bound P(d) on the number of zeros of any homogeneous polynomial f in n variables vanishing on every hypersurface S, where d = deg(f) and dim(S) is the dimension of the variety defined by S.

  ```lean
  ∃ P : ℝ → ℝ → ℝ → ℝ → ℝ → PosReal, ∀ (n d k : ℕ) (f : Polynomial (Fin n)) (S : Set (ℝ →₀ₘ_ℝ ℝ^n)), f.degree = d ∧ dim_of_Variety S = k ∧ ∀ x ∈ S, f.eval x = 0 → ∃ z : ℝ^n, z ∉ S ∧ f.eval z ≠ 0 ∧ P d k n ≤ |f|
  ```

## Proof lead

For this leaf, establish a polynomial upper bound on the number of zeros of polynomials vanishing on hypersurfaces. The approach requires: (1) characterizing the relationship between polynomial degree d, variety dimension k, and zero set cardinality, (2) constructing explicit counterexamples or using incidence geometry bounds, and (3) proving that any such count satisfies a bound P(d,k,n). This is an unverified research lead requiring algebraic geometry expertise.

## Verification

Checked 2026-12-07 against [wiki index](https://wiki.lefttosolve.com/api/frontier/Arxiv.2607.27197.maxwell_conjecture.variants.polynomial_bound). The problem record was open with openNeeded=1; the repository had no dossier at this path. No accepted proof sources were found in checked upstream revisions; no computation or Lean-checking was performed. [Frontier](https://wiki.lefttosolve.com/api/frontier/Arxiv.2607.27197.maxwell_conjecture.variants.polynomial_bound)
